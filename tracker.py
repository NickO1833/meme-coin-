#!/usr/bin/env python3
"""
Candidate + outcome tracker. Logs EVERY token that passes the screener's hard filters
(not just the ones that alert), with the features that went into its score, then records
the price 1h, 6h and 24h later.

Why log non-alerts too: the only way to tell whether the score means anything is to
compare alerted tokens against the ones that were not alerted, and to see whether
safety-failed tokens really did worse. summary.md does both comparisons.

Files (commit both; view them in the GitHub app):
    candidates_log.csv   one row per logged candidate
    summary.md           rewritten every run

Row rules:
  * alerted=1 rows are always logged.
  * Non-alerted candidates are logged once per token per 24h.
  * A token can appear twice (once as a non-alerted peer, later as an alert). Small bias,
    but it doesn't change the big picture.

Honesty notes:
  * Prices are USD from DexScreener at the first scan after each checkpoint, so they are
    approximate. A checkpoint seen too late is marked "missed" and excluded, never guessed.
  * A token DexScreener no longer lists at a checkpoint is recorded as 0 (gone/rugged).
  * Returns ignore slippage, fees and your reaction delay. On thin meme coins those are real,
    so treat these numbers as an upper bound.
  * Peak/low and the first-time-crossed markers (+50%, +100%, +150%, -30%, -50%) come from price samples
    taken only when a scan runs. Moves between scans are invisible: peaks are understated and a
    stop can be jumped over, so the paper exit-rule results lean optimistic. Rows logged before
    this tracking existed have no path data and are left out of those tables.
"""
import csv
import os
import random
import statistics
import time

from memecoin_screener import get, BASE

LOG = "candidates_log.csv"
SUMMARY = "summary.md"
FIELDS = ["ts", "chain", "address", "symbol", "score", "alerted", "safety", "safety_notes",
          "entry_price", "liq_usd", "fdv_usd", "chg_1h", "chg_6h", "chg_24h",
          "buy_sell_1h", "vol_accel", "age_h", "p1h", "p6h", "p24h",
          "peak_price", "low_price", "t_up50", "t_up100", "t_up150", "t_dn30", "t_dn50",
          # Holder numbers from the safety check; only filled for coins that reach it (see safety.py).
          "holders", "top10_pct", "top1_pct", "insider_pct", "creator_pct", "lp_locked_pct", "rug_score",
          "source", "url"]
HORIZONS = [("p1h", 3600), ("p6h", 6 * 3600), ("p24h", 24 * 3600)]
TRACK_S = 24 * 3600  # how long each row's price path is sampled
# First sample at or beyond each threshold (vs entry price) is stored as "unix_ts@price".
HITS = [("t_up50", 1.5), ("t_up100", 2.0), ("t_up150", 2.5), ("t_dn30", 0.7), ("t_dn50", 0.5)]
RULES = [("hold", "Hold 24h"), ("stop", "Stop at -30%"), ("target", "Take profit at +100%"),
         ("both", "Stop -30% + take profit +100%")]
PT_STAKE = 10.0  # dollars put on every paper trade
PT_TARGET_PROFIT = 15.0  # a paper trade is sold as soon as it is up this many dollars (was 10 before Dec 21)
PT_OLD_TARGET_PROFIT = 10.0  # the previous sell point; only used for the comparison line in the summary
# Sell point (dollars of profit on PT_STAKE) -> the first-crossing marker column that records it.
TARGET_MARKERS = {10.0: "t_up100", 15.0: "t_up150"}
PAPER_LOG = "paper_trades.csv"
PAPER_FIELDS = ["closed_utc", "opened_utc", "coin", "chain", "group", "entry_price", "exit",
                "exit_price", "hours_held", "pnl_usd", "profit", "url"]
