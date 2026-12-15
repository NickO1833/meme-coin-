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


def _unknown(note):
    return {"status": "unknown", "notes": [note]}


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
        return {"status": "fail", "notes": ["rugcheck: " + "; ".join(fails[:4])]}
    notes = ["rugcheck: no danger flags"]
    if warns:
        notes.append("warnings: " + "; ".join(warns[:3]))
    return {"status": "pass", "notes": notes}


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
        return {"status": "fail", "notes": ["goplus: " + "; ".join(fails)]}
    notes = ["goplus: no red flags"]
    hc = t.get("holder_count")
    if hc:
        notes.append(f"{hc} holders")
    return {"status": "pass", "notes": notes}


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
    time.sleep(0.5)  # be polite to free APIs
    return r
