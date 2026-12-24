# Screener results
_Updated 2026-12-24 23:30 UTC. 329 candidates logged, 126 alerted (67 distinct coins, 59 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 104 | 32 | 31% | -$71.88 | -$0.69 | +$15.00 | -$5.16 | 17 |
| Alerted, first alert per coin only | 56 | 15 | 27% | -$52.93 | -$0.95 | +$15.00 | -$5.16 | 6 |
| Other candidates (not alerted) | 166 | 51 | 31% | -$64.76 | -$0.39 | +$15.00 | -$10.00 | 29 |

Check against the old sell point (+$10): on the 270 trades that are closed under both rules, the current rule made -$136.63 and the old one -$95.22.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-24 23:20 | Ladder | not alerted | stop | 14.8h | -$4.02 |
| 2026-12-24 23:00 | SKYNET | alerted | time | 24.0h | +$2.62 |
| 2026-12-24 23:00 | doginme | not alerted | time | 24.0h | -$0.11 |
| 2026-12-24 23:00 | Grinch | not alerted | time | 24.0h | +$4.29 |
| 2026-12-24 22:59 | ZOGE | not alerted | time | 24.0h | +$4.83 |
| 2026-12-24 21:30 | O | not alerted | time | 24.0h | +$1.43 |
| 2026-12-24 21:15 | ZCAT | alerted | time | 24.0h | -$0.52 |
| 2026-12-24 21:08 | DOUGH | not alerted | target | 3.4h | +$15.00 |
| 2026-12-24 20:30 | ZEC | failed safety | time | 24.0h | +$0.24 |
| 2026-12-24 20:30 | Pepemas | not alerted | stop | 12.5h | -$3.09 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 126 | -1% (124) | -3% (121) | -9% (106) | 35% | 7 |
| Alerted, first alert per coin only | 67 | -0% (65) | -4% (64) | -13% (60) | 32% | 7 |
| Failed safety (not alerted) | 9 | +2% (9) | +3% (8) | -80% (7) | 43% | 3 |
| Other candidates (not alerted) | 194 | -0% (186) | -4% (182) | -12% (158) | 36% | 21 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 83 | +0% (80) | -7% (78) | -19% (65) | 28% | 13 |
| Score 40-60 | 102 | -0% (98) | -1% (95) | -6% (85) | 42% | 8 |
| Score 60+ | 144 | -0% (141) | -3% (138) | -9% (121) | 36% | 10 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 101 | +14% | -19% | 14% | 4% | 33% | 12% |
| Alerted, first alert per coin only | 55 | +17% | -21% | 22% | 5% | 45% | 22% |
| Other candidates (not alerted) | 150 | +22% | -25% | 27% | 13% | 42% | 27% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 101 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 101 | -10% | -6% | -52% |
| Alerted (passed safety) | Take profit at +100% | 101 | -9% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 101 | -10% | -4% | -52% |
| Alerted, first alert per coin only | Hold 24h | 55 | -12% | -17% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 55 | -16% | -9% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 55 | -12% | -14% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 55 | -15% | -5% | -52% |
| Other candidates (not alerted) | Hold 24h | 150 | -12% | -12% | -100% |
| Other candidates (not alerted) | Stop at -30% | 150 | -17% | -7% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 150 | -10% | -5% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 150 | -15% | -4% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 177 | 67 | 158 | -10% | -12% | 40% |
| GeckoTerminal trending only | 152 | 59 | 113 | -12% | -13% | 30% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 144 high-scoring tokens checked: 127 passed, 9 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