PT_RULE = (f"Rule: buy ${PT_STAKE:.0f} of the coin at the price when it is logged. Sell it all as soon as "
           f"the trade is up ${PT_TARGET_PROFIT:.0f} (the coin's price is {1 + PT_TARGET_PROFIT / PT_STAKE:g}x "
           f"what you paid, counted at exactly +${PT_TARGET_PROFIT:.0f}), or if it has fallen 30% (counted at "
           "the price seen on the scan that caught it), or after 24 hours at that price, whichever comes "
           "first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point "
           f"was moved from +${PT_OLD_TARGET_PROFIT:.0f} (price doubled) to +${PT_TARGET_PROFIT:.0f}; every "
           "trade, old ones included, is scored under the current rule.")
DEDUPE_S = 24 * 3600
# Side-by-side tests (added Dec 22): the same paper trade, but skipping the coins a stricter rule would
# not have bought. The rules came from looking at data up to 09:05 UTC on Dec 22, so only coins logged
# after FORWARD_START (09:10 UTC) count. That keeps the test fair.
FORWARD_START = 1797930600
YOUNG_HOURS = 48  # rule 1: skip coins younger than this when logged
PUMPED_PCT = 100  # rule 2: skip coins already up this much (or more) over the 24h before logging


def _tolerance(h):
    return max(1800, h * 0.25)  # how late a checkpoint may be and still count


def _load():
    if not os.path.exists(LOG):
        return []
    with open(LOG, newline="") as f:
        return list(csv.DictReader(f))


def _save(rows):
    with open(LOG, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in FIELDS})


def _start_price(p):
    """Entry price as a string if it is a usable positive number, else "" (row is not path-tracked)."""
    try:
        v = float(p.get("priceUsd"))
    except (TypeError, ValueError):
        return ""
    return repr(v) if v > 0 else ""


def _row(entry, now):
    p = entry["pair"]
    pc = p.get("priceChange") or {}
    tx = (p.get("txns") or {}).get("h1") or {}
    buys, sells = tx.get("buys", 0), tx.get("sells", 0)
    vol = p.get("volume") or {}
    vol24, vol1 = vol.get("h24") or 0, vol.get("h1") or 0
    created = p.get("pairCreatedAt")
    start = _start_price(p)
    m = entry.get("metrics") or {}  # holder numbers from the safety check, when there was one
    return {
        "ts": int(now),
        "chain": p["chainId"],
        "address": p["baseToken"]["address"],
        "symbol": p["baseToken"]["symbol"].replace(",", " ").replace("\n", " "),
        "score": entry["score"],
        "alerted": 1 if entry["alerted"] else 0,
        "safety": entry.get("safety", "unchecked"),
        "safety_notes": " | ".join(entry.get("notes") or []).replace("\n", " "),
        "entry_price": p.get("priceUsd", ""),
        "liq_usd": (p.get("liquidity") or {}).get("usd", ""),
        "fdv_usd": p.get("fdv", ""),
        "chg_1h": pc.get("h1", ""), "chg_6h": pc.get("h6", ""), "chg_24h": pc.get("h24", ""),
        "buy_sell_1h": round(buys / max(sells, 1), 3),
        "vol_accel": round(vol1 * 24 / vol24, 3) if vol24 else "",
        "age_h": round((now * 1000 - created) / 3.6e6, 1) if created else "",
        "p1h": "", "p6h": "", "p24h": "",
        "peak_price": start, "low_price": start,
        "t_up50": "", "t_up100": "", "t_up150": "", "t_dn30": "", "t_dn50": "",
        "holders": m.get("holders", ""), "top10_pct": m.get("top10_pct", ""),
        "top1_pct": m.get("top1_pct", ""), "insider_pct": m.get("insider_pct", ""),
        "creator_pct": m.get("creator_pct", ""), "lp_locked_pct": m.get("lp_locked_pct", ""),
        "rug_score": m.get("rug_score", ""),
        "source": entry.get("source", "dex"),
        "url": p.get("url", ""),
    }


