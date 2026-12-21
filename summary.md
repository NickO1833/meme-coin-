# Screener results
_Updated 2026-12-21 00:18 UTC. 123 candidates logged, 45 alerted (27 distinct coins, 18 repeats)._

## Paper trades: $10 on every coin
Rule, fixed in advance: buy $10 of the coin at the price when it is logged. Sell it all at +100% (counted at exactly +100%), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 32 | 16 | 50% | -$5.08 | -$0.16 | +$10.00 | -$4.61 | 8 |
| Alerted, first alert per coin only | 17 | 8 | 47% | +$4.31 | +$0.25 | +$10.00 | -$4.61 | 5 |
| Other candidates (not alerted) | 55 | 17 | 31% | -$13.83 | -$0.25 | +$10.00 | -$5.91 | 15 |

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-20 22:55 | LAMPORT | not alerted | stop | 2.9h | -$3.28 |
| 2026-12-20 22:10 | CBUCKS | repeat alert | time | 24.0h | +$0.37 |
| 2026-12-20 22:05 | MEH | not alerted | stop | 2.0h | -$3.43 |
| 2026-12-20 21:56 | MEH | alerted | stop | 0.9h | -$3.41 |
| 2026-12-20 21:55 | ZOGE | repeat alert | time | 24.0h | +$0.49 |
| 2026-12-20 21:45 | ETHER | alerted | stop | 1.7h | -$3.18 |
| 2026-12-20 21:15 | ZOGE | not alerted | time | 24.0h | +$1.92 |
| 2026-12-20 21:10 | INSTAR | not alerted | stop | 1.1h | -$3.43 |
| 2026-12-20 21:05 | JIMMY | repeat alert | time | 24.0h | -$1.44 |
| 2026-12-20 21:05 | FLOKIMAS | failed safety | stop | 1.0h | -$3.36 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 45 | +1% (43) | +3% (36) | -1% (34) | 50% | 1 |
| Alerted, first alert per coin only | 27 | +1% (25) | +2% (20) | -7% (20) | 45% | 1 |
| Failed safety (not alerted) | 2 | -14% (2) | -9% (1) | +20% (1) | 100% | 0 |
| Other candidates (not alerted) | 76 | -1% (70) | -6% (60) | -10% (57) | 40% | 6 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 28 | -1% (26) | -10% (22) | -15% (21) | 29% | 2 |
| Score 40-60 | 43 | -1% (40) | +2% (33) | +2% (31) | 52% | 4 |
| Score 60+ | 52 | +0% (49) | +1% (42) | -6% (40) | 48% | 1 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 29 | +22% | -14% | 21% | 7% | 21% | 7% |
| Alerted, first alert per coin only | 15 | +41% | -15% | 33% | 13% | 27% | 13% |
| Other candidates (not alerted) | 49 | +28% | -26% | 35% | 18% | 39% | 22% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 29 | +1% | -2% | -100% |
| Alerted (passed safety) | Stop at -30% | 29 | +1% | -1% | -46% |
| Alerted (passed safety) | Take profit at +100% | 29 | +4% | -0% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 29 | +4% | +2% | -46% |
| Alerted, first alert per coin only | Hold 24h | 15 | -3% | -2% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 15 | -3% | +3% | -46% |
| Alerted, first alert per coin only | Take profit at +100% | 15 | +8% | +2% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 15 | +8% | +7% | -46% |
| Other candidates (not alerted) | Hold 24h | 49 | -10% | -3% | -99% |
| Other candidates (not alerted) | Stop at -30% | 49 | -14% | -2% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 49 | -7% | +5% | -98% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 49 | -14% | +0% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 102 | 38 | 92 | -5% | -4% | 45% |
| GeckoTerminal trending only | 21 | 7 | 0 | - | - | - |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 52 high-scoring tokens checked: 45 passed, 2 failed, 5 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
