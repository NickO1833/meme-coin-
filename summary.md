# Screener results
_Updated 2026-12-22 09:35 UTC. 184 candidates logged, 70 alerted (41 distinct coins, 29 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 48 | 16 | 33% | -$42.28 | -$0.88 | +$15.00 | -$5.16 | 17 |
| Alerted, first alert per coin only | 28 | 7 | 25% | -$30.41 | -$1.09 | +$15.00 | -$5.16 | 8 |
| Other candidates (not alerted) | 84 | 21 | 25% | -$68.26 | -$0.81 | +$15.00 | -$5.91 | 22 |

Check against the old sell point (+$10): on the 132 trades that are closed under both rules, the current rule made -$110.55 and the old one -$93.97.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-22 09:00 | CLAUDIA | not alerted | time | 24.0h | -$0.32 |
| 2026-12-22 08:05 | BANTHROPIC | not alerted | stop | 8.8h | -$3.87 |
| 2026-12-22 07:30 | Surplus | not alerted | time | 24.0h | -$0.63 |
| 2026-12-22 05:00 | Cheese | not alerted | stop | 4.3h | -$3.48 |
| 2026-12-22 03:15 | SENSE | not alerted | time | 24.0h | +$0.30 |
| 2026-12-22 02:15 | QUADRA | not alerted | time | 24.0h | -$0.19 |
| 2026-12-22 02:00 | BANTHROPIC | alerted | stop | 2.3h | -$3.14 |
| 2026-12-22 01:50 | Jesus | repeat alert | time | 24.0h | +$2.71 |
| 2026-12-22 01:45 | three | repeat alert | time | 24.0h | -$1.81 |
| 2026-12-22 01:15 | FLOAT | not alerted | time | 24.0h | -$1.68 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 70 | +0% (66) | -2% (68) | -11% (51) | 37% | 3 |
| Alerted, first alert per coin only | 41 | +1% (38) | -3% (40) | -14% (31) | 29% | 3 |
| Failed safety (not alerted) | 2 | -14% (2) | -55% (2) | -40% (2) | 50% | 1 |
| Other candidates (not alerted) | 112 | -1% (107) | -6% (110) | -12% (83) | 33% | 10 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 48 | -2% (47) | -8% (47) | -17% (31) | 26% | 4 |
| Score 40-60 | 57 | -1% (54) | +1% (56) | -6% (47) | 38% | 6 |
| Score 60+ | 79 | -0% (74) | -3% (77) | -12% (58) | 36% | 4 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 46 | +16% | -21% | 13% | 4% | 30% | 11% |
| Alerted, first alert per coin only | 26 | +18% | -20% | 19% | 8% | 42% | 19% |
| Other candidates (not alerted) | 75 | +21% | -25% | 24% | 12% | 37% | 25% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 46 | -11% | -12% | -100% |
| Alerted (passed safety) | Stop at -30% | 46 | -12% | -8% | -46% |
| Alerted (passed safety) | Take profit at +100% | 46 | -11% | -10% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 46 | -12% | -6% | -46% |
| Alerted, first alert per coin only | Hold 24h | 26 | -13% | -19% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 26 | -13% | -9% | -46% |
| Alerted, first alert per coin only | Take profit at +100% | 26 | -13% | -16% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 26 | -13% | -6% | -46% |
| Other candidates (not alerted) | Hold 24h | 75 | -14% | -12% | -100% |
| Other candidates (not alerted) | Stop at -30% | 75 | -16% | -7% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 75 | -11% | -7% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 75 | -14% | -6% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 124 | 47 | 105 | -9% | -5% | 43% |
| GeckoTerminal trending only | 60 | 23 | 31 | -18% | -38% | 6% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 79 high-scoring tokens checked: 70 passed, 2 failed, 7 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
