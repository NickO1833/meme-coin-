#!/usr/bin/env python3
"""
Meme coin screener. Standard library only (no installs needed).

What it does: pulls newly profiled/boosted tokens from DexScreener's free API,
throws out the obvious traps (thin liquidity, brand-new, sell-heavy, wash-trade
looking), and ranks the rest by a momentum + health score.

What it does NOT do: predict the future. A high score means "less likely to be
a trap right now," not "will go up." Treat output as a watchlist, not a signal.

Usage:
    python3 memecoin_screener.py                 # all chains, top 15
    python3 memecoin_screener.py --chain solana  # one chain
    python3 memecoin_screener.py --top 25 --min-liq 50000
    python3 memecoin_screener.py --loop 300      # re-scan every 5 minutes
"""
import argparse
import json
import sys
import time
import urllib.request

BASE = "https://api.dexscreener.com"
HEADERS = {"User-Agent": "memecoin-screener/1.0", "Accept": "application/json"}


def get(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode())


def candidate_tokens(chain):
    """Latest token profiles + boosted tokens -> {(chain, address)}."""
    found = set()
    for path in ("/token-profiles/latest/v1", "/token-boosts/latest/v1", "/token-boosts/top/v1"):
        try:
            for t in get(BASE + path):
                if chain and t.get("chainId") != chain:
                    continue
                found.add((t["chainId"], t["tokenAddress"]))
        except Exception as e:
            print(f"warn: {path} failed: {e}", file=sys.stderr)
    return found


def fetch_pairs(tokens):
    """Batch lookup (30 addresses per call, per chain). Keep best-liquidity pair per token."""
    by_chain = {}
    for chain, addr in tokens:
        by_chain.setdefault(chain, []).append(addr)
    best = {}
    for chain, addrs in by_chain.items():
        for i in range(0, len(addrs), 30):
            chunk = addrs[i:i + 30]
            try:
                pairs = get(f"{BASE}/tokens/v1/{chain}/{','.join(chunk)}")
            except Exception as e:
                print(f"warn: lookup failed on {chain}: {e}", file=sys.stderr)
                continue
            for p in pairs or []:
                key = (p["chainId"], p["baseToken"]["address"])
                liq = (p.get("liquidity") or {}).get("usd") or 0
                if key not in best or liq > ((best[key].get("liquidity") or {}).get("usd") or 0):
                    best[key] = p
            time.sleep(0.3)  # stay polite to the rate limit
    return list(best.values())


def evaluate(p, args):
    """Return (score, reasons) or None if the token fails a hard filter."""
    liq = (p.get("liquidity") or {}).get("usd") or 0
    vol24 = (p.get("volume") or {}).get("h24") or 0
    vol1 = (p.get("volume") or {}).get("h1") or 0
    pc = p.get("priceChange") or {}
    tx1 = (p.get("txns") or {}).get("h1") or {}
    buys, sells = tx1.get("buys", 0), tx1.get("sells", 0)
    fdv = p.get("fdv") or 0
    created = p.get("pairCreatedAt")
    age_h = (time.time() * 1000 - created) / 3.6e6 if created else 0

    # ---- Hard filters: skip anything that looks like a trap ----
    if liq < args.min_liq:
        return None
    if age_h < args.min_age_hours:
        return None  # first hours are where most rugs and snipes happen
    if vol24 < liq * 0.2:
        return None  # dead
    if vol24 > liq * 50:
        return None  # suspicious churn / wash trading
    if buys + sells < 20:
        return None  # too few trades to mean anything
    if sells > 0 and buys / sells < 0.6:
        return None  # sell pressure
    if (pc.get("h24") or 0) > 1000:
        return None  # already a vertical candle, you'd be exit liquidity
    if fdv and liq and fdv / liq > 400:
        return None  # price propped up by a sliver of liquidity

    # ---- Score (0-100) ----
    score, why = 0, []
    liq_pts = min(liq / 250_000, 1) * 25
    score += liq_pts
    why.append(f"liq ${liq:,.0f}")

    ratio = buys / max(sells, 1)
    bs_pts = min(max(ratio - 1, 0), 1) * 20
    score += bs_pts
    why.append(f"buy/sell {ratio:.2f}")

    h1, h6 = pc.get("h1") or 0, pc.get("h6") or 0
    if 0 < h1 < 40:
        score += 15
    if 0 < h6 < 120:
        score += 15
    why.append(f"1h {h1:+.0f}% / 6h {h6:+.0f}%")

    vol_accel = (vol1 * 24) / vol24 if vol24 else 0  # >1 = volume picking up
    score += min(vol_accel, 2) / 2 * 15
    why.append(f"vol accel {vol_accel:.1f}x")

    if 24 <= age_h <= 24 * 30:
        score += 10
    why.append(f"age {age_h:.0f}h")
    return round(score, 1), why


def scan(args):
    toks = candidate_tokens(args.chain)
    pairs = fetch_pairs(toks)
    results = []
    for p in pairs:
        ev = evaluate(p, args)
        if ev:
            results.append((ev[0], ev[1], p))
    results.sort(key=lambda x: x[0], reverse=True)

    print(f"\n=== {time.strftime('%Y-%m-%d %H:%M:%S')} | {len(toks)} candidates, "
          f"{len(results)} passed filters ===")
    for score, why, p in results[: args.top]:
        b = p["baseToken"]
        print(f"[{score:5.1f}] {b['symbol']:<10} {p['chainId']:<9} ${p.get('priceUsd', '?')}")
        print(f"        {' | '.join(why)}")
        print(f"        {p['url']}")
    if not results:
        print("Nothing passed the filters. That's a valid answer: no trade.")
    print("\nNOT financial advice. Verify contract safety (rugcheck.xyz for Solana, "
          "tokensniffer / honeypot.is for EVM) before putting any money in.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chain", help="e.g. solana, base, ethereum, bsc")
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--min-liq", type=float, default=25_000)
    ap.add_argument("--min-age-hours", type=float, default=12)
    ap.add_argument("--loop", type=int, default=0, help="rescan every N seconds")
    args = ap.parse_args()
    while True:
        scan(args)
        if not args.loop:
            break
        time.sleep(args.loop)


if __name__ == "__main__":
    main()
