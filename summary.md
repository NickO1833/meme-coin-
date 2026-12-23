# Screener results
_Updated 2026-12-23 06:10 UTC. 234 candidates logged, 90 alerted (50 distinct coins, 40 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 66 | 22 | 33% | -$49.40 | -$0.75 | +$15.00 | -$5.16 | 19 |
| Alerted, first alert per coin only | 37 | 9 | 24% | -$47.07 | -$1.27 | +$15.00 | -$5.16 | 8 |
| Other candidates (not alerted) | 116 | 30 | 26% | -$104.90 | -$0.90 | +$15.00 | -$7.35 | 20 |

Check against the old sell point (+$10): on the 182 trades that are closed under both rules, the current rule made -$154.30 and the old one -$127.12.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-23 05:15 | RATTLE | not alerted | stop | 9.0h | -$3.04 |
| 2026-12-23 03:45 | AgenC | not alerted | time | 24.0h | -$1.55 |
| 2026-12-23 03:30 | noice | alerted | time | 24.0h | +$0.53 |
| 2026-12-23 03:10 | GOAT | not alerted | stop | 17.0h | -$3.13 |
| 2026-12-23 03:00 | PEPEMAS | failed safety | stop | 16.5h | -$3.04 |
| 2026-12-23 02:15 | GRIFFAIN | alerted | time | 24.0h | +$0.51 |
| 2026-12-23 02:15 | SKYAI | repeat alert | time | 24.0h | +$11.75 |
| 2026-12-23 01:55 | Jesus | repeat alert | time | 24.0h | -$0.11 |
| 2026-12-23 01:00 | noice | not alerted | time | 24.0h | +$2.53 |
| 2026-12-23 00:45 | GRIFFAIN | not alerted | time | 24.0h | +$1.10 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 90 | -0% (87) | -2% (85) | -10% (68) | 38% | 5 |
| Alerted, first alert per coin only | 50 | +0% (47) | -3% (47) | -13% (40) | 30% | 5 |
| Failed safety (not alerted) | 5 | +6% (5) | +6% (5) | -40% (2) | 50% | 1 |
| Other candidates (not alerted) | 139 | -1% (133) | -6% (133) | -11% (112) | 34% | 15 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 56 | -1% (55) | -11% (53) | -18% (48) | 25% | 9 |
| Score 40-60 | 75 | -0% (71) | +0% (72) | -4% (57) | 42% | 6 |
| Score 60+ | 103 | -0% (99) | -2% (98) | -10% (77) | 38% | 6 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 63 | +16% | -21% | 13% | 5% | 32% | 11% |
| Alerted, first alert per coin only | 35 | +17% | -25% | 17% | 6% | 46% | 20% |
| Other candidates (not alerted) | 104 | +21% | -25% | 26% | 12% | 38% | 25% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 63 | -9% | -11% | -100% |
| Alerted (passed safety) | Stop at -30% | 63 | -11% | -7% | -52% |
| Alerted (passed safety) | Take profit at +100% | 63 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 63 | -11% | -6% | -52% |
| Alerted, first alert per coin only | Hold 24h | 35 | -12% | -21% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 35 | -14% | -12% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 35 | -12% | -19% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 35 | -14% | -10% | -52% |
| Other candidates (not alerted) | Hold 24h | 104 | -12% | -12% | -100% |
| Other candidates (not alerted) | Stop at -30% | 104 | -16% | -7% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 104 | -10% | -7% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 104 | -14% | -5% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 147 | 58 | 124 | -9% | -8% | 42% |
| GeckoTerminal trending only | 87 | 32 | 58 | -16% | -21% | 22% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 103 high-scoring tokens checked: 90 passed, 5 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
