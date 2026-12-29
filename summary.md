# Screener results
_Updated 2026-12-29 03:40 UTC. 519 candidates logged, 211 alerted (106 distinct coins, 105 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 190 | 57 | 30% | -$118.19 | -$0.62 | +$15.00 | -$9.72 | 16 |
| Alerted, first alert per coin only | 96 | 25 | 26% | -$52.52 | -$0.55 | +$15.00 | -$9.72 | 5 |
| Other candidates (not alerted) | 278 | 84 | 30% | -$192.60 | -$0.69 | +$15.00 | -$10.00 | 22 |

Check against the old sell point (+$10): on the 468 trades that are closed under both rules, the current rule made -$310.79 and the old one -$222.01.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-29 03:30 | CLAUDIA | not alerted | time | 24.0h | +$0.52 |
| 2026-12-29 02:45 | neet | repeat alert | time | 24.0h | +$0.17 |
| 2026-12-29 02:15 | GOLDPHANT | alerted | stop | 10.7h | -$3.31 |
| 2026-12-29 01:30 | PEPEX | failed safety | time | 24.0h | -$1.43 |
| 2026-12-28 23:15 | TWO | not alerted | stop | 15.5h | -$3.09 |
| 2026-12-28 22:15 | TROLL | alerted | time | 24.0h | +$1.59 |
| 2026-12-28 21:15 | RUSH | failed safety | time | 24.0h | +$4.54 |
| 2026-12-28 21:00 | PIE | not alerted | time | 24.0h | -$1.06 |
| 2026-12-28 20:47 | Hedwig | not alerted | stop | 6.0h | -$3.39 |
| 2026-12-28 20:35 | CBUCKS | repeat alert | time | 24.0h | -$0.89 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 287 | -$0.59 | - | - | - |
| Skip coins under 2 days old | 203 | -$0.38 | 84 | -$1.10 | 10% |
| Skip coins already up 100%+ the day before | 198 | -$0.41 | 89 | -$0.99 | 16% |
| Skip both kinds | 180 | -$0.36 | 107 | -$0.97 | 13% |

Trades counted so far: 287. Newer ones still in their first day, not counted yet: 49. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 211 | -1% (208) | -3% (206) | -11% (192) | 32% | 22 |
| Alerted, first alert per coin only | 106 | -0% (104) | -4% (103) | -15% (99) | 28% | 20 |
| Failed safety (not alerted) | 15 | +2% (15) | +4% (14) | -11% (13) | 46% | 4 |
| Other candidates (not alerted) | 293 | -1% (284) | -5% (287) | -11% (265) | 34% | 33 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 134 | -1% (129) | -7% (130) | -17% (117) | 32% | 19 |
| Score 40-60 | 148 | -1% (145) | -1% (146) | -8% (137) | 35% | 13 |
| Score 60+ | 237 | -1% (233) | -2% (231) | -11% (216) | 33% | 27 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 187 | +13% | -20% | 17% | 7% | 39% | 16% |
| Alerted, first alert per coin only | 94 | +19% | -32% | 28% | 13% | 51% | 28% |
| Other candidates (not alerted) | 257 | +19% | -25% | 24% | 11% | 42% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 187 | -10% | -14% | -100% |
| Alerted (passed safety) | Stop at -30% | 187 | -12% | -9% | -97% |
| Alerted (passed safety) | Take profit at +100% | 187 | -9% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 187 | -10% | -4% | -97% |
| Alerted, first alert per coin only | Hold 24h | 94 | -16% | -21% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 94 | -30% | -10% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 94 | -12% | -9% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 94 | -14% | -0% | -97% |
| Other candidates (not alerted) | Hold 24h | 257 | -11% | -13% | -100% |
| Other candidates (not alerted) | Stop at -30% | 257 | -14% | -6% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 257 | -9% | -9% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 257 | -13% | -4% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 229 | 89 | 215 | -7% | -10% | 41% |
| GeckoTerminal trending only | 287 | 120 | 252 | -13% | -17% | 27% |
| Found by both | 3 | 2 | 3 | -39% | -37% | 33% |

## Safety check coverage
Of 237 high-scoring tokens checked: 213 passed, 15 failed, 9 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
