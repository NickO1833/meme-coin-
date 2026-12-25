#!/usr/bin/env python3
"""
Contract safety checks. Standard library only.

  Solana       -> RugCheck API (free, no key)
  EVM chains   -> GoPlus token security API (free, no key)

check(chain, address) returns:
    {"status": "pass" | "fail" | "unknown", "notes": [short strings]}

"unknown" means the check could not be completed (API down, unsupported chain,
brand-new token the API hasn't indexed, or a response shape we don't recognize).
It is NEVER treated as a pass by default. See REQUIRE_SAFETY in alert_runner.py.

Results (pass/fail only) are cached for 6 hours in safety_cache.json.

IMPORTANT: these checks catch common scam mechanics (honeypots, hidden mint, huge
sell taxes, owner can reclaim control, etc.). They do not catch everything. A token
can pass and still be dumped on you by insiders who hold a big share of the supply.
"""
import json
import math
import os
import time

from memecoin_screener import get

CACHE = "safety_cache.json"
TTL = 6 * 3600
MAX_TAX = 0.10  # reject if buy or sell tax is above 10%

GOPLUS_CHAIN_IDS = {
    "ethereum": "1", "bsc": "56", "base": "8453", "arbitrum": "42161",
    "polygon": "137", "optimism": "10", "avalanche": "43114",
}


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _fnum(x):
    """_num, but NaN and infinity count as missing. Used only by the research-log numbers."""
    v = _num(x)
    return v if v is not None and math.isfinite(v) else None


def _unknown(note):
    return {"status": "unknown", "notes": [note]}


def _pct(x):
    """A percentage rounded to 2 places, or None if it is missing or not between 0 and 100."""
    v = _fnum(x)
    return round(v, 2) if v is not None and 0 <= v <= 100.5 else None


def _solana_metrics(addr, summary):
    """Holder numbers for the research log. NOT part of the verdict: check() only calls this after
    the verdict is settled, and any error here just leaves the numbers blank.
    rug_score and lp_locked_pct come from the summary we already have; the rest need RugCheck's full
    report (topHolders[].pct is a percent, not a fraction; creatorBalance and token.supply are raw)."""
    m = {}
    score = _fnum(summary.get("score_normalised"))
    if score is not None:
        m["rug_score"] = int(score)
    m["lp_locked_pct"] = _pct(summary.get("lpLockedPct"))
    time.sleep(0.5)  # be polite: this is a second call to the same free API
    try:
        rep = get(f"https://api.rugcheck.xyz/v1/tokens/{addr}/report")
    except Exception:
        rep = None  # keep the numbers we already have from the summary
    if not isinstance(rep, dict):
        return {k: v for k, v in m.items() if v is not None}
    pools, best_liq, best_locked = set(), -1.0, None
    for mk in rep.get("markets") or []:
        if not isinstance(mk, dict):
            continue
        for k in ("pubkey", "liquidityA", "liquidityB"):
            if mk.get(k):
                pools.add(mk[k])
        for k in ("liquidityAAccount", "liquidityBAccount"):
            if isinstance(mk.get(k), dict) and mk[k].get("owner"):
                pools.add(mk[k]["owner"])
        lp = mk.get("lp") if isinstance(mk.get("lp"), dict) else {}
        liq = (_fnum(lp.get("quoteUSD")) or 0) + (_fnum(lp.get("baseUSD")) or 0)
        locked = _pct(lp.get("lpLockedPct"))
        if locked is not None and liq > best_liq:  # remember the biggest pool's figure, used if the summary has none
            best_liq, best_locked = liq, locked
    if m.get("lp_locked_pct") is None and best_locked is not None:
        m["lp_locked_pct"] = best_locked
    holders = [h for h in rep.get("topHolders") or []
               if isinstance(h, dict) and _pct(h.get("pct")) is not None  # junk or out-of-range shares are dropped
               and h.get("address") not in pools and h.get("owner") not in pools]
    holders.sort(key=lambda h: -float(h["pct"]))
    if holders:
        m["top1_pct"] = _pct(holders[0]["pct"])
        m["top10_pct"] = _pct(sum(float(h["pct"]) for h in holders[:10]))
        m["insider_pct"] = _pct(sum(float(h["pct"]) for h in holders if h.get("insider") is True))
    supply = _fnum((rep.get("token") or {}).get("supply")) if isinstance(rep.get("token"), dict) else None
    bal = _fnum(rep.get("creatorBalance"))
    if supply and supply > 0 and bal is not None:
        m["creator_pct"] = _pct(bal / supply * 100)
    return {k: v for k, v in m.items() if v is not None}


