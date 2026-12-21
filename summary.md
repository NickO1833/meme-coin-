# Screener results
_Updated 2026-12-21 14:40 UTC. 143 candidates logged, 54 alerted (33 distinct coins, 21 repeats)._

## Paper trades: $10 on every coin
Rule, fixed in advance: buy $10 of the coin at the price when it is logged. Sell it all at +100% (counted at exactly +100%), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 35 | 16 | 46% | -$14.61 | -$0.42 | +$10.00 | -$4.62 | 14 |
| Alerted, first alert per coin only | 19 | 8 | 42% | -$3.35 | -$0.18 | +$10.00 | -$4.62 | 9 |
| Other candidates (not alerted) | 61 | 18 | 30% | -$29.51 | -$0.48 | +$10.00 | -$5.91 | 20 |

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-21 12:55 | MISANTHROPIC | not alerted | stop | 0.2h | -$4.27 |
| 2026-12-21 10:05 | LAURA | alerted | stop | 14.1h | -$4.62 |
| 2026-12-21 08:00 | GOAT | not alerted | time | 24.0h | +$1.67 |
| 2026-12-21 07:55 | INSTAR | alerted | stop | 3.7h | -$3.05 |
| 2026-12-21 07:48 | e/opt | not alerted | stop | 7.6h | -$3.09 |
| 2026-12-21 07:05 | SAKURA  | not alerted | stop | 11.0h | -$3.67 |
| 2026-12-21 05:00 | STEVE | not alerted | stop | 20.4h | -$3.07 |
| 2026-12-21 02:55 | PEPEMAS | not alerted | stop | 6.9h | -$3.24 |
| 2026-12-21 00:35 | Jesus | repeat alert | time | 24.0h | -$1.87 |
| 2026-12-20 22:55 | LAMPORT | not alerted | stop | 2.9h | -$3.28 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 54 | +1% (52) | -1% (51) | -1% (36) | 50% | 1 |
| Alerted, first alert per coin only | 33 | +1% (31) | -2% (31) | -7% (20) | 45% | 1 |
| Failed safety (not alerted) | 2 | -14% (2) | -55% (2) | +20% (1) | 100% | 0 |
| Other candidates (not alerted) | 87 | -1% (81) | -6% (81) | -10% (60) | 40% | 7 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 33 | -3% (32) | -10% (30) | -17% (22) | 27% | 3 |
| Score 40-60 | 49 | -1% (45) | +1% (46) | +2% (33) | 52% | 4 |
| Score 60+ | 61 | -0% (58) | -2% (58) | -6% (42) | 48% | 1 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 31 | +19% | -15% | 19% | 6% | 23% | 6% |
| Alerted, first alert per coin only | 15 | +41% | -15% | 33% | 13% | 27% | 13% |
| Other candidates (not alerted) | 52 | +28% | -27% | 35% | 17% | 40% | 25% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 31 | +1% | -3% | -100% |
| Alerted (passed safety) | Stop at -30% | 31 | -3% | -2% | -46% |
| Alerted (passed safety) | Take profit at +100% | 31 | +4% | -0% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 31 | +1% | -0% | -46% |
| Alerted, first alert per coin only | Hold 24h | 15 | -3% | -2% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 15 | -3% | +3% | -46% |
| Alerted, first alert per coin only | Take profit at +100% | 15 | +8% | +2% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 15 | +8% | +7% | -46% |
| Other candidates (not alerted) | Hold 24h | 52 | -12% | -5% | -99% |
| Other candidates (not alerted) | Stop at -30% | 52 | -17% | -3% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 52 | -8% | +2% | -99% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 52 | -14% | -1% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 110 | 41 | 97 | -7% | -5% | 44% |
| GeckoTerminal trending only | 33 | 13 | 0 | - | - | - |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 61 high-scoring tokens checked: 54 passed, 2 failed, 5 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