def log_many(entries, now=None):
    """entries: list of {pair, score, alerted(bool), safety, notes}. One load/save per run."""
    now = now or time.time()
    rows = _load()
    recent = {(r["chain"], r["address"].lower()) for r in rows
              if now - int(r["ts"]) < DEDUPE_S}
    for e in entries:
        key = (e["pair"]["chainId"], e["pair"]["baseToken"]["address"].lower())
        if not e["alerted"]:
            if key in recent:
                continue
            recent.add(key)
        rows.append(_row(e, now))
    _save(rows)


def _fetch_prices(wanted):
    """wanted: {chain: set(addresses)} -> {(chain, addr_lower): price or 0.0}.
    Tokens whose lookup raised are left out (retried next run)."""
    out = {}
    for chain, addrs in wanted.items():
        addrs = sorted(addrs)
        for i in range(0, len(addrs), 30):
            chunk = addrs[i:i + 30]
            try:
                pairs = get(f"{BASE}/tokens/v1/{chain}/{','.join(chunk)}") or []
            except Exception:
                continue
            best = {}
            for p in pairs:
                a = p["baseToken"]["address"].lower()
                liq = (p.get("liquidity") or {}).get("usd") or 0
                if a not in best or liq > best[a][0]:
                    try:
                        best[a] = (liq, float(p.get("priceUsd") or 0))
                    except ValueError:
                        pass
            for a in chunk:
                out[(chain, a.lower())] = best.get(a.lower(), (0, 0.0))[1]
            time.sleep(0.3)
    return out


def _tracking(r, now):
    """True while a row's first 24h are running and it was set up for peak/low sampling.
    Rows logged before this feature existed have no peak_price and are never tracked."""
    try:
        return r.get("peak_price", "") != "" and now - int(r["ts"]) <= TRACK_S
    except ValueError:
        return False


def _complete(r, now):
    """Row was path-tracked from the start and its full 24h window has passed."""
    try:
        return r.get("peak_price", "") != "" and now - int(r["ts"]) >= TRACK_S
    except ValueError:
        return False


def _sample(r, price, now):
    """Fold one fresh price sample into a row's peak, low and first-hit markers."""
    try:
        entry = float(r["entry_price"])
        peak, low = float(r["peak_price"]), float(r["low_price"])
    except (ValueError, TypeError, KeyError):
        return
    if entry <= 0 or price <= 0:  # 0 means "not listed right now"; checkpoints cover that case
        return
    r["peak_price"], r["low_price"] = repr(max(peak, price)), repr(min(low, price))
    ratio = price / entry
    for col, mult in HITS:
        crossed = ratio >= mult if mult > 1 else ratio <= mult
        if crossed and not r.get(col):
            r[col] = f"{int(now)}@{price!r}"


def _hit(r, col):
    """(timestamp, price) of the first sample that crossed a threshold, or None."""
    v = r.get(col, "")
    if "@" not in v:
        return None
    try:
        t, p = v.split("@")
        return int(t), float(p)
    except ValueError:
        return None


def _sim(r, rule):
    """Paper-trade one row under an exit rule; returns the return as a fraction, or None.
    Every rule needs the 24h price, so all rules are scored on the same rows."""
    try:
        entry, last = float(r["entry_price"]), float(r["p24h"])
    except (ValueError, TypeError, KeyError):
        return None
    if entry <= 0 or r.get("peak_price", "") == "":
        return None
    hold = last / entry - 1
    stop, tgt = _hit(r, "t_dn30"), _hit(r, "t_up100")
    stop_ret = (stop[1] / entry - 1) if stop else None  # filled at the price seen, not the line
    if rule == "hold":
        return hold
    if rule == "stop":
        return stop_ret if stop else hold
    if rule == "target":
        return 1.0 if tgt else hold
    if rule == "both":
        if stop and tgt:
            return stop_ret if stop[0] <= tgt[0] else 1.0
        if stop:
            return stop_ret
        return 1.0 if tgt else hold
    return None


