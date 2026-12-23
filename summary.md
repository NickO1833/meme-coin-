# Screener results
_Updated 2026-12-23 09:20 UTC. 243 candidates logged, 94 alerted (52 distinct coins, 42 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 68 | 23 | 34% | -$50.79 | -$0.75 | +$15.00 | -$5.16 | 21 |
| Alerted, first alert per coin only | 38 | 9 | 24% | -$50.29 | -$1.32 | +$15.00 | -$5.16 | 9 |
| Other candidates (not alerted) | 119 | 30 | 25% | -$121.56 | -$1.02 | +$15.00 | -$10.00 | 22 |

Check against the old sell point (+$10): on the 187 trades that are closed under both rules, the current rule made -$172.35 and the old one -$145.16.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-23 09:20 | TOGO | failed safety | stop | 9.6h | -$10.00 |
| 2026-12-23 09:00 | TWO | repeat alert | time | 24.0h | +$1.83 |
| 2026-12-23 07:55 | BIBI | not alerted | stop | 1.7h | -$3.05 |
| 2026-12-23 06:35 | ETHC | not alerted | stop | 5.1h | -$3.61 |
| 2026-12-23 06:16 | ETHC | alerted | stop | 3.3h | -$3.23 |
| 2026-12-23 05:15 | RATTLE | not alerted | stop | 9.0h | -$3.04 |
| 2026-12-23 03:45 | AgenC | not alerted | time | 24.0h | -$1.55 |
| 2026-12-23 03:30 | noice | alerted | time | 24.0h | +$0.53 |
| 2026-12-23 03:10 | GOAT | not alerted | stop | 17.0h | -$3.13 |
| 2026-12-23 03:00 | PEPEMAS | failed safety | stop | 16.5h | -$3.04 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 94 | -0% (91) | -2% (88) | -9% (69) | 39% | 5 |
| Alerted, first alert per coin only | 52 | +0% (50) | -3% (48) | -13% (40) | 30% | 5 |
| Failed safety (not alerted) | 5 | +6% (5) | +6% (5) | -40% (2) | 50% | 1 |
| Other candidates (not alerted) | 144 | -1% (136) | -6% (137) | -11% (112) | 34% | 15 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 58 | -1% (56) | -11% (55) | -18% (48) | 25% | 9 |
| Score 40-60 | 78 | -0% (73) | +0% (74) | -4% (57) | 42% | 6 |
| Score 60+ | 107 | -0% (103) | -3% (101) | -10% (78) | 38% | 6 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 64 | +16% | -21% | 12% | 5% | 31% | 11% |
| Alerted, first alert per coin only | 35 | +17% | -25% | 17% | 6% | 46% | 20% |
| Other candidates (not alerted) | 104 | +21% | -25% | 26% | 12% | 38% | 25% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 64 | -8% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 64 | -11% | -6% | -52% |
| Alerted (passed safety) | Take profit at +100% | 64 | -8% | -9% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 64 | -11% | -5% | -52% |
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
| DexScreener lists | 151 | 59 | 124 | -9% | -8% | 42% |
| GeckoTerminal trending only | 92 | 35 | 59 | -15% | -20% | 24% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 107 high-scoring tokens checked: 94 passed, 5 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
