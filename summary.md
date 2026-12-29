# Screener results
_Updated 2026-12-29 23:25 UTC. 555 candidates logged, 226 alerted (114 distinct coins, 112 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 206 | 64 | 31% | -$116.17 | -$0.56 | +$15.00 | -$9.72 | 15 |
| Alerted, first alert per coin only | 101 | 27 | 27% | -$45.22 | -$0.45 | +$15.00 | -$9.72 | 8 |
| Other candidates (not alerted) | 301 | 94 | 31% | -$207.27 | -$0.69 | +$15.00 | -$10.00 | 20 |

Check against the old sell point (+$10): on the 507 trades that are closed under both rules, the current rule made -$323.44 and the old one -$231.30.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-29 22:15 | TROLL | repeat alert | time | 24.0h | +$0.35 |
| 2026-12-29 21:15 | RUSH | not alerted | time | 24.0h | +$0.79 |
| 2026-12-29 20:35 | CBUCKS | repeat alert | time | 24.0h | +$0.65 |
| 2026-12-29 20:10 | Max | alerted | target | 4.4h | +$15.00 |
| 2026-12-29 18:30 | PEPEX | failed safety | stop | 17.0h | -$3.35 |
| 2026-12-29 17:55 | Opium | not alerted | stop | 0.2h | -$3.74 |
| 2026-12-29 17:30 | pippin | repeat alert | time | 24.0h | -$0.36 |
| 2026-12-29 17:30 | Ban | failed safety | time | 24.0h | +$1.93 |
| 2026-12-29 17:30 | TAPP | not alerted | stop | 23.7h | -$3.07 |
| 2026-12-29 17:00 | baton | alerted | time | 24.0h | +$2.46 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 325 | -$0.67 | - | - | - |
| Skip coins under 2 days old | 232 | -$0.40 | 93 | -$1.37 | 3% |
| Skip coins already up 100%+ the day before | 228 | -$0.44 | 97 | -$1.23 | 6% |
| Skip both kinds | 209 | -$0.38 | 116 | -$1.20 | 5% |

Trades counted so far: 325. Newer ones still in their first day, not counted yet: 47. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 226 | -1% (223) | -3% (222) | -9% (207) | 33% | 24 |
| Alerted, first alert per coin only | 114 | -0% (112) | -4% (112) | -15% (103) | 29% | 22 |
| Failed safety (not alerted) | 16 | +2% (16) | +7% (16) | -4% (14) | 50% | 4 |
| Other candidates (not alerted) | 313 | -1% (307) | -5% (307) | -11% (287) | 34% | 37 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 140 | -1% (139) | -8% (137) | -19% (130) | 32% | 22 |
| Score 40-60 | 160 | -1% (156) | -1% (157) | -8% (146) | 36% | 14 |
| Score 60+ | 255 | -1% (251) | -3% (251) | -9% (232) | 34% | 29 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 202 | +13% | -19% | 17% | 6% | 39% | 16% |
| Alerted, first alert per coin only | 98 | +19% | -33% | 29% | 12% | 52% | 29% |
| Other candidates (not alerted) | 279 | +19% | -25% | 22% | 10% | 43% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 202 | -9% | -14% | -100% |
| Alerted (passed safety) | Stop at -30% | 202 | -11% | -9% | -97% |
| Alerted (passed safety) | Take profit at +100% | 202 | -8% | -9% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 202 | -9% | -4% | -97% |
| Alerted, first alert per coin only | Hold 24h | 98 | -16% | -22% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 98 | -30% | -11% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 98 | -12% | -10% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 98 | -16% | -1% | -97% |
| Other candidates (not alerted) | Hold 24h | 279 | -11% | -14% | -100% |
| Other candidates (not alerted) | Stop at -30% | 279 | -16% | -7% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 279 | -10% | -10% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 279 | -14% | -5% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 242 | 95 | 226 | -7% | -10% | 42% |
| GeckoTerminal trending only | 309 | 129 | 279 | -12% | -18% | 28% |
| Found by both | 4 | 2 | 3 | -39% | -37% | 33% |

## Safety check coverage
Of 255 high-scoring tokens checked: 228 passed, 16 failed, 11 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