def update_outcomes(now=None):
    """Fill in any checkpoints that have come due, sample prices for peak/low tracking,
    then rewrite the summary."""
    now = now or time.time()
    rows = _load()
    if not rows:
        return
    wanted = {}
    for r in rows:
        ts = int(r["ts"])
        due = any(r[col] == "" and ts + h <= now <= ts + h + _tolerance(h) for col, h in HORIZONS)
        if due or _tracking(r, now):
            wanted.setdefault(r["chain"], set()).add(r["address"])
    prices = _fetch_prices(wanted) if wanted else {}
    for r in rows:
        ts = int(r["ts"])
        for col, h in HORIZONS:
            if r[col] != "" or ts + h > now:
                continue
            if now > ts + h + _tolerance(h):
                r[col] = "missed"
            else:
                key = (r["chain"], r["address"].lower())
                if key in prices:
                    r[col] = repr(prices[key])
        if _tracking(r, now):
            price = prices.get((r["chain"], r["address"].lower()))
            if price is not None:
                _sample(r, price, now)
    _save(rows)
    try:
        write_paper_log(rows, now)
    except Exception as e:  # the log is a convenience; never block the summary
        print(f"paper log failed: {e}")
    write_summary(rows, now)


def _rets(rows, col):
    out = []
    for r in rows:
        try:
            entry, p = float(r["entry_price"]), float(r[col])
        except (ValueError, TypeError):
            continue  # blank or "missed"
        if entry > 0:
            out.append(p / entry - 1)
    return out


def _med(rets):
    return f"{statistics.median(rets) * 100:+.0f}% ({len(rets)})" if rets else "- (0)"


def _table(groups):
    lines = ["| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |",
             "|---|---|---|---|---|---|---|"]
    for name, rows in groups:
        r24 = _rets(rows, "p24h")
        up = f"{sum(x > 0 for x in r24) / len(r24) * 100:.0f}%" if r24 else "-"
        lost = sum(x <= -0.8 for x in r24) if r24 else "-"
        lines.append(f"| {name} | {len(rows)} | {_med(_rets(rows, 'p1h'))} | "
                     f"{_med(_rets(rows, 'p6h'))} | {_med(r24)} | {up} | {lost} |")
    return lines


def _target_hit(r, profit, entry):
    """(timestamp, price) of the first sample that put a trade up `profit` dollars, or None.
    Rows whose peak was recorded before the +150% marker existed kept only the peak price, not
    when it happened. For those the crossing cannot have come before the +100% sample, so it is
    placed there; a stop that came earlier than that sample still wins."""
    col = TARGET_MARKERS[profit]
    hit = _hit(r, col)
    if hit or col == "t_up100":
        return hit
    try:
        peak = float(r["peak_price"])
    except (ValueError, TypeError, KeyError):
        return None
    up100 = _hit(r, "t_up100")
    if up100 and peak >= entry * (1 + profit / PT_STAKE):
        return up100[0], peak
    return None


def _paper_trade(r, now, profit=PT_TARGET_PROFIT):
    """The fixed-rule paper trade for one path-tracked row, or None if the row has no path data.
    `profit` is the sell point in dollars on PT_STAKE (the current rule unless told otherwise).
    {"status": "open"} until an exit happens, {"status": "n/a"} if the 24h price was missed, else
    {"status": "closed", reason, exit_ts, exit_price, pnl, hours}."""
    if r.get("peak_price", "") == "":
        return None
    try:
        entry, ts = float(r["entry_price"]), int(r["ts"])
    except (ValueError, TypeError, KeyError):
        return None
    if entry <= 0:
        return None
    events = []
    stop, tgt = _hit(r, "t_dn30"), _target_hit(r, profit, entry)
    if stop:
        events.append((stop[0], 0, "stop", stop[1]))  # on a tie the stop wins (pessimistic)
    if tgt:
        events.append((tgt[0], 1, "target", entry * (1 + profit / PT_STAKE)))
    if events:
        t, _, reason, px = min(events)
    else:
        v = r.get("p24h", "")
        if now - ts < TRACK_S or v == "":
            return {"status": "open"}
        try:
            px = float(v)
        except ValueError:
            return {"status": "n/a"}  # the 24h price was missed
        t, reason = ts + TRACK_S, "time"
    return {"status": "closed", "reason": reason, "exit_ts": t, "exit_price": px,
            "pnl": PT_STAKE * (px / entry - 1), "hours": (t - ts) / 3600}


