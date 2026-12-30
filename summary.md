# Screener results
_Updated 2026-12-30 14:55 UTC. 585 candidates logged, 237 alerted (117 distinct coins, 120 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 219 | 68 | 31% | -$127.95 | -$0.58 | +$15.00 | -$9.82 | 13 |
| Alerted, first alert per coin only | 110 | 30 | 27% | -$56.16 | -$0.51 | +$15.00 | -$9.82 | 2 |
| Other candidates (not alerted) | 321 | 98 | 31% | -$243.63 | -$0.76 | +$15.00 | -$10.00 | 19 |

Check against the old sell point (+$10): on the 540 trades that are closed under both rules, the current rule made -$371.59 and the old one -$254.85.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-30 14:50 | MEME2027 | not alerted | stop | 6.6h | -$9.83 |
| 2026-12-30 14:50 | MEME2027 | alerted | stop | 1.3h | -$9.82 |
| 2026-12-30 14:35 | ZOGE | repeat alert | time | 24.0h | -$0.22 |
| 2026-12-30 14:30 | mihao | not alerted | stop | 6.3h | -$3.03 |
| 2026-12-30 14:30 | mihao | alerted | stop | 6.2h | -$3.01 |
| 2026-12-30 14:15 | ZOGE | not alerted | time | 24.0h | -$0.14 |
| 2026-12-30 14:00 | 2027 | not alerted | stop | 6.7h | -$3.17 |
| 2026-12-30 12:50 | Claudinator | not alerted | stop | 1.2h | -$3.11 |
| 2026-12-30 12:45 | VOLTA | not alerted | time | 24.0h | -$0.43 |
| 2026-12-30 12:00 | FIDEL | not alerted | stop | 3.0h | -$3.03 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 356 | -$0.64 | - | - | - |
| Skip coins under 2 days old | 256 | -$0.41 | 100 | -$1.25 | 4% |
| Skip coins already up 100%+ the day before | 250 | -$0.46 | 106 | -$1.09 | 10% |
| Skip both kinds | 231 | -$0.41 | 125 | -$1.08 | 7% |

Trades counted so far: 356. Newer ones still in their first day, not counted yet: 46. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 237 | -1% (234) | -3% (232) | -9% (220) | 33% | 25 |
| Alerted, first alert per coin only | 117 | -0% (115) | -4% (115) | -14% (111) | 30% | 23 |
| Failed safety (not alerted) | 16 | +2% (16) | +7% (16) | -4% (16) | 50% | 5 |
| Other candidates (not alerted) | 332 | -1% (325) | -5% (326) | -11% (303) | 34% | 37 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 152 | -1% (150) | -7% (148) | -18% (136) | 32% | 22 |
| Score 40-60 | 167 | -1% (163) | -2% (165) | -7% (155) | 35% | 14 |
| Score 60+ | 266 | -1% (262) | -3% (261) | -9% (248) | 34% | 31 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 215 | +12% | -18% | 17% | 7% | 38% | 16% |
| Alerted, first alert per coin only | 106 | +18% | -29% | 28% | 13% | 50% | 27% |
| Other candidates (not alerted) | 295 | +18% | -25% | 22% | 10% | 42% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 215 | -9% | -14% | -100% |
| Alerted (passed safety) | Stop at -30% | 215 | -10% | -8% | -97% |
| Alerted (passed safety) | Take profit at +100% | 215 | -7% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 215 | -9% | -3% | -97% |
| Alerted, first alert per coin only | Hold 24h | 106 | -13% | -21% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 106 | -25% | -10% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 106 | -11% | -8% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 106 | -13% | +0% | -97% |
| Other candidates (not alerted) | Hold 24h | 295 | -11% | -11% | -100% |
| Other candidates (not alerted) | Stop at -30% | 295 | -15% | -4% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 295 | -10% | -10% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 295 | -14% | -5% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 253 | 98 | 235 | -6% | -10% | 41% |
| GeckoTerminal trending only | 327 | 137 | 300 | -12% | -15% | 29% |
| Found by both | 5 | 2 | 4 | -27% | -32% | 25% |

## Safety check coverage
Of 266 high-scoring tokens checked: 239 passed, 16 failed, 11 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
