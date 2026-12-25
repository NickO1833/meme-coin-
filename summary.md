# Screener results
_Updated 2026-12-25 22:20 UTC. 370 candidates logged, 148 alerted (79 distinct coins, 69 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 129 | 41 | 32% | -$70.33 | -$0.55 | +$15.00 | -$9.72 | 14 |
| Alerted, first alert per coin only | 69 | 19 | 28% | -$45.64 | -$0.66 | +$15.00 | -$9.72 | 5 |
| Other candidates (not alerted) | 203 | 71 | 35% | -$63.82 | -$0.31 | +$15.00 | -$10.00 | 11 |

Check against the old sell point (+$10): on the 332 trades that are closed under both rules, the current rule made -$134.15 and the old one -$92.21.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-25 21:30 | O | not alerted | time | 24.0h | -$0.67 |
| 2026-12-25 19:15 | REPPO | repeat alert | time | 24.0h | +$0.50 |
| 2026-12-25 18:45 | ANTS | failed safety | time | 24.0h | +$0.95 |
| 2026-12-25 18:45 | REPPO | not alerted | time | 24.0h | +$1.14 |
| 2026-12-25 18:30 | PIE | alerted | time | 24.0h | +$8.45 |
| 2026-12-25 18:25 | PIE | not alerted | time | 24.0h | +$8.47 |
| 2026-12-25 18:15 | PEPIUS | alerted | target | 14.5h | +$15.00 |
| 2026-12-25 18:05 | RACCT | not alerted | stop | 1.8h | -$3.18 |
| 2026-12-25 17:55 | JESUS | not alerted | stop | 2.2h | -$3.78 |
| 2026-12-25 17:10 | KEKIUS | not alerted | stop | 1.4h | -$9.72 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 143 | -$0.03 | - | - | - |
| Skip coins under 2 days old | 98 | +$0.12 | 45 | -$0.35 | 29% |
| Skip coins already up 100%+ the day before | 95 | -$0.01 | 48 | -$0.07 | 47% |
| Skip both kinds | 85 | -$0.11 | 58 | +$0.10 | 62% |

Trades counted so far: 143. Newer ones still in their first day, not counted yet: 44. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 148 | -1% (146) | -2% (143) | -9% (126) | 35% | 8 |
| Alerted, first alert per coin only | 79 | -0% (77) | -4% (77) | -13% (67) | 31% | 8 |
| Failed safety (not alerted) | 10 | +2% (10) | +3% (10) | +2% (9) | 56% | 3 |
| Other candidates (not alerted) | 212 | -0% (207) | -4% (208) | -9% (191) | 40% | 23 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 93 | -0% (92) | -7% (89) | -15% (81) | 38% | 13 |
| Score 40-60 | 110 | -0% (107) | -1% (110) | -7% (101) | 41% | 10 |
| Score 60+ | 167 | -0% (164) | -2% (162) | -9% (144) | 37% | 11 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 121 | +13% | -19% | 14% | 4% | 34% | 12% |
| Alerted, first alert per coin only | 62 | +17% | -23% | 23% | 6% | 47% | 23% |
| Other candidates (not alerted) | 183 | +22% | -24% | 29% | 14% | 40% | 25% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 121 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 121 | -10% | -6% | -52% |
| Alerted (passed safety) | Take profit at +100% | 121 | -9% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 121 | -10% | -5% | -52% |
| Alerted, first alert per coin only | Hold 24h | 62 | -12% | -17% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 62 | -16% | -9% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 62 | -12% | -14% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 62 | -16% | -5% | -52% |
| Other candidates (not alerted) | Hold 24h | 183 | -10% | -7% | -100% |
| Other candidates (not alerted) | Stop at -30% | 183 | -14% | -3% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 183 | -6% | -2% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 183 | -12% | -0% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 186 | 71 | 176 | -7% | -8% | 44% |
| GeckoTerminal trending only | 182 | 75 | 150 | -11% | -12% | 32% |
| Found by both | 2 | 2 | 0 | - | - | - |

## Safety check coverage
Of 167 high-scoring tokens checked: 149 passed, 10 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
