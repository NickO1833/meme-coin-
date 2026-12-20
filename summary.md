# Screener results
_Updated 2026-12-20 21:05 UTC. 117 candidates logged, 43 alerted (27 distinct coins, 16 repeats)._

## Paper trades: $10 on every coin
Rule, fixed in advance: buy $10 of the coin at the price when it is logged. Sell it all at +100% (counted at exactly +100%), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 27 | 14 | 52% | +$2.09 | +$0.08 | +$10.00 | -$4.61 | 11 |
| Alerted, first alert per coin only | 15 | 8 | 53% | +$10.90 | +$0.73 | +$10.00 | -$4.61 | 7 |
| Other candidates (not alerted) | 51 | 16 | 31% | -$5.61 | -$0.11 | +$10.00 | -$5.91 | 15 |

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-20 21:05 | FLOKIMAS | failed safety | stop | 1.0h | -$3.36 |
| 2026-12-20 20:55 | ODALL | alerted | time | 24.0h | +$1.07 |
| 2026-12-20 20:55 | three | not alerted | time | 24.0h | -$2.63 |
| 2026-12-20 20:50 | JIMMY | not alerted | time | 24.0h | -$1.40 |
| 2026-12-20 20:35 | CBUCKS | not alerted | time | 24.0h | -$0.68 |
| 2026-12-20 18:55 | WASTED | alerted | time | 24.0h | -$1.15 |
| 2026-12-20 18:05 | Jesus | not alerted | stop | 20.5h | -$3.27 |
| 2026-12-20 17:35 | SVAG | not alerted | time | 24.0h | -$2.09 |
| 2026-12-20 17:05 | GOAT | repeat alert | stop | 7.0h | -$3.38 |
| 2026-12-20 16:20 | Rizzmas | repeat alert | time | 24.0h | -$0.86 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 43 | +1% (39) | +3% (36) | -1% (30) | 50% | 1 |
| Alerted, first alert per coin only | 27 | +1% (23) | +2% (20) | -7% (20) | 45% | 1 |
| Failed safety (not alerted) | 2 | -14% (2) | -9% (1) | +20% (1) | 100% | 0 |
| Other candidates (not alerted) | 72 | -2% (66) | -6% (60) | -10% (53) | 40% | 6 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 27 | -0% (25) | -10% (22) | -15% (20) | 30% | 2 |
| Score 40-60 | 40 | -2% (37) | +2% (33) | -0% (28) | 50% | 4 |
| Score 60+ | 50 | +0% (45) | +1% (42) | -6% (36) | 47% | 1 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 25 | +29% | -14% | 24% | 8% | 20% | 8% |
| Alerted, first alert per coin only | 15 | +41% | -15% | 33% | 13% | 27% | 13% |
| Other candidates (not alerted) | 45 | +28% | -25% | 36% | 18% | 36% | 24% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 25 | +1% | -1% | -100% |
| Alerted (passed safety) | Stop at -30% | 25 | +1% | +1% | -46% |
| Alerted (passed safety) | Take profit at +100% | 25 | +8% | +2% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 25 | +8% | +3% | -46% |
| Alerted, first alert per coin only | Hold 24h | 15 | -3% | -2% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 15 | -3% | +3% | -46% |
| Alerted, first alert per coin only | Take profit at +100% | 15 | +8% | +2% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 15 | +8% | +7% | -46% |
| Other candidates (not alerted) | Hold 24h | 45 | -10% | -3% | -99% |
| Other candidates (not alerted) | Stop at -30% | 45 | -14% | -0% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 45 | -7% | +3% | -98% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 45 | -14% | +2% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 97 | 36 | 84 | -5% | -4% | 44% |
| GeckoTerminal trending only | 20 | 7 | 0 | - | - | - |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 50 high-scoring tokens checked: 43 passed, 2 failed, 5 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
