#!/usr/bin/env python3
"""
One-shot scan + phone alert. Designed to be run on a schedule (GitHub Actions).

Each run:
  1. Fills in 1h/6h/24h outcomes for earlier candidates (tracker.py).
  2. Scans DexScreener and scores tokens.
  3. For tokens at or above MIN_SCORE that you haven't been alerted on in 24h, runs a
     contract safety check (safety.py). Only tokens that PASS are sent to your phone.
  4. Logs every candidate (alerted or not) so summary.md can show whether any of this works.

Env vars:
    NTFY_TOPIC       required. A long random string; topics are public by name.
    MIN_SCORE        optional, default 60
    CHAIN            optional, e.g. solana (default: all chains)
    REQUIRE_SAFETY   optional, default 1. With 1, a token whose safety check could not be
                     completed is NOT alerted (it is retried on later scans). Set to 0 to
                     get alerts marked "SAFETY UNCHECKED" instead.
"""
import json
import os
import sys
import time
import urllib.request
from types import SimpleNamespace

from memecoin_screener import candidate_tokens, fetch_pairs, evaluate
import safety
import tracker

SEEN_FILE = "seen.json"
REALERT_AFTER_S = 24 * 3600


def load_seen():
    try:
        with open(SEEN_FILE) as f:
            return json.load(f)
    except Exception:
        return {}


def notify(topic, title, body, url):
    req = urllib.request.Request(
        f"https://ntfy.sh/{topic}",
        data=body.encode("utf-8"),
        headers={"Title": title, "Click": url, "Priority": "high", "Tags": "rotating_light"},
        method="POST",
    )
    urllib.request.urlopen(req, timeout=15).read()


def main():
    topic = os.environ.get("NTFY_TOPIC")
    if not topic:
        if os.environ.get("GITHUB_EVENT_NAME") == "schedule":
            # Quietly skip scheduled runs until the secret exists (avoids failure emails).
            print("NTFY_TOPIC secret is not set yet; skipping this scheduled run.")
            sys.exit(0)
        sys.exit("Set NTFY_TOPIC")
    if os.environ.get("SEND_TEST") == "1":
        try:
            notify(topic, "Screener test", "If you can read this, phone alerts work.", "https://github.com")
            print("test notification sent")
        except Exception as e:
            sys.exit(f"test notification failed: {e}")
    min_score = float(os.environ.get("MIN_SCORE", "60"))
    chain = os.environ.get("CHAIN") or None
    require_safety = os.environ.get("REQUIRE_SAFETY", "1") != "0"

    # Never let logging break alerting.
    try:
        tracker.update_outcomes()
    except Exception as e:
        print(f"tracker update failed: {e}", file=sys.stderr)

    args = SimpleNamespace(chain=chain, min_liq=25_000, min_age_hours=12)
    seen = load_seen()
    now = time.time()
    seen = {k: t for k, t in seen.items() if now - t < REALERT_AFTER_S}

    # When was each coin first alerted? (seen.json forgets after 24h; the log does not.)
    first_alert = {}
    try:
        for r in tracker._load():
            if r.get("alerted") == "1":
                k, t = f"{r['chain']}:{r['address']}", int(r["ts"])
                if k not in first_alert or t < first_alert[k]:
                    first_alert[k] = t
    except Exception as e:
        print(f"could not read alert history: {e}", file=sys.stderr)

    cands = []
    sources = candidate_tokens(chain)
    src_of = {(c, a.lower()): s for (c, a), s in sources.items()}
    for p in fetch_pairs(sources):
        ev = evaluate(p, args)
        if ev:
            cands.append((ev[0], ev[1], p))
    cands.sort(key=lambda x: x[0], reverse=True)

    entries, sent = [], 0
    counts = {"pass": 0, "fail": 0, "unknown": 0}
    for score, why, p in cands:
        key = f"{p['chainId']}:{p['baseToken']['address']}"
        if score < min_score:
            entries.append({"pair": p, "score": score, "alerted": False, "safety": "unchecked"})
            continue
        if key in seen:
            continue  # already alerted in the last 24h; its alert row exists

        res = safety.check(p["chainId"], p["baseToken"]["address"])
        counts[res["status"]] += 1
        ok = res["status"] == "pass" or (res["status"] == "unknown" and not require_safety)
        if not ok:
            entries.append({"pair": p, "score": score, "alerted": False,
                            "safety": res["status"], "notes": res["notes"], "metrics": res.get("metrics")})
            continue

        sym = p["baseToken"]["symbol"].encode("ascii", "ignore").decode() or "TOKEN"
        label = "safety pass" if res["status"] == "pass" else "SAFETY UNCHECKED"
        prior = first_alert.get(key)
        title = f"{'REPEAT ' if prior else ''}{sym} on {p['chainId']} - score {score:.0f} ({label})"
        body = ((f"Repeat alert: first alerted {(now - prior) / 3600:.0f}h ago.\n" if prior else "") +
                " | ".join(why) + "\n" + "; ".join(res["notes"]) +
                "\nScreener hit, not a prediction. Size small.")
        try:
            notify(topic, title, body, p["url"])
        except Exception as e:
            print(f"alert failed for {sym}: {e}", file=sys.stderr)
            entries.append({"pair": p, "score": score, "alerted": False, "safety": res["status"],
                            "notes": res["notes"] + ["alert send failed"], "metrics": res.get("metrics")})
            continue
        seen[key] = now
        sent += 1
        entries.append({"pair": p, "score": score, "alerted": True,
                        "safety": res["status"], "notes": res["notes"], "metrics": res.get("metrics")})

    with open(SEEN_FILE, "w") as f:
        json.dump(seen, f)
    for e in entries:
        e["source"] = src_of.get((e["pair"]["chainId"], e["pair"]["baseToken"]["address"].lower()), "dex")
    try:
        tracker.log_many(entries, now)
    except Exception as e:
        print(f"log failed: {e}", file=sys.stderr)

    print(f"{len(cands)} candidates | safety checked: {counts} | {sent} alerts sent")
    if counts["unknown"] and not (counts["pass"] or counts["fail"]):
        print("WARNING: every safety check came back unknown; check that the "
              "RugCheck/GoPlus APIs are reachable and unchanged.", file=sys.stderr)


if __name__ == "__main__":
    main()