def _pt_group(r, first_ids):
    if r["alerted"] == "1":
        return "alerted" if id(r) in first_ids else "repeat alert"
    return "failed safety" if r["safety"] == "fail" else "not alerted"


def _paper_trades(rows, now, profit=PT_TARGET_PROFIT):
    """-> (closed trades, newest exit first; group labels of the trades still open)."""
    first_ids = {id(r) for r in _first_alerts(rows)}
    closed, open_groups = [], []
    for r in rows:
        t = _paper_trade(r, now, profit)
        if not t:
            continue
        g = _pt_group(r, first_ids)
        if t["status"] == "open":
            open_groups.append(g)
        elif t["status"] == "closed":
            closed.append({**t, "row": r, "group": g})
    closed.sort(key=lambda t: -t["exit_ts"])
    return closed, open_groups


def _utc(ts):
    return time.strftime("%Y-%m-%d %H:%M", time.gmtime(ts))


def _money(x):
    return f"{'+' if x >= 0 else '-'}${abs(x):.2f}"


def write_paper_log(rows, now):
    """paper_trades.csv: every closed paper trade, newest exit first."""
    closed, _ = _paper_trades(rows, now)
    with open(PAPER_LOG, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(PAPER_FIELDS)
        for t in closed:
            r = t["row"]
            w.writerow([_utc(t["exit_ts"]), _utc(int(r["ts"])), r["symbol"], r["chain"], t["group"],
                        r["entry_price"], t["reason"], f"{t['exit_price']:.10g}", f"{t['hours']:.1f}",
                        f"{t['pnl']:.2f}", "yes" if t["pnl"] > 0 else "no", r.get("url", "")])


def _old_rule_line(closed, rows, now):
    """How the previous sell point (+$10) would have done, on the trades that are closed under both
    rules. Trades still open under one rule would make the totals incomparable, so they are left out."""
    old_closed, _ = _paper_trades(rows, now, PT_OLD_TARGET_PROFIT)
    old_by_row = {id(t["row"]): t for t in old_closed}
    both = [(t, old_by_row[id(t["row"])]) for t in closed if id(t["row"]) in old_by_row]
    if not both:
        return ""
    return (f"Check against the old sell point (+${PT_OLD_TARGET_PROFIT:.0f}): on the {len(both)} trades that "
            f"are closed under both rules, the current rule made {_money(sum(t['pnl'] for t, _ in both))} "
            f"and the old one {_money(sum(o['pnl'] for _, o in both))}.")


def _paper_section(rows, now):
    closed, open_groups = _paper_trades(rows, now)
    sel = [("Alerted, all alerts", ("alerted", "repeat alert")),
           ("Alerted, first alert per coin only", ("alerted",)),
           ("Other candidates (not alerted)", ("not alerted", "failed safety"))]
    lines = [f"## Paper trades: ${PT_STAKE:.0f} on every coin", PT_RULE, "",
             "| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |",
             "|---|---|---|---|---|---|---|---|---|"]
    for name, groups in sel:
        pn = [t["pnl"] for t in closed if t["group"] in groups]
        n_open = sum(g in groups for g in open_groups)
        if not pn:
            lines.append(f"| {name} | 0 | - | - | - | - | - | - | {n_open} |")
            continue
        wins = sum(x > 0 for x in pn)
        lines.append(f"| {name} | {len(pn)} | {wins} | {wins / len(pn) * 100:.0f}% | {_money(sum(pn))} | "
                     f"{_money(sum(pn) / len(pn))} | {_money(max(pn))} | {_money(min(pn))} | {n_open} |")
    old_rule = _old_rule_line(closed, rows, now)
    if old_rule:
        lines += ["", old_rule]
    lines += ["", "Last 10 closed trades (all of them are in paper_trades.csv):", "",
              "| Closed (UTC) | Coin | Group | Exit | Held | P&L |", "|---|---|---|---|---|---|"]
    for t in closed[:10]:
        lines.append(f"| {_utc(t['exit_ts'])} | {t['row']['symbol'].replace('|', '/')} | {t['group']} | "
                     f"{t['reason']} | {t['hours']:.1f}h | {_money(t['pnl'])} |")
    if not closed:
        lines.append("| - | - | - | - | - | - |")
    return lines + [""]


def _to_float(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _skips_young(r):
    age = _to_float(r.get("age_h"))
    return age is not None and age < YOUNG_HOURS  # age unknown -> not skipped


def _skips_pumped(r):
    chg = _to_float(r.get("chg_24h"))
    return chg is not None and chg >= PUMPED_PCT  # change unknown -> not skipped


def _luck(kept, skipped, tries=4000):
    """Chance of a gap in favor of `kept` at least this big if the rule did nothing: shuffle the
    trades between the two sides many times. None while either side has under 10 trades."""
    if len(kept) < 10 or len(skipped) < 10:
        return None
    kept, skipped = sorted(kept), sorted(skipped)  # so the number does not depend on the order of the trades
    pooled, k = kept + skipped, len(kept)
    total, n = sum(pooled), len(pooled)
    gap = sum(kept) / k - sum(skipped) / len(skipped)
    rng = random.Random(7)  # fixed seed, so the number does not jitter from run to run
    hits = 0
    for _ in range(tries):
        s = sum(rng.sample(pooled, k))
        if s / k - (total - s) / (n - k) >= gap - 1e-9:
            hits += 1
    return (hits + 1) / (tries + 1)


def _forward_section(rows, now):
    start = _utc(FORWARD_START)
    lines = ["## Side-by-side tests: would a stricter rule lose less?",
             f"The same paper trade as above, but each rule skips the coins it would not have bought. "
             f"Only coins logged since {start} UTC count, because these rules were found by looking at "
             "earlier data and the earlier coins would flatter them. A coin counts once it has had its "
             "full 24 hours: trades that hit a stop or a target close early while slow ones are still "
             "running, so counting trades as they close would skew the early numbers. Phone alerts are "
             "not changed by any of this.", ""]
    fresh = [r for r in rows if int(r["ts"]) >= FORWARD_START]
    young = [r for r in fresh if now - int(r["ts"]) < TRACK_S]  # still inside their first 24 hours
    n_open = len(young)
    mine = [t for t in _paper_trades(rows, now)[0]
            if int(t["row"]["ts"]) >= FORWARD_START and now - int(t["row"]["ts"]) >= TRACK_S]
    if not mine:
        msg = f"Nothing to compare yet: {len(fresh)} coins logged since the start, {n_open} still in their first day."
        if young:
            msg += f" The first one counts at {_utc(min(int(r['ts']) for r in young) + TRACK_S)} UTC."
        return lines + [msg, ""]
    rules = [(f"Skip coins under {YOUNG_HOURS // 24} days old", _skips_young),
             (f"Skip coins already up {PUMPED_PCT}%+ the day before", _skips_pumped),
             ("Skip both kinds", lambda r: _skips_young(r) or _skips_pumped(r))]
    allp = [t["pnl"] for t in mine]
    lines += ["| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade "
              "| Chance the gap is luck |", "|---|---|---|---|---|---|",
              f"| Buy everything (what the bot does) | {len(allp)} | {_money(sum(allp) / len(allp))} | - | - | - |"]
    for name, skips in rules:
        kept = [t["pnl"] for t in mine if not skips(t["row"])]
        skipped = [t["pnl"] for t in mine if skips(t["row"])]
        luck = _luck(kept, skipped)
        lines.append(
            f"| {name} | {len(kept)} | {_money(sum(kept) / len(kept)) if kept else '-'} | {len(skipped)} | "
            f"{_money(sum(skipped) / len(skipped)) if skipped else '-'} | "
            f"{f'{luck * 100:.0f}%' if luck is not None else 'too few yet'} |")
    lines += ["", f"Trades counted so far: {len(mine)}. Newer ones still in their first day, not counted yet: "
              f"{n_open}. A rule is "
              "working if its 'Bought' column loses less than its 'Skipped' column and the luck number is "
              "small (under about 5%). Three rules are tried at once, so one small number on its own can "
              "still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a "
              "result. Even a rule that works only makes money if its 'Bought' column is above $0.00.",
              "Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being "
              "logged in candidates_log.csv for coins that reach the safety check. We will look at them once "
              "there are enough.", ""]
    return lines


def _source_table(rows):
    lines = ["| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |",
             "|---|---|---|---|---|---|---|"]
    for key, label in (("dex", "DexScreener lists"), ("gecko", "GeckoTerminal trending only"),
                       ("both", "Found by both")):
        grp = [r for r in rows if (r.get("source") or "dex") == key]
        r24 = _rets(grp, "p24h")
        al = sum(r["alerted"] == "1" for r in grp)
        if r24:
            lines.append(f"| {label} | {len(grp)} | {al} | {len(r24)} | {statistics.median(r24) * 100:+.0f}% | "
                         f"{statistics.mean(r24) * 100:+.0f}% | {sum(x > 0 for x in r24) / len(r24) * 100:.0f}% |")
        else:
            lines.append(f"| {label} | {len(grp)} | {al} | 0 | - | - | - |")
    return lines


def _path_table(groups, now):
    lines = ["| Group | Rows (24h done) | Median best point | Median worst point | "
             "Hit +50% | Hit +100% | Hit -30% | Hit -50% |",
             "|---|---|---|---|---|---|---|---|"]
    for name, rows in groups:
        ok, best, worst = [], [], []
        for r in rows:
            if not _complete(r, now):
                continue
            try:
                e, pk, lo = float(r["entry_price"]), float(r["peak_price"]), float(r["low_price"])
            except (ValueError, TypeError, KeyError):
                continue
            if e > 0:
                ok.append(r)
                best.append(pk / e - 1)
                worst.append(lo / e - 1)
        if not ok:
            lines.append(f"| {name} | 0 | - | - | - | - | - | - |")
            continue

        def share(col):
            return f"{sum(1 for r in ok if r.get(col)) / len(ok) * 100:.0f}%"

        lines.append(f"| {name} | {len(ok)} | {statistics.median(best) * 100:+.0f}% | "
                     f"{statistics.median(worst) * 100:+.0f}% | {share('t_up50')} | {share('t_up100')} | "
                     f"{share('t_dn30')} | {share('t_dn50')} |")
    return lines


def _sim_table(groups, now):
    lines = ["| Group | Exit rule (paper) | Rows | Median | Mean | Worst |",
             "|---|---|---|---|---|---|"]
    for name, rows in groups:
        done = [r for r in rows if _complete(r, now)]
        for key, label in RULES:
            rets = [x for x in (_sim(r, key) for r in done) if x is not None]
            if not rets:
                lines.append(f"| {name} | {label} | 0 | - | - | - |")
            else:
                lines.append(f"| {name} | {label} | {len(rets)} | {statistics.median(rets) * 100:+.0f}% | "
                             f"{statistics.mean(rets) * 100:+.0f}% | {min(rets) * 100:+.0f}% |")
    return lines


def _first_alerts(rows):
    """Alerted rows that are the first alert for their coin. A later alert on the same coin is a
    repeat: it is not an independent result, so it is reported separately."""
    first = {}
    for r in rows:
        if r["alerted"] == "1":
            k, t = (r["chain"], r["address"].lower()), int(r["ts"])
            if k not in first or t < first[k]:
                first[k] = t
    return [r for r in rows
            if r["alerted"] == "1" and int(r["ts"]) == first[(r["chain"], r["address"].lower())]]


def write_summary(rows=None, now=None):
    now = now or time.time()
    rows = rows if rows is not None else _load()
    alerted = [r for r in rows if r["alerted"] == "1"]
    first = _first_alerts(rows)
    failed = [r for r in rows if r["alerted"] != "1" and r["safety"] == "fail"]
    other = [r for r in rows if r["alerted"] != "1" and r["safety"] != "fail"]

    def bucket(lo, hi):
        out = []
        for r in rows:
            try:
                s = float(r["score"])
            except ValueError:
                continue
            if lo <= s < hi:
                out.append(r)
        return out

    checked = [r for r in rows if r["safety"] in ("pass", "fail", "unknown")]
    n = {k: sum(r["safety"] == k for r in checked) for k in ("pass", "fail", "unknown")}

    lines = ["# Screener results",
             f"_Updated {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}. "
             f"{len(rows)} candidates logged, {len(alerted)} alerted "
             f"({len(first)} distinct coins, {len(alerted) - len(first)} repeats)._", "",
             *_paper_section(rows, now),
             *_forward_section(rows, now),
             "## 1. Did alerted coins beat the rest, and did safety checks help?",
             *_table([("Alerted (passed safety)", alerted),
                      ("Alerted, first alert per coin only", first),
                      ("Failed safety (not alerted)", failed),
                      ("Other candidates (not alerted)", other)]), "",
             "## 2. Does a higher score mean better outcomes?",
             *_table([("Score under 40", bucket(0, 40)), ("Score 40-60", bucket(40, 60)),
                      ("Score 60+", bucket(60, 1000))]), "",
             "## 3. Price path and paper exit rules",
             "How far coins ran and sagged during their first 24h, and what simple exit rules "
             "would have returned on paper. Only rows logged since path tracking began, and only "
             "once their 24h window is complete.", "",
             *_path_table([("Alerted (passed safety)", alerted),
                           ("Alerted, first alert per coin only", first),
                           ("Other candidates (not alerted)", other)], now), "",
             *_sim_table([("Alerted (passed safety)", alerted),
                          ("Alerted, first alert per coin only", first),
                          ("Other candidates (not alerted)", other)], now), "",
             "Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are "
             "missed. Peaks are understated and a stop can be jumped over, so these results lean "
             "optimistic. Stops fill at the price first seen beyond the line, not at the line; "
             "take-profits fill at exactly +100%. Costs and slippage are ignored.", "",
             "## 4. Where candidates come from",
             "Whether coins found through GeckoTerminal's trending lists behave differently from "
             "DexScreener's. Rows logged before the second source existed count as DexScreener.", "",
             *_source_table(rows), "",
             "## Safety check coverage",
             f"Of {len(checked)} high-scoring tokens checked: {n['pass']} passed, "
             f"{n['fail']} failed, {n['unknown']} could not be checked "
             "(API down, unsupported chain, or token too new). A big 'could not be checked' "
             "share means those tokens are being skipped, not approved.", "",
             "**How to read this:** you need well over 30-50 measured rows per group before "
             "it means much. Compare medians and the 'lost 80%+' column; a mean can be driven "
             "by one freak winner. Alerted coins only prove anything if they beat 'Other "
             "candidates' and the score buckets rise from low to high. Returns ignore "
             "slippage, fees and your reaction delay, so real results will be worse. A coin "
             "alerted again a day or more later is a repeat, not a new independent result, so "
             "lean on the 'first alert per coin' rows."]
    with open(SUMMARY, "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    update_outcomes()
    print(open(SUMMARY).read() if os.path.exists(SUMMARY) else "nothing logged yet")
