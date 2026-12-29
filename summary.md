# Screener results
_Updated 2026-12-29 13:45 UTC. 536 candidates logged, 218 alerted (110 distinct coins, 108 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 197 | 60 | 30% | -$127.30 | -$0.65 | +$15.00 | -$9.72 | 16 |
| Alerted, first alert per coin only | 97 | 25 | 26% | -$56.42 | -$0.58 | +$15.00 | -$9.72 | 8 |
| Other candidates (not alerted) | 291 | 90 | 31% | -$197.42 | -$0.68 | +$15.00 | -$10.00 | 19 |

Check against the old sell point (+$10): on the 488 trades that are closed under both rules, the current rule made -$324.72 and the old one -$240.93.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-29 13:45 | Max | not alerted | target | 10.7h | +$15.00 |
| 2026-12-29 12:45 | ELSA | not alerted | time | 24.0h | +$0.41 |
| 2026-12-29 12:30 | ZOGE | repeat alert | time | 24.0h | +$0.29 |
| 2026-12-29 10:25 | ZOGE | not alerted | time | 24.0h | +$0.17 |
| 2026-12-29 09:35 | SQUEEZE | not alerted | stop | 6.2h | -$3.14 |
| 2026-12-29 09:00 | $1 | repeat alert | time | 24.0h | +$0.29 |
| 2026-12-29 08:15 | HUSS | not alerted | time | 24.0h | -$2.62 |
| 2026-12-29 07:55 | SOLC | repeat alert | stop | 4.7h | -$3.03 |
| 2026-12-29 07:05 | MEOWZILLA | not alerted | stop | 11.3h | -$3.72 |
| 2026-12-29 07:05 | MEOWZILLA | alerted | stop | 9.8h | -$3.89 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 305 | -$0.65 | - | - | - |
| Skip coins under 2 days old | 217 | -$0.40 | 88 | -$1.25 | 5% |
| Skip coins already up 100%+ the day before | 212 | -$0.43 | 93 | -$1.14 | 10% |
| Skip both kinds | 194 | -$0.39 | 111 | -$1.10 | 9% |

Trades counted so far: 305. Newer ones still in their first day, not counted yet: 48. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 218 | -1% (216) | -3% (214) | -10% (198) | 32% | 23 |
| Alerted, first alert per coin only | 110 | -0% (108) | -3% (107) | -16% (100) | 28% | 21 |
| Failed safety (not alerted) | 16 | +2% (16) | +6% (15) | -11% (13) | 46% | 4 |
| Other candidates (not alerted) | 302 | -1% (295) | -5% (298) | -11% (277) | 35% | 36 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 136 | -1% (134) | -7% (135) | -18% (126) | 33% | 22 |
| Score 40-60 | 154 | -1% (151) | -1% (152) | -8% (140) | 36% | 13 |
| Score 60+ | 246 | -1% (242) | -2% (240) | -10% (222) | 33% | 28 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 193 | +13% | -19% | 17% | 7% | 39% | 17% |
| Alerted, first alert per coin only | 95 | +18% | -32% | 27% | 13% | 52% | 28% |
| Other candidates (not alerted) | 269 | +19% | -25% | 23% | 11% | 42% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 193 | -10% | -15% | -100% |
| Alerted (passed safety) | Stop at -30% | 193 | -11% | -9% | -97% |
| Alerted (passed safety) | Take profit at +100% | 193 | -9% | -9% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 193 | -10% | -4% | -97% |
| Alerted, first alert per coin only | Hold 24h | 95 | -16% | -22% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 95 | -30% | -11% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 95 | -12% | -10% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 95 | -15% | -1% | -97% |
| Other candidates (not alerted) | Hold 24h | 269 | -11% | -14% | -100% |
| Other candidates (not alerted) | Stop at -30% | 269 | -15% | -7% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 269 | -9% | -10% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 269 | -13% | -5% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 233 | 91 | 223 | -7% | -10% | 42% |
| GeckoTerminal trending only | 299 | 125 | 262 | -13% | -18% | 27% |
| Found by both | 4 | 2 | 3 | -39% | -37% | 33% |

## Safety check coverage
Of 246 high-scoring tokens checked: 220 passed, 16 failed, 10 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
