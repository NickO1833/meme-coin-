# Screener results
_Updated 2026-12-28 20:47 UTC. 505 candidates logged, 205 alerted (102 distinct coins, 103 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 187 | 55 | 29% | -$116.64 | -$0.62 | +$15.00 | -$9.72 | 13 |
| Alerted, first alert per coin only | 94 | 24 | 26% | -$50.80 | -$0.54 | +$15.00 | -$9.72 | 3 |
| Other candidates (not alerted) | 273 | 82 | 30% | -$192.08 | -$0.70 | +$15.00 | -$10.00 | 19 |

Check against the old sell point (+$10): on the 460 trades that are closed under both rules, the current rule made -$308.72 and the old one -$219.93.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-28 20:47 | Hedwig | not alerted | stop | 6.0h | -$3.39 |
| 2026-12-28 20:35 | CBUCKS | repeat alert | time | 24.0h | -$0.89 |
| 2026-12-28 20:30 | SKYAI | not alerted | stop | 13.0h | -$3.03 |
| 2026-12-28 20:15 | BNKR | alerted | time | 24.0h | -$0.67 |
| 2026-12-28 20:15 | SKYAI | repeat alert | stop | 7.0h | -$3.01 |
| 2026-12-28 19:45 | BNKR | not alerted | time | 24.0h | -$0.45 |
| 2026-12-28 18:30 | CARDS | failed safety | time | 24.0h | -$1.09 |
| 2026-12-28 18:15 | PERC | not alerted | stop | 1.3h | -$3.19 |
| 2026-12-28 17:10 | BABYZOGE | not alerted | time | 24.0h | -$0.09 |
| 2026-12-28 17:00 | doginme | repeat alert | time | 24.0h | -$0.66 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 276 | -$0.63 | - | - | - |
| Skip coins under 2 days old | 197 | -$0.40 | 79 | -$1.20 | 9% |
| Skip coins already up 100%+ the day before | 192 | -$0.43 | 84 | -$1.08 | 13% |
| Skip both kinds | 174 | -$0.39 | 102 | -$1.05 | 11% |

Trades counted so far: 276. Newer ones still in their first day, not counted yet: 46. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 205 | -1% (202) | -2% (199) | -10% (186) | 32% | 19 |
| Alerted, first alert per coin only | 102 | -0% (100) | -3% (100) | -14% (94) | 29% | 17 |
| Failed safety (not alerted) | 14 | +2% (14) | +6% (13) | -11% (11) | 45% | 4 |
| Other candidates (not alerted) | 286 | -1% (281) | -4% (279) | -11% (262) | 34% | 33 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 130 | -1% (129) | -7% (127) | -17% (117) | 32% | 19 |
| Score 40-60 | 145 | -1% (142) | -1% (141) | -8% (134) | 35% | 13 |
| Score 60+ | 230 | -0% (226) | -2% (223) | -10% (208) | 33% | 24 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 181 | +13% | -19% | 16% | 6% | 38% | 15% |
| Alerted, first alert per coin only | 89 | +17% | -26% | 26% | 11% | 49% | 26% |
| Other candidates (not alerted) | 254 | +20% | -25% | 24% | 11% | 42% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 181 | -10% | -13% | -100% |
| Alerted (passed safety) | Stop at -30% | 181 | -11% | -8% | -97% |
| Alerted (passed safety) | Take profit at +100% | 181 | -9% | -9% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 181 | -10% | -5% | -97% |
| Alerted, first alert per coin only | Hold 24h | 89 | -14% | -19% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 89 | -20% | -10% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 89 | -12% | -11% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 89 | -15% | -2% | -97% |
| Other candidates (not alerted) | Hold 24h | 254 | -11% | -13% | -100% |
| Other candidates (not alerted) | Stop at -30% | 254 | -15% | -6% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 254 | -9% | -9% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 254 | -13% | -4% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 226 | 88 | 213 | -7% | -10% | 42% |
| GeckoTerminal trending only | 276 | 115 | 243 | -13% | -17% | 26% |
| Found by both | 3 | 2 | 3 | -39% | -37% | 33% |

## Safety check coverage
Of 230 high-scoring tokens checked: 207 passed, 14 failed, 9 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
