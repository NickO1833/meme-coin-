# Screener results
_Updated 2026-12-22 14:20 UTC. 194 candidates logged, 75 alerted (44 distinct coins, 31 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 51 | 17 | 33% | -$44.08 | -$0.86 | +$15.00 | -$5.16 | 19 |
| Alerted, first alert per coin only | 30 | 7 | 23% | -$34.88 | -$1.16 | +$15.00 | -$5.16 | 9 |
| Other candidates (not alerted) | 87 | 21 | 24% | -$72.10 | -$0.83 | +$15.00 | -$5.91 | 24 |

Check against the old sell point (+$10): on the 138 trades that are closed under both rules, the current rule made -$116.18 and the old one -$99.60.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-22 13:40 | QRL | not alerted | time | 24.0h | -$1.33 |
| 2026-12-22 13:15 | CLAUDIA | alerted | time | 24.0h | -$0.67 |
| 2026-12-22 10:45 | SANTADOGE | alerted | stop | 0.5h | -$3.80 |
| 2026-12-22 10:35 | BOB | not alerted | time | 24.0h | -$0.59 |
| 2026-12-22 10:35 | ALI | not alerted | time | 24.0h | -$1.91 |
| 2026-12-22 10:05 | GOAT | repeat alert | time | 24.0h | +$2.68 |
| 2026-12-22 09:00 | CLAUDIA | not alerted | time | 24.0h | -$0.32 |
| 2026-12-22 08:05 | BANTHROPIC | not alerted | stop | 8.8h | -$3.87 |
| 2026-12-22 07:30 | Surplus | not alerted | time | 24.0h | -$0.63 |
| 2026-12-22 05:00 | Cheese | not alerted | stop | 4.3h | -$3.48 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 75 | -0% (72) | -2% (68) | -11% (54) | 37% | 4 |
| Alerted, first alert per coin only | 44 | +0% (42) | -3% (40) | -14% (33) | 27% | 4 |
| Failed safety (not alerted) | 3 | +2% (3) | -55% (2) | -40% (2) | 50% | 1 |
| Other candidates (not alerted) | 116 | -1% (109) | -5% (112) | -13% (87) | 31% | 11 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 49 | -2% (48) | -8% (48) | -18% (33) | 24% | 5 |
| Score 40-60 | 59 | -0% (55) | +1% (57) | -6% (49) | 37% | 6 |
| Score 60+ | 86 | -0% (81) | -3% (77) | -11% (61) | 36% | 5 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 49 | +16% | -21% | 12% | 4% | 31% | 12% |
| Alerted, first alert per coin only | 28 | +17% | -20% | 18% | 7% | 43% | 21% |
| Other candidates (not alerted) | 79 | +21% | -25% | 24% | 11% | 37% | 25% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 49 | -11% | -13% | -100% |
| Alerted (passed safety) | Stop at -30% | 49 | -11% | -8% | -52% |
| Alerted (passed safety) | Take profit at +100% | 49 | -11% | -11% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 49 | -11% | -7% | -52% |
| Alerted, first alert per coin only | Hold 24h | 28 | -13% | -21% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 28 | -13% | -11% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 28 | -13% | -19% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 28 | -13% | -8% | -52% |
| Other candidates (not alerted) | Hold 24h | 79 | -14% | -13% | -100% |
| Other candidates (not alerted) | Stop at -30% | 79 | -16% | -8% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 79 | -12% | -9% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 79 | -14% | -7% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 130 | 50 | 110 | -9% | -6% | 42% |
| GeckoTerminal trending only | 64 | 25 | 33 | -18% | -39% | 6% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 86 high-scoring tokens checked: 75 passed, 3 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
