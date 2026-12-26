# Screener results
_Updated 2026-12-26 03:28 UTC. 376 candidates logged, 152 alerted (80 distinct coins, 72 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 134 | 43 | 32% | -$77.41 | -$0.58 | +$15.00 | -$9.72 | 13 |
| Alerted, first alert per coin only | 72 | 19 | 26% | -$55.89 | -$0.78 | +$15.00 | -$9.72 | 3 |
| Other candidates (not alerted) | 208 | 73 | 35% | -$71.31 | -$0.34 | +$15.00 | -$10.00 | 8 |

Check against the old sell point (+$10): on the 342 trades that are closed under both rules, the current rule made -$148.73 and the old one -$106.79.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-26 03:10 | Jesus | not alerted | stop | 8.0h | -$3.03 |
| 2026-12-26 01:55 | FLOKIMAS | alerted | stop | 11.2h | -$3.63 |
| 2026-12-26 00:34 | AgenC | not alerted | time | 24.0h | +$0.09 |
| 2026-12-26 00:20 | KM | alerted | stop | 22.6h | -$3.20 |
| 2026-12-26 00:20 | JOB | not alerted | stop | 5.8h | -$3.01 |
| 2026-12-26 00:00 | CLAUDIA | repeat alert | time | 24.0h | +$0.72 |
| 2026-12-25 23:40 | three | repeat alert | time | 24.0h | +$2.44 |
| 2026-12-25 23:00 | three | not alerted | time | 24.0h | +$3.12 |
| 2026-12-25 22:25 | SANT | not alerted | stop | 2.7h | -$4.67 |
| 2026-12-25 22:25 | SANT | alerted | stop | 1.6h | -$3.42 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 153 | -$0.11 | - | - | - |
| Skip coins under 2 days old | 105 | +$0.09 | 48 | -$0.55 | 22% |
| Skip coins already up 100%+ the day before | 102 | -$0.03 | 51 | -$0.27 | 39% |
| Skip both kinds | 91 | -$0.10 | 62 | -$0.13 | 49% |

Trades counted so far: 153. Newer ones still in their first day, not counted yet: 40. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 152 | -1% (150) | -2% (148) | -9% (132) | 35% | 10 |
| Alerted, first alert per coin only | 80 | -0% (78) | -4% (79) | -14% (70) | 30% | 10 |
| Failed safety (not alerted) | 10 | +2% (10) | +3% (10) | +2% (9) | 56% | 3 |
| Other candidates (not alerted) | 214 | -0% (209) | -5% (212) | -9% (195) | 40% | 24 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 94 | -0% (93) | -7% (93) | -14% (84) | 39% | 14 |
| Score 40-60 | 111 | -0% (108) | -1% (110) | -7% (102) | 40% | 10 |
| Score 60+ | 171 | -1% (168) | -2% (167) | -9% (150) | 37% | 13 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 127 | +13% | -19% | 14% | 5% | 35% | 13% |
| Alerted, first alert per coin only | 65 | +17% | -26% | 23% | 8% | 49% | 25% |
| Other candidates (not alerted) | 187 | +22% | -24% | 28% | 14% | 40% | 25% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 127 | -9% | -11% | -100% |
| Alerted (passed safety) | Stop at -30% | 127 | -11% | -7% | -52% |
| Alerted (passed safety) | Take profit at +100% | 127 | -9% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 127 | -10% | -4% | -52% |
| Alerted, first alert per coin only | Hold 24h | 65 | -14% | -20% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 65 | -18% | -10% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 65 | -13% | -14% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 65 | -16% | -5% | -52% |
| Other candidates (not alerted) | Hold 24h | 187 | -10% | -8% | -100% |
| Other candidates (not alerted) | Stop at -30% | 187 | -14% | -3% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 187 | -6% | -3% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 187 | -12% | -0% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 187 | 72 | 178 | -7% | -7% | 44% |
| GeckoTerminal trending only | 187 | 78 | 158 | -12% | -13% | 32% |
| Found by both | 2 | 2 | 0 | - | - | - |

## Safety check coverage
Of 171 high-scoring tokens checked: 153 passed, 10 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
