# Screener results
_Updated 2026-12-27 00:50 UTC. 415 candidates logged, 166 alerted (87 distinct coins, 79 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 150 | 48 | 32% | -$87.19 | -$0.58 | +$15.00 | -$9.72 | 11 |
| Alerted, first alert per coin only | 76 | 20 | 26% | -$53.62 | -$0.71 | +$15.00 | -$9.72 | 6 |
| Other candidates (not alerted) | 222 | 75 | 34% | -$100.03 | -$0.45 | +$15.00 | -$10.00 | 19 |

Check against the old sell point (+$10): on the 372 trades that are closed under both rules, the current rule made -$187.23 and the old one -$111.09.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-27 00:15 | CLAUDIA | repeat alert | time | 24.0h | -$1.14 |
| 2026-12-26 23:45 | USELESS | repeat alert | time | 24.0h | -$0.56 |
| 2026-12-26 23:15 | USELESS | not alerted | time | 24.0h | -$0.39 |
| 2026-12-26 23:15 | Scanny | not alerted | stop | 2.8h | -$3.58 |
| 2026-12-26 21:30 | TAPP | not alerted | stop | 3.8h | -$3.16 |
| 2026-12-26 20:40 | ARRAKEEN | not alerted | stop | 0.7h | -$3.48 |
| 2026-12-26 20:20 | Pyon | not alerted | stop | 5.9h | -$3.14 |
| 2026-12-26 19:25 | PEPIUS | repeat alert | stop | 15.4h | -$4.82 |
| 2026-12-26 19:25 | GRINCHMAS | not alerted | stop | 12.9h | -$9.73 |
| 2026-12-26 19:15 | three | repeat alert | stop | 19.6h | -$3.10 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 192 | -$0.33 | - | - | - |
| Skip coins under 2 days old | 127 | -$0.05 | 65 | -$0.86 | 14% |
| Skip coins already up 100%+ the day before | 124 | -$0.16 | 68 | -$0.63 | 27% |
| Skip both kinds | 112 | -$0.19 | 80 | -$0.51 | 34% |

Trades counted so far: 192. Newer ones still in their first day, not counted yet: 40. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 166 | -0% (162) | -2% (163) | -10% (152) | 34% | 16 |
| Alerted, first alert per coin only | 87 | -0% (84) | -3% (86) | -16% (80) | 29% | 16 |
| Failed safety (not alerted) | 10 | +2% (10) | +3% (10) | -39% (10) | 50% | 4 |
| Other candidates (not alerted) | 239 | -0% (233) | -4% (231) | -11% (213) | 38% | 28 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 107 | -1% (106) | -7% (103) | -16% (93) | 37% | 16 |
| Score 40-60 | 122 | -0% (118) | -1% (118) | -7% (111) | 39% | 12 |
| Score 60+ | 186 | -0% (181) | -2% (183) | -10% (171) | 36% | 20 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 147 | +14% | -20% | 16% | 6% | 37% | 15% |
| Alerted, first alert per coin only | 75 | +18% | -33% | 27% | 11% | 53% | 29% |
| Other candidates (not alerted) | 205 | +22% | -25% | 27% | 13% | 41% | 28% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 147 | -9% | -13% | -100% |
| Alerted (passed safety) | Stop at -30% | 147 | -11% | -8% | -97% |
| Alerted (passed safety) | Take profit at +100% | 147 | -8% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 147 | -10% | -4% | -97% |
| Alerted, first alert per coin only | Hold 24h | 75 | -16% | -23% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 75 | -30% | -12% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 75 | -13% | -13% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 75 | -16% | -3% | -97% |
| Other candidates (not alerted) | Hold 24h | 205 | -11% | -9% | -100% |
| Other candidates (not alerted) | Stop at -30% | 205 | -14% | -3% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 205 | -7% | -6% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 205 | -13% | -2% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 199 | 77 | 187 | -7% | -9% | 43% |
| GeckoTerminal trending only | 213 | 87 | 186 | -12% | -15% | 30% |
| Found by both | 3 | 2 | 2 | -36% | -36% | 50% |

## Safety check coverage
Of 186 high-scoring tokens checked: 168 passed, 10 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
