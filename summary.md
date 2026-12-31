# Screener results
_Updated 2026-12-31 12:50 UTC. 616 candidates logged, 253 alerted (121 distinct coins, 132 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 231 | 74 | 32% | -$131.94 | -$0.57 | +$15.00 | -$9.82 | 17 |
| Alerted, first alert per coin only | 112 | 30 | 27% | -$61.87 | -$0.55 | +$15.00 | -$9.82 | 4 |
| Other candidates (not alerted) | 339 | 105 | 31% | -$246.95 | -$0.73 | +$15.00 | -$10.00 | 16 |

Check against the old sell point (+$10): on the 570 trades that are closed under both rules, the current rule made -$378.89 and the old one -$262.15.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-31 09:15 | $1 | not alerted | time | 24.0h | +$5.16 |
| 2026-12-31 09:00 | SKYAI | repeat alert | time | 24.0h | -$1.31 |
| 2026-12-31 05:45 | AgenC | repeat alert | time | 24.0h | +$5.65 |
| 2026-12-31 05:30 | Imagine | not alerted | time | 24.0h | +$5.13 |
| 2026-12-31 05:15 | TROLL | repeat alert | time | 24.0h | +$0.30 |
| 2026-12-31 05:15 | CLAUDIA | repeat alert | time | 24.0h | +$0.08 |
| 2026-12-31 04:45 | CLAUDIA | not alerted | time | 24.0h | -$0.03 |
| 2026-12-31 03:15 | SOLC | not alerted | time | 24.0h | +$2.36 |
| 2026-12-31 03:15 | LOOKSMAX | not alerted | time | 24.0h | -$0.63 |
| 2026-12-31 03:00 | PEPAD | repeat alert | time | 24.0h | -$0.36 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 397 | -$0.66 | - | - | - |
| Skip coins under 2 days old | 285 | -$0.39 | 112 | -$1.34 | 2% |
| Skip coins already up 100%+ the day before | 282 | -$0.45 | 115 | -$1.16 | 5% |
| Skip both kinds | 259 | -$0.38 | 138 | -$1.18 | 3% |

Trades counted so far: 397. Newer ones still in their first day, not counted yet: 36. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 253 | -1% (251) | -3% (251) | -9% (234) | 34% | 25 |
| Alerted, first alert per coin only | 121 | -0% (119) | -4% (120) | -15% (116) | 29% | 23 |
| Failed safety (not alerted) | 17 | +2% (17) | +7% (17) | -4% (16) | 50% | 5 |
| Other candidates (not alerted) | 346 | -1% (341) | -4% (345) | -11% (330) | 34% | 42 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 157 | -1% (156) | -7% (157) | -17% (151) | 32% | 26 |
| Score 40-60 | 176 | -1% (173) | -2% (175) | -8% (166) | 35% | 15 |
| Score 60+ | 283 | -1% (280) | -3% (281) | -9% (263) | 35% | 31 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 229 | +12% | -18% | 17% | 7% | 37% | 16% |
| Alerted, first alert per coin only | 111 | +17% | -31% | 28% | 14% | 50% | 28% |
| Other candidates (not alerted) | 322 | +18% | -26% | 22% | 9% | 43% | 30% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 229 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 229 | -10% | -5% | -97% |
| Alerted (passed safety) | Take profit at +100% | 229 | -7% | -7% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 229 | -8% | -3% | -97% |
| Alerted, first alert per coin only | Hold 24h | 111 | -15% | -15% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 111 | -30% | -4% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 111 | -12% | -9% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 111 | -15% | +0% | -97% |
| Other candidates (not alerted) | Hold 24h | 322 | -11% | -12% | -100% |
| Other candidates (not alerted) | Stop at -30% | 322 | -16% | -5% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 322 | -10% | -11% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 322 | -14% | -6% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 263 | 104 | 252 | -7% | -12% | 40% |
| GeckoTerminal trending only | 347 | 147 | 323 | -11% | -12% | 30% |
| Found by both | 6 | 2 | 5 | -39% | -36% | 20% |

## Safety check coverage
Of 283 high-scoring tokens checked: 255 passed, 17 failed, 11 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
