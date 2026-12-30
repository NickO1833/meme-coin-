# Screener results
_Updated 2026-12-30 20:15 UTC. 594 candidates logged, 241 alerted (118 distinct coins, 123 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 222 | 69 | 31% | -$132.60 | -$0.60 | +$15.00 | -$9.82 | 14 |
| Alerted, first alert per coin only | 111 | 30 | 27% | -$59.25 | -$0.53 | +$15.00 | -$9.82 | 2 |
| Other candidates (not alerted) | 328 | 100 | 30% | -$254.05 | -$0.77 | +$15.00 | -$10.00 | 17 |

Check against the old sell point (+$10): on the 550 trades that are closed under both rules, the current rule made -$386.65 and the old one -$269.91.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-30 20:00 | CLINK | not alerted | time | 24.0h | -$1.69 |
| 2026-12-30 19:45 | QUINNIE | not alerted | stop | 7.2h | -$3.34 |
| 2026-12-30 17:30 | baton | repeat alert | time | 24.0h | -$1.82 |
| 2026-12-30 17:30 | TWO | not alerted | time | 24.0h | +$0.27 |
| 2026-12-30 17:00 | baton | not alerted | time | 24.0h | -$1.85 |
| 2026-12-30 16:25 | BABYZOGE | repeat alert | time | 24.0h | +$0.27 |
| 2026-12-30 16:15 | Punch | not alerted | time | 24.0h | +$0.83 |
| 2026-12-30 15:35 | KINK | not alerted | time | 24.0h | -$1.59 |
| 2026-12-30 15:35 | FIDEL | alerted | stop | 5.7h | -$3.09 |
| 2026-12-30 15:06 | WOFL | not alerted | stop | 11.7h | -$3.06 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 367 | -$0.63 | - | - | - |
| Skip coins under 2 days old | 263 | -$0.42 | 104 | -$1.14 | 8% |
| Skip coins already up 100%+ the day before | 258 | -$0.48 | 109 | -$0.98 | 15% |
| Skip both kinds | 238 | -$0.43 | 129 | -$0.99 | 10% |

Trades counted so far: 367. Newer ones still in their first day, not counted yet: 44. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 241 | -1% (238) | -3% (237) | -9% (224) | 33% | 25 |
| Alerted, first alert per coin only | 118 | -0% (116) | -4% (117) | -14% (113) | 30% | 23 |
| Failed safety (not alerted) | 16 | +2% (16) | +7% (16) | -4% (16) | 50% | 5 |
| Other candidates (not alerted) | 337 | -1% (329) | -5% (331) | -11% (310) | 34% | 38 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 154 | -1% (152) | -7% (152) | -17% (139) | 33% | 23 |
| Score 40-60 | 170 | -1% (165) | -2% (166) | -8% (158) | 35% | 14 |
| Score 60+ | 270 | -1% (266) | -3% (266) | -9% (253) | 34% | 31 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 219 | +12% | -18% | 17% | 7% | 37% | 16% |
| Alerted, first alert per coin only | 108 | +18% | -29% | 29% | 14% | 50% | 27% |
| Other candidates (not alerted) | 302 | +18% | -25% | 22% | 10% | 42% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 219 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 219 | -10% | -5% | -97% |
| Alerted (passed safety) | Take profit at +100% | 219 | -7% | -7% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 219 | -9% | -3% | -97% |
| Alerted, first alert per coin only | Hold 24h | 108 | -13% | -14% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 108 | -25% | -3% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 108 | -11% | -8% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 108 | -13% | +1% | -97% |
| Other candidates (not alerted) | Hold 24h | 302 | -11% | -11% | -100% |
| Other candidates (not alerted) | Stop at -30% | 302 | -16% | -5% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 302 | -10% | -10% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 302 | -14% | -6% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 259 | 101 | 240 | -7% | -10% | 41% |
| GeckoTerminal trending only | 330 | 138 | 306 | -12% | -12% | 29% |
| Found by both | 5 | 2 | 4 | -27% | -32% | 25% |

## Safety check coverage
Of 270 high-scoring tokens checked: 243 passed, 16 failed, 11 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
