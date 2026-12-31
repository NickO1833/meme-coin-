# Screener results
_Updated 2026-12-31 20:22 UTC. 631 candidates logged, 259 alerted (123 distinct coins, 136 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 238 | 78 | 33% | -$126.17 | -$0.53 | +$15.00 | -$9.82 | 16 |
| Alerted, first alert per coin only | 114 | 31 | 27% | -$64.63 | -$0.57 | +$15.00 | -$9.82 | 4 |
| Other candidates (not alerted) | 348 | 108 | 31% | -$247.59 | -$0.71 | +$15.00 | -$10.00 | 16 |

Check against the old sell point (+$10): on the 586 trades that are closed under both rules, the current rule made -$373.76 and the old one -$254.18.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-31 20:03 | three | repeat alert | time | 24.0h | +$4.81 |
| 2026-12-31 20:00 | three | not alerted | time | 24.0h | +$7.16 |
| 2026-12-31 19:45 | AGT | not alerted | time | 24.0h | +$1.18 |
| 2026-12-31 19:15 | 2027 | repeat alert | stop | 20.0h | -$3.34 |
| 2026-12-31 19:15 | BABYZOGE | not alerted | stop | 2.0h | -$3.08 |
| 2026-12-31 18:50 | Max | not alerted | stop | 2.6h | -$3.03 |
| 2026-12-31 18:05 | AINN | not alerted | stop | 12.8h | -$3.24 |
| 2026-12-31 17:15 | POPCAT | alerted | stop | 12.5h | -$3.78 |
| 2026-12-31 16:35 | BABYZOGE | repeat alert | time | 24.0h | -$1.20 |
| 2026-12-31 16:25 | BABYZOGE | not alerted | time | 24.0h | -$0.68 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 411 | -$0.62 | - | - | - |
| Skip coins under 2 days old | 296 | -$0.31 | 115 | -$1.42 | 1% |
| Skip coins already up 100%+ the day before | 293 | -$0.37 | 118 | -$1.24 | 2% |
| Skip both kinds | 269 | -$0.28 | 142 | -$1.26 | 1% |

Trades counted so far: 411. Newer ones still in their first day, not counted yet: 37. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 259 | -1% (257) | -3% (254) | -8% (241) | 35% | 26 |
| Alerted, first alert per coin only | 123 | -0% (121) | -4% (121) | -15% (118) | 30% | 24 |
| Failed safety (not alerted) | 17 | +2% (17) | +7% (17) | -4% (16) | 50% | 5 |
| Other candidates (not alerted) | 355 | -1% (349) | -4% (350) | -11% (337) | 34% | 42 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 159 | -1% (158) | -7% (157) | -17% (154) | 32% | 26 |
| Score 40-60 | 183 | -1% (179) | -2% (180) | -7% (170) | 36% | 15 |
| Score 60+ | 289 | -1% (286) | -3% (284) | -8% (270) | 36% | 32 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 236 | +13% | -17% | 17% | 7% | 36% | 16% |
| Alerted, first alert per coin only | 113 | +17% | -31% | 27% | 13% | 50% | 28% |
| Other candidates (not alerted) | 329 | +18% | -25% | 22% | 9% | 42% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 236 | -8% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 236 | -10% | -5% | -98% |
| Alerted (passed safety) | Take profit at +100% | 236 | -7% | -7% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 236 | -8% | -3% | -98% |
| Alerted, first alert per coin only | Hold 24h | 113 | -15% | -15% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 113 | -30% | -5% | -98% |
| Alerted, first alert per coin only | Take profit at +100% | 113 | -12% | -9% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 113 | -15% | -1% | -98% |
| Other candidates (not alerted) | Hold 24h | 329 | -11% | -12% | -100% |
| Other candidates (not alerted) | Stop at -30% | 329 | -15% | -5% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 329 | -9% | -11% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 329 | -14% | -6% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 273 | 108 | 259 | -6% | -11% | 40% |
| GeckoTerminal trending only | 352 | 149 | 330 | -11% | -12% | 31% |
| Found by both | 6 | 2 | 5 | -39% | -36% | 20% |

## Safety check coverage
Of 289 high-scoring tokens checked: 261 passed, 17 failed, 11 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
