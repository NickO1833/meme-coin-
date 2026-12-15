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
"""
import csv
import os
import statistics
import time

from memecoin_screener import get, BASE

LOG = "candidates_log.csv"
SUMMARY = "summary.md"
FIELDS = ["ts", "chain", "address", "symbol", "score", "alerted", "safety", "safety_notes",
          "entry_price", "liq_usd", "fdv_usd", "chg_1h", "chg_6h", "chg_24h",
          "buy_sell_1h", "vol_accel", "age_h", "p1h", "p6h", "p24h", "url"]
HORIZONS = [("p1h", 3600), ("p6h", 6 * 3600), ("p24h", 24 * 3600)]
DEDUPE_S = 24 * 3600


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


def _row(entry, now):
    p = entry["pair"]
    pc = p.get("priceChange") or {}
    tx = (p.get("txns") or {}).get("h1") or {}
    buys, sells = tx.get("buys", 0), tx.get("sells", 0)
    vol = p.get("volume") or {}
    vol24, vol1 = vol.get("h24") or 0, vol.get("h1") or 0
    created = p.get("pairCreatedAt")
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


def update_outcomes(now=None):
    """Fill in any checkpoints that have come due, then rewrite the summary."""
    now = now or time.time()
    rows = _load()
    if not rows:
        return
    wanted = {}
    for r in rows:
        ts = int(r["ts"])
        for col, h in HORIZONS:
            if r[col] == "" and ts + h <= now <= ts + h + _tolerance(h):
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
    _save(rows)
    write_summary(rows)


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


def write_summary(rows=None):
    rows = rows if rows is not None else _load()
    alerted = [r for r in rows if r["alerted"] == "1"]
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
             f"{len(rows)} candidates logged, {len(alerted)} alerted._", "",
             "## 1. Did alerted coins beat the rest, and did safety checks help?",
             *_table([("Alerted (passed safety)", alerted),
                      ("Failed safety (not alerted)", failed),
                      ("Other candidates (not alerted)", other)]), "",
             "## 2. Does a higher score mean better outcomes?",
             *_table([("Score under 40", bucket(0, 40)), ("Score 40-60", bucket(40, 60)),
                      ("Score 60+", bucket(60, 1000))]), "",
             "## Safety check coverage",
             f"Of {len(checked)} high-scoring tokens checked: {n['pass']} passed, "
             f"{n['fail']} failed, {n['unknown']} could not be checked "
             "(API down, unsupported chain, or token too new). A big 'could not be checked' "
             "share means those tokens are being skipped, not approved.", "",
             "**How to read this:** you need well over 30-50 measured rows per group before "
             "it means much. Compare medians and the 'lost 80%+' column; a mean can be driven "
             "by one freak winner. Alerted coins only prove anything if they beat 'Other "
             "candidates' and the score buckets rise from low to high. Returns ignore "
             "slippage, fees and your reaction delay, so real results will be worse."]
    with open(SUMMARY, "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    update_outcomes()
    print(open(SUMMARY).read() if os.path.exists(SUMMARY) else "nothing logged yet")
