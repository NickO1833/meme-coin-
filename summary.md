# Screener results
_Updated 2026-12-30 20:00 UTC. 592 candidates logged, 240 alerted (118 distinct coins, 122 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 222 | 69 | 31% | -$132.60 | -$0.60 | +$15.00 | -$9.82 | 13 |
| Alerted, first alert per coin only | 111 | 30 | 27% | -$59.25 | -$0.53 | +$15.00 | -$9.82 | 2 |
| Other candidates (not alerted) | 327 | 100 | 31% | -$252.37 | -$0.77 | +$15.00 | -$10.00 | 17 |

Check against the old sell point (+$10): on the 549 trades that are closed under both rules, the current rule made -$384.96 and the old one -$268.22.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-30 19:45 | QUINNIE | not alerted | stop | 7.2h | -$3.34 |
| 2026-12-30 17:30 | baton | repeat alert | time | 24.0h | -$1.82 |
| 2026-12-30 17:30 | TWO | not alerted | time | 24.0h | +$0.27 |
| 2026-12-30 17:00 | baton | not alerted | time | 24.0h | -$1.85 |
| 2026-12-30 16:25 | BABYZOGE | repeat alert | time | 24.0h | +$0.27 |
| 2026-12-30 16:15 | Punch | not alerted | time | 24.0h | +$0.83 |
| 2026-12-30 15:35 | KINK | not alerted | time | 24.0h | -$1.59 |
| 2026-12-30 15:35 | FIDEL | alerted | stop | 5.7h | -$3.09 |
| 2026-12-30 15:06 | WOFL | not alerted | stop | 11.7h | -$3.06 |
| 2026-12-30 14:50 | MEME2027 | not alerted | stop | 6.6h | -$9.83 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 365 | -$0.62 | - | - | - |
| Skip coins under 2 days old | 261 | -$0.41 | 104 | -$1.14 | 6% |
| Skip coins already up 100%+ the day before | 256 | -$0.46 | 109 | -$0.98 | 14% |
| Skip both kinds | 236 | -$0.41 | 129 | -$0.99 | 10% |

Trades counted so far: 365. Newer ones still in their first day, not counted yet: 44. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 240 | -1% (238) | -3% (236) | -9% (223) | 34% | 25 |
| Alerted, first alert per coin only | 118 | -0% (116) | -4% (117) | -13% (112) | 30% | 23 |
| Failed safety (not alerted) | 16 | +2% (16) | +7% (16) | -4% (16) | 50% | 5 |
| Other candidates (not alerted) | 336 | -1% (329) | -5% (330) | -11% (309) | 34% | 38 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 154 | -1% (152) | -8% (151) | -17% (139) | 33% | 23 |
| Score 40-60 | 169 | -1% (165) | -2% (166) | -7% (157) | 36% | 14 |
| Score 60+ | 269 | -1% (266) | -3% (265) | -9% (252) | 35% | 31 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 218 | +12% | -18% | 17% | 7% | 37% | 16% |
| Alerted, first alert per coin only | 107 | +18% | -26% | 29% | 14% | 50% | 27% |
| Other candidates (not alerted) | 301 | +18% | -25% | 22% | 10% | 42% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 218 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 218 | -10% | -5% | -97% |
| Alerted (passed safety) | Take profit at +100% | 218 | -7% | -7% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 218 | -8% | -3% | -97% |
| Alerted, first alert per coin only | Hold 24h | 107 | -13% | -14% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 107 | -20% | -3% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 107 | -11% | -7% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 107 | -12% | +1% | -97% |
| Other candidates (not alerted) | Hold 24h | 301 | -11% | -11% | -100% |
| Other candidates (not alerted) | Stop at -30% | 301 | -15% | -5% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 301 | -10% | -10% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 301 | -14% | -6% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 257 | 100 | 238 | -6% | -10% | 41% |
| GeckoTerminal trending only | 330 | 138 | 306 | -12% | -12% | 29% |
| Found by both | 5 | 2 | 4 | -27% | -32% | 25% |

## Safety check coverage
Of 269 high-scoring tokens checked: 242 passed, 16 failed, 11 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
