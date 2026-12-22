# Screener results
_Updated 2026-12-22 02:10 UTC. 176 candidates logged, 65 alerted (38 distinct coins, 27 repeats)._

## Paper trades: $10 on every coin
Rule, fixed in advance: buy $10 of the coin at the price when it is logged. Sell it all at +100% (counted at exactly +100%), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 48 | 17 | 35% | -$37.01 | -$0.77 | +$10.00 | -$5.16 | 12 |
| Alerted, first alert per coin only | 28 | 8 | 29% | -$25.13 | -$0.90 | +$10.00 | -$5.16 | 5 |
| Other candidates (not alerted) | 78 | 20 | 26% | -$62.65 | -$0.80 | +$10.00 | -$5.91 | 25 |

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-22 02:00 | BANTHROPIC | alerted | stop | 2.3h | -$3.14 |
| 2026-12-22 01:50 | Jesus | repeat alert | time | 24.0h | +$2.71 |
| 2026-12-22 01:45 | three | repeat alert | time | 24.0h | -$1.81 |
| 2026-12-22 01:15 | FLOAT | not alerted | time | 24.0h | -$1.68 |
| 2026-12-22 01:00 | Punch | alerted | time | 24.0h | -$1.36 |
| 2026-12-22 00:50 | SKYAI | not alerted | stop | 4.6h | -$3.06 |
| 2026-12-22 00:35 | Jesus | not alerted | time | 24.0h | +$1.10 |
| 2026-12-22 00:18 | NYAN | alerted | time | 24.0h | -$1.21 |
| 2026-12-21 22:55 | SLOP | not alerted | stop | 0.4h | -$4.12 |
| 2026-12-21 22:40 | CBUCKS | repeat alert | time | 24.0h | -$1.42 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 65 | +0% (62) | -2% (56) | -11% (49) | 39% | 3 |
| Alerted, first alert per coin only | 38 | +1% (36) | -2% (35) | -12% (29) | 31% | 3 |
| Failed safety (not alerted) | 2 | -14% (2) | -55% (2) | -40% (2) | 50% | 1 |
| Other candidates (not alerted) | 109 | -1% (104) | -6% (92) | -14% (78) | 33% | 9 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 47 | -2% (46) | -11% (36) | -16% (30) | 27% | 3 |
| Score 40-60 | 56 | -0% (53) | +2% (50) | -8% (43) | 40% | 6 |
| Score 60+ | 73 | -0% (69) | -2% (64) | -11% (56) | 38% | 4 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 44 | +17% | -20% | 14% | 5% | 27% | 9% |
| Alerted, first alert per coin only | 24 | +21% | -17% | 21% | 8% | 38% | 17% |
| Other candidates (not alerted) | 70 | +22% | -26% | 26% | 13% | 39% | 26% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 44 | -11% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 44 | -11% | -7% | -46% |
| Alerted (passed safety) | Take profit at +100% | 44 | -11% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 44 | -11% | -5% | -46% |
| Alerted, first alert per coin only | Hold 24h | 24 | -12% | -16% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 24 | -12% | -7% | -46% |
| Alerted, first alert per coin only | Take profit at +100% | 24 | -12% | -13% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 24 | -12% | -4% | -46% |
| Other candidates (not alerted) | Hold 24h | 70 | -14% | -11% | -100% |
| Other candidates (not alerted) | Stop at -30% | 70 | -17% | -7% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 70 | -13% | -6% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 70 | -16% | -5% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 124 | 47 | 105 | -9% | -5% | 43% |
| GeckoTerminal trending only | 52 | 18 | 24 | -30% | -41% | 4% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 73 high-scoring tokens checked: 65 passed, 2 failed, 6 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
