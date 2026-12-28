# Screener results
_Updated 2026-12-28 18:00 UTC. 503 candidates logged, 204 alerted (102 distinct coins, 102 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 184 | 55 | 30% | -$112.07 | -$0.61 | +$15.00 | -$9.72 | 15 |
| Alerted, first alert per coin only | 93 | 24 | 26% | -$50.14 | -$0.54 | +$15.00 | -$9.72 | 4 |
| Other candidates (not alerted) | 268 | 82 | 31% | -$180.94 | -$0.68 | +$15.00 | -$10.00 | 23 |

Check against the old sell point (+$10): on the 452 trades that are closed under both rules, the current rule made -$293.01 and the old one -$204.23.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-28 17:10 | BABYZOGE | not alerted | time | 24.0h | -$0.09 |
| 2026-12-28 17:00 | doginme | repeat alert | time | 24.0h | -$0.66 |
| 2026-12-28 17:00 | Pilly | not alerted | time | 24.0h | -$2.65 |
| 2026-12-28 17:00 | 486 | not alerted | stop | 11.8h | -$3.00 |
| 2026-12-28 16:50 | BONNIE | not alerted | stop | 3.8h | -$5.61 |
| 2026-12-28 16:15 | doginme | not alerted | time | 24.0h | -$1.14 |
| 2026-12-28 16:00 | pippin | alerted | time | 24.0h | -$1.96 |
| 2026-12-28 15:45 | pippin | not alerted | time | 24.0h | -$1.58 |
| 2026-12-28 15:30 | 4ZKORE | not alerted | time | 24.0h | -$0.27 |
| 2026-12-28 14:20 | QUOTRON | not alerted | time | 24.0h | -$0.04 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 268 | -$0.59 | - | - | - |
| Skip coins under 2 days old | 191 | -$0.37 | 77 | -$1.16 | 10% |
| Skip coins already up 100%+ the day before | 186 | -$0.40 | 82 | -$1.03 | 14% |
| Skip both kinds | 168 | -$0.35 | 100 | -$1.01 | 12% |

Trades counted so far: 268. Newer ones still in their first day, not counted yet: 52. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 204 | -1% (201) | -2% (196) | -10% (183) | 32% | 19 |
| Alerted, first alert per coin only | 102 | -0% (100) | -3% (100) | -15% (93) | 29% | 17 |
| Failed safety (not alerted) | 14 | +2% (13) | +6% (13) | -39% (10) | 50% | 4 |
| Other candidates (not alerted) | 285 | -1% (278) | -4% (274) | -11% (258) | 34% | 33 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 130 | -1% (128) | -7% (123) | -17% (113) | 34% | 19 |
| Score 40-60 | 144 | -0% (140) | -1% (140) | -8% (134) | 35% | 13 |
| Score 60+ | 229 | -0% (224) | -2% (220) | -10% (204) | 33% | 24 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 178 | +13% | -19% | 16% | 6% | 38% | 15% |
| Alerted, first alert per coin only | 88 | +18% | -29% | 26% | 11% | 50% | 26% |
| Other candidates (not alerted) | 250 | +20% | -25% | 24% | 12% | 41% | 28% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 178 | -10% | -13% | -100% |
| Alerted (passed safety) | Stop at -30% | 178 | -12% | -8% | -97% |
| Alerted (passed safety) | Take profit at +100% | 178 | -9% | -9% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 178 | -11% | -4% | -97% |
| Alerted, first alert per coin only | Hold 24h | 88 | -14% | -19% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 88 | -25% | -10% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 88 | -12% | -11% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 88 | -16% | -2% | -97% |
| Other candidates (not alerted) | Hold 24h | 250 | -11% | -12% | -100% |
| Other candidates (not alerted) | Stop at -30% | 250 | -14% | -6% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 250 | -9% | -8% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 250 | -13% | -4% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 225 | 87 | 210 | -7% | -9% | 42% |
| GeckoTerminal trending only | 275 | 115 | 238 | -13% | -17% | 26% |
| Found by both | 3 | 2 | 3 | -39% | -37% | 33% |

## Safety check coverage
Of 229 high-scoring tokens checked: 206 passed, 14 failed, 9 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
