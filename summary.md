# Screener results
_Updated 2026-12-27 20:00 UTC. 454 candidates logged, 183 alerted (93 distinct coins, 90 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 161 | 52 | 32% | -$75.58 | -$0.47 | +$15.00 | -$9.72 | 17 |
| Alerted, first alert per coin only | 83 | 22 | 27% | -$41.08 | -$0.49 | +$15.00 | -$9.72 | 5 |
| Other candidates (not alerted) | 241 | 81 | 34% | -$125.69 | -$0.52 | +$15.00 | -$10.00 | 22 |

Check against the old sell point (+$10): on the 402 trades that are closed under both rules, the current rule made -$201.27 and the old one -$121.87.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-27 19:21 | $1 | not alerted | stop | 13.9h | -$3.12 |
| 2026-12-27 19:15 | noice | not alerted | time | 24.0h | -$0.99 |
| 2026-12-27 18:35 | LITT | alerted | time | 24.0h | +$5.86 |
| 2026-12-27 18:10 | PQA | not alerted | time | 24.0h | +$1.73 |
| 2026-12-27 18:00 | Imagine | not alerted | time | 24.0h | +$0.10 |
| 2026-12-27 16:45 | 486 | alerted | stop | 11.5h | -$3.02 |
| 2026-12-27 16:40 | Pyon | alerted | stop | 0.6h | -$3.69 |
| 2026-12-27 16:00 | Pyon | not alerted | stop | 1.4h | -$3.13 |
| 2026-12-27 16:00 | 领头羊 | alerted | time | 24.0h | -$1.22 |
| 2026-12-27 15:45 | AT | alerted | time | 24.0h | -$0.04 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 223 | -$0.31 | - | - | - |
| Skip coins under 2 days old | 151 | +$0.04 | 72 | -$1.04 | 5% |
| Skip coins already up 100%+ the day before | 150 | -$0.07 | 73 | -$0.80 | 15% |
| Skip both kinds | 135 | -$0.04 | 88 | -$0.73 | 15% |

Trades counted so far: 223. Newer ones still in their first day, not counted yet: 48. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 183 | -0% (181) | -2% (175) | -9% (163) | 35% | 18 |
| Alerted, first alert per coin only | 93 | -0% (91) | -3% (89) | -13% (86) | 30% | 16 |
| Failed safety (not alerted) | 11 | +2% (11) | +3% (10) | -39% (10) | 50% | 4 |
| Other candidates (not alerted) | 260 | -1% (254) | -4% (246) | -10% (233) | 38% | 31 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 115 | -1% (113) | -7% (111) | -15% (105) | 36% | 18 |
| Score 40-60 | 134 | -0% (131) | -1% (125) | -7% (118) | 39% | 12 |
| Score 60+ | 205 | -0% (202) | -2% (195) | -9% (183) | 36% | 23 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 158 | +15% | -19% | 18% | 7% | 36% | 15% |
| Alerted, first alert per coin only | 81 | +19% | -26% | 28% | 12% | 49% | 27% |
| Other candidates (not alerted) | 225 | +21% | -24% | 26% | 13% | 41% | 28% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 158 | -9% | -12% | -100% |
| Alerted (passed safety) | Stop at -30% | 158 | -11% | -6% | -97% |
| Alerted (passed safety) | Take profit at +100% | 158 | -7% | -7% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 158 | -9% | -2% | -97% |
| Alerted, first alert per coin only | Hold 24h | 81 | -13% | -19% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 81 | -18% | -8% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 81 | -11% | -9% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 81 | -14% | -0% | -97% |
| Other candidates (not alerted) | Hold 24h | 225 | -11% | -11% | -100% |
| Other candidates (not alerted) | Stop at -30% | 225 | -14% | -5% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 225 | -7% | -6% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 225 | -12% | -2% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 210 | 81 | 197 | -7% | -9% | 45% |
| GeckoTerminal trending only | 241 | 100 | 206 | -11% | -15% | 30% |
| Found by both | 3 | 2 | 3 | -39% | -37% | 33% |

## Safety check coverage
Of 205 high-scoring tokens checked: 185 passed, 11 failed, 9 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
