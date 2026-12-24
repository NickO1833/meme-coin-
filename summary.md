# Screener results
_Updated 2026-12-24 23:00 UTC. 326 candidates logged, 126 alerted (67 distinct coins, 59 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 103 | 31 | 30% | -$74.50 | -$0.72 | +$15.00 | -$5.16 | 18 |
| Alerted, first alert per coin only | 55 | 14 | 25% | -$55.55 | -$1.01 | +$15.00 | -$5.16 | 7 |
| Other candidates (not alerted) | 163 | 50 | 31% | -$64.91 | -$0.40 | +$15.00 | -$10.00 | 29 |

Check against the old sell point (+$10): on the 266 trades that are closed under both rules, the current rule made -$139.41 and the old one -$112.02.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-24 22:59 | ZOGE | not alerted | time | 24.0h | +$4.83 |
| 2026-12-24 21:30 | O | not alerted | time | 24.0h | +$1.43 |
| 2026-12-24 21:15 | ZCAT | alerted | time | 24.0h | -$0.52 |
| 2026-12-24 21:08 | DOUGH | not alerted | target | 3.4h | +$15.00 |
| 2026-12-24 20:30 | ZEC | failed safety | time | 24.0h | +$0.24 |
| 2026-12-24 20:30 | Pepemas | not alerted | stop | 12.5h | -$3.09 |
| 2026-12-24 19:15 | TART | repeat alert | time | 24.0h | -$0.21 |
| 2026-12-24 18:45 | GUAC | alerted | time | 24.0h | -$0.75 |
| 2026-12-24 18:45 | QSOLC | not alerted | stop | 2.5h | -$3.79 |
| 2026-12-24 18:35 | wojak | repeat alert | stop | 22.1h | -$3.01 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 126 | -1% (123) | -3% (121) | -9% (105) | 34% | 7 |
| Alerted, first alert per coin only | 67 | -0% (64) | -4% (64) | -14% (59) | 31% | 7 |
| Failed safety (not alerted) | 9 | +2% (9) | +3% (8) | -80% (7) | 43% | 3 |
| Other candidates (not alerted) | 191 | -0% (185) | -4% (182) | -12% (155) | 35% | 21 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 81 | +0% (79) | -7% (78) | -20% (64) | 27% | 13 |
| Score 40-60 | 101 | -0% (98) | -1% (95) | -6% (83) | 42% | 8 |
| Score 60+ | 144 | -0% (140) | -3% (138) | -10% (120) | 35% | 10 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 100 | +14% | -19% | 14% | 4% | 33% | 12% |
| Alerted, first alert per coin only | 54 | +17% | -23% | 22% | 6% | 46% | 22% |
| Other candidates (not alerted) | 147 | +22% | -25% | 27% | 13% | 42% | 28% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 100 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 100 | -11% | -6% | -52% |
| Alerted (passed safety) | Take profit at +100% | 100 | -9% | -9% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 100 | -10% | -5% | -52% |
| Alerted, first alert per coin only | Hold 24h | 54 | -13% | -18% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 54 | -16% | -10% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 54 | -13% | -15% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 54 | -16% | -6% | -52% |
| Other candidates (not alerted) | Hold 24h | 147 | -13% | -12% | -100% |
| Other candidates (not alerted) | Stop at -30% | 147 | -17% | -7% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 147 | -10% | -6% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 147 | -15% | -4% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 176 | 67 | 157 | -10% | -12% | 39% |
| GeckoTerminal trending only | 150 | 59 | 110 | -12% | -14% | 29% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 144 high-scoring tokens checked: 127 passed, 9 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
