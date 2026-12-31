# Screener results
_Updated 2026-12-31 17:00 UTC. 625 candidates logged, 257 alerted (122 distinct coins, 135 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 235 | 77 | 33% | -$123.86 | -$0.53 | +$15.00 | -$9.82 | 17 |
| Alerted, first alert per coin only | 113 | 31 | 27% | -$60.84 | -$0.54 | +$15.00 | -$9.82 | 4 |
| Other candidates (not alerted) | 343 | 106 | 31% | -$246.58 | -$0.72 | +$15.00 | -$10.00 | 17 |

Check against the old sell point (+$10): on the 578 trades that are closed under both rules, the current rule made -$370.44 and the old one -$253.70.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-31 16:35 | BABYZOGE | repeat alert | time | 24.0h | -$1.20 |
| 2026-12-31 16:25 | BABYZOGE | not alerted | time | 24.0h | -$0.68 |
| 2026-12-31 15:40 | KABUTO | alerted | time | 24.0h | +$1.02 |
| 2026-12-31 15:40 | LWT | not alerted | time | 24.0h | -$0.45 |
| 2026-12-31 14:45 | KABUTO | not alerted | time | 24.0h | +$1.64 |
| 2026-12-31 14:00 | SOLC | repeat alert | time | 24.0h | +$2.17 |
| 2026-12-31 14:00 | STONK | not alerted | time | 24.0h | -$0.13 |
| 2026-12-31 13:15 | $1 | repeat alert | time | 24.0h | +$6.09 |
| 2026-12-31 09:15 | $1 | not alerted | time | 24.0h | +$5.16 |
| 2026-12-31 09:00 | SKYAI | repeat alert | time | 24.0h | -$1.31 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 407 | -$0.65 | - | - | - |
| Skip coins under 2 days old | 293 | -$0.36 | 114 | -$1.41 | 1% |
| Skip coins already up 100%+ the day before | 289 | -$0.41 | 118 | -$1.24 | 3% |
| Skip both kinds | 266 | -$0.33 | 141 | -$1.25 | 2% |

Trades counted so far: 407. Newer ones still in their first day, not counted yet: 35. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 257 | -1% (254) | -3% (253) | -8% (240) | 35% | 26 |
| Alerted, first alert per coin only | 122 | -0% (120) | -4% (121) | -15% (118) | 30% | 24 |
| Failed safety (not alerted) | 17 | +2% (17) | +7% (17) | -4% (16) | 50% | 5 |
| Other candidates (not alerted) | 351 | -1% (345) | -4% (346) | -11% (334) | 34% | 42 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 157 | -1% (156) | -7% (157) | -17% (153) | 32% | 26 |
| Score 40-60 | 181 | -1% (177) | -2% (176) | -7% (168) | 35% | 15 |
| Score 60+ | 287 | -1% (283) | -3% (283) | -9% (269) | 35% | 32 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 235 | +13% | -18% | 17% | 7% | 37% | 16% |
| Alerted, first alert per coin only | 113 | +17% | -31% | 27% | 13% | 50% | 28% |
| Other candidates (not alerted) | 326 | +19% | -25% | 22% | 9% | 42% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 235 | -8% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 235 | -10% | -5% | -98% |
| Alerted (passed safety) | Take profit at +100% | 235 | -7% | -7% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 235 | -8% | -3% | -98% |
| Alerted, first alert per coin only | Hold 24h | 113 | -15% | -15% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 113 | -30% | -5% | -98% |
| Alerted, first alert per coin only | Take profit at +100% | 113 | -12% | -9% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 113 | -15% | -1% | -98% |
| Other candidates (not alerted) | Hold 24h | 326 | -11% | -12% | -100% |
| Other candidates (not alerted) | Stop at -30% | 326 | -15% | -5% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 326 | -9% | -11% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 326 | -14% | -6% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 267 | 106 | 257 | -7% | -12% | 40% |
| GeckoTerminal trending only | 352 | 149 | 328 | -11% | -11% | 30% |
| Found by both | 6 | 2 | 5 | -39% | -36% | 20% |

## Safety check coverage
Of 287 high-scoring tokens checked: 259 passed, 17 failed, 11 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