def _evm_metrics(t):
    """Holder numbers from the GoPlus response we already have (percent fields are fractions).
    top10_pct and top1_pct count wallets only: contracts (pools, lockers) and burn addresses are left out."""
    m = {}
    hc = _fnum(t.get("holder_count"))
    if hc is not None and hc >= 0:
        m["holders"] = int(hc)
    cp = _fnum(t.get("creator_percent"))
    if cp is not None:
        m["creator_pct"] = _pct(cp * 100)
    wallets = []
    for h in t.get("holders") or []:
        if not isinstance(h, dict):
            continue
        tag, a = str(h.get("tag") or "").lower(), str(h.get("address") or "").lower()
        if (h.get("is_contract") in (1, "1") or "dead" in tag or "burn" in tag
                or a.endswith("dead") or a == "0x0000000000000000000000000000000000000000"):
            continue
        p = _fnum(h.get("percent"))
        if p is not None:
            wallets.append(p * 100)
    wallets.sort(reverse=True)
    if wallets:
        m["top1_pct"] = _pct(wallets[0])
        m["top10_pct"] = _pct(sum(wallets[:10]))
    lp = [h for h in t.get("lp_holders") or [] if isinstance(h, dict)]
    total = sum(_fnum(h.get("percent")) or 0 for h in lp)
    if total > 0:
        locked = sum(_fnum(h.get("percent")) or 0 for h in lp if h.get("is_locked") in (1, "1"))
        m["lp_locked_pct"] = _pct(locked / total * 100)
    return {k: v for k, v in m.items() if v is not None}


def _solana(addr):
    data = get(f"https://api.rugcheck.xyz/v1/tokens/{addr}/report/summary")
    if not isinstance(data, dict) or not any(k in data for k in ("risks", "score", "score_normalised")):
        return _unknown("rugcheck: unexpected response")
    fails, warns = [], []
    for r in data.get("risks") or []:
        name = (r.get("name") or "").strip()
        low, level = name.lower(), (r.get("level") or "").lower()
        if level == "danger" or "mint authority" in low or "freeze authority" in low:
            fails.append(name)
        elif level == "warn":
            warns.append(name)
    if fails:
        r = {"status": "fail", "notes": ["rugcheck: " + "; ".join(fails[:4])]}
    else:
        notes = ["rugcheck: no danger flags"]
        if warns:
            notes.append("warnings: " + "; ".join(warns[:3]))
        r = {"status": "pass", "notes": notes}
    try:  # the verdict above is final; this can only add numbers
        r["metrics"] = _solana_metrics(addr, data)
    except Exception:
        pass
    return r


def _evm(chain, addr):
    cid = GOPLUS_CHAIN_IDS[chain]
    data = get(f"https://api.gopluslabs.io/api/v1/token_security/{cid}?contract_addresses={addr}")
    data = data if isinstance(data, dict) else {}
    code = data.get("code")
    if code not in (1, "1"):
        return _unknown(f"goplus error code {code}: {str(data.get('message', ''))[:40]}")
    result = data.get("result") or {}
    t = result.get(addr.lower())
    if t is None:
        return _unknown("goplus: token not indexed")
    if not isinstance(t, dict) or "is_honeypot" not in t:
        return _unknown("goplus: response missing expected fields")
    fails = []
    if t.get("is_honeypot") == "1":
        fails.append("honeypot")
    if t.get("cannot_sell_all") == "1":
        fails.append("cannot sell all")
    if t.get("is_open_source") == "0":
        fails.append("contract not verified")
    if t.get("is_mintable") == "1":
        fails.append("mintable")
    if t.get("hidden_owner") == "1":
        fails.append("hidden owner")
    if t.get("can_take_back_ownership") == "1":
        fails.append("owner can reclaim control")
    if t.get("transfer_pausable") == "1":
        fails.append("transfers can be paused")
    if t.get("slippage_modifiable") == "1":
        fails.append("tax can be changed")
    for label in ("buy_tax", "sell_tax"):
        v = _num(t.get(label))
        if v is not None and v > MAX_TAX:
            fails.append(f"{label} {v * 100:.0f}%")
    if fails:
        r = {"status": "fail", "notes": ["goplus: " + "; ".join(fails)]}
    else:
        notes = ["goplus: no red flags"]
        hc = t.get("holder_count")
        if hc:
            notes.append(f"{hc} holders")
        r = {"status": "pass", "notes": notes}
    try:  # the verdict above is final; this can only add numbers
        r["metrics"] = _evm_metrics(t)
    except Exception:
        pass
    return r


def _load():
    try:
        with open(CACHE) as f:
            return json.load(f)
    except Exception:
        return {}


def _save(cache):
    now = time.time()
    cache = {k: v for k, v in cache.items() if now - v["t"] < TTL}
    with open(CACHE, "w") as f:
        json.dump(cache, f)


def check(chain, addr):
    key, now = f"{chain}:{addr}", time.time()
    cache = _load()
    hit = cache.get(key)
    if hit and now - hit["t"] < TTL:
        return hit["r"]
    if chain != "solana" and chain not in GOPLUS_CHAIN_IDS:
        return _unknown(f"no safety checker for {chain}")
    try:
        r = _solana(addr) if chain == "solana" else _evm(chain, addr)
    except Exception as e:
        status = getattr(e, "code", None)  # HTTP status for urllib errors (404, 429, ...)
        r = _unknown(f"check failed: {type(e).__name__}" + (f" {status}" if status else ""))
    if r["status"] != "unknown":
        cache[key] = {"t": now, "r": r}
        _save(cache)
    print(f"safety check {chain}:{addr[:8]}.. -> {r['status']}, holder numbers: {r.get('metrics') or 'none'}")
    time.sleep(0.5)  # be polite to free APIs
    return r
