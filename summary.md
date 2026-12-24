# Screener results
_Updated 2026-12-24 21:10 UTC. 322 candidates logged, 124 alerted (65 distinct coins, 59 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 102 | 31 | 30% | -$73.97 | -$0.73 | +$15.00 | -$5.16 | 17 |
| Alerted, first alert per coin only | 54 | 14 | 26% | -$55.03 | -$1.02 | +$15.00 | -$5.16 | 6 |
| Other candidates (not alerted) | 161 | 48 | 30% | -$71.17 | -$0.44 | +$15.00 | -$10.00 | 29 |

Check against the old sell point (+$10): on the 263 trades that are closed under both rules, the current rule made -$145.14 and the old one -$117.75.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-24 21:08 | DOUGH | not alerted | target | 3.4h | +$15.00 |
| 2026-12-24 20:30 | ZEC | failed safety | time | 24.0h | +$0.24 |
| 2026-12-24 20:30 | Pepemas | not alerted | stop | 12.5h | -$3.09 |
| 2026-12-24 19:15 | TART | repeat alert | time | 24.0h | -$0.21 |
| 2026-12-24 18:45 | GUAC | alerted | time | 24.0h | -$0.75 |
| 2026-12-24 18:45 | QSOLC | not alerted | stop | 2.5h | -$3.79 |
| 2026-12-24 18:35 | wojak | repeat alert | stop | 22.1h | -$3.01 |
| 2026-12-24 18:30 | REPPO | alerted | time | 24.0h | -$1.63 |
| 2026-12-24 18:00 | SOLC | repeat alert | stop | 10.0h | -$3.14 |
| 2026-12-24 17:40 | CLANKER | repeat alert | stop | 3.9h | -$3.18 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 124 | -0% (122) | -3% (120) | -9% (103) | 35% | 7 |
| Alerted, first alert per coin only | 65 | -0% (63) | -4% (64) | -14% (58) | 31% | 7 |
| Failed safety (not alerted) | 9 | +2% (9) | +6% (7) | -80% (7) | 43% | 3 |
| Other candidates (not alerted) | 189 | -0% (183) | -4% (180) | -13% (153) | 35% | 21 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 79 | +0% (78) | -7% (78) | -20% (64) | 27% | 13 |
| Score 40-60 | 101 | -0% (97) | -0% (93) | -7% (81) | 41% | 8 |
| Score 60+ | 142 | -0% (139) | -3% (136) | -10% (118) | 36% | 10 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 98 | +15% | -19% | 14% | 4% | 33% | 12% |
| Alerted, first alert per coin only | 53 | +17% | -25% | 23% | 6% | 47% | 23% |
| Other candidates (not alerted) | 145 | +22% | -26% | 27% | 13% | 43% | 28% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 98 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 98 | -11% | -6% | -52% |
| Alerted (passed safety) | Take profit at +100% | 98 | -9% | -9% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 98 | -10% | -4% | -52% |
| Alerted, first alert per coin only | Hold 24h | 53 | -14% | -18% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 53 | -16% | -10% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 53 | -14% | -15% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 53 | -16% | -6% | -52% |
| Other candidates (not alerted) | Hold 24h | 145 | -14% | -13% | -100% |
| Other candidates (not alerted) | Stop at -30% | 145 | -18% | -8% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 145 | -11% | -6% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 145 | -16% | -5% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 176 | 67 | 155 | -10% | -12% | 39% |
| GeckoTerminal trending only | 146 | 57 | 108 | -13% | -15% | 29% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 142 high-scoring tokens checked: 125 passed, 9 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
