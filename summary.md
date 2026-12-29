# Screener results
_Updated 2026-12-29 06:30 UTC. 524 candidates logged, 212 alerted (106 distinct coins, 106 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 192 | 58 | 30% | -$120.87 | -$0.63 | +$15.00 | -$9.72 | 15 |
| Alerted, first alert per coin only | 96 | 25 | 26% | -$52.52 | -$0.55 | +$15.00 | -$9.72 | 5 |
| Other candidates (not alerted) | 283 | 85 | 30% | -$204.33 | -$0.72 | +$15.00 | -$10.00 | 21 |

Check against the old sell point (+$10): on the 475 trades that are closed under both rules, the current rule made -$325.20 and the old one -$236.41.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-29 06:30 | OpiumBird | not alerted | stop | 14.7h | -$3.54 |
| 2026-12-29 06:00 | $1 | not alerted | time | 24.0h | +$1.46 |
| 2026-12-29 05:50 | 2027 | not alerted | stop | 1.1h | -$3.09 |
| 2026-12-29 05:35 | reCash | not alerted | stop | 12.3h | -$3.19 |
| 2026-12-29 04:20 | TWO | repeat alert | stop | 11.3h | -$3.10 |
| 2026-12-29 03:45 | CLAUDIA | repeat alert | time | 24.0h | +$0.42 |
| 2026-12-29 03:45 | PCT | not alerted | stop | 2.4h | -$3.36 |
| 2026-12-29 03:30 | CLAUDIA | not alerted | time | 24.0h | +$0.52 |
| 2026-12-29 02:45 | neet | repeat alert | time | 24.0h | +$0.17 |
| 2026-12-29 02:15 | GOLDPHANT | alerted | stop | 10.7h | -$3.31 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 292 | -$0.61 | - | - | - |
| Skip coins under 2 days old | 206 | -$0.38 | 86 | -$1.16 | 8% |
| Skip coins already up 100%+ the day before | 201 | -$0.41 | 91 | -$1.05 | 13% |
| Skip both kinds | 183 | -$0.36 | 109 | -$1.02 | 11% |

Trades counted so far: 292. Newer ones still in their first day, not counted yet: 49. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 212 | -1% (210) | -3% (208) | -11% (194) | 32% | 23 |
| Alerted, first alert per coin only | 106 | -0% (104) | -3% (104) | -16% (100) | 28% | 21 |
| Failed safety (not alerted) | 15 | +2% (15) | +4% (14) | -11% (13) | 46% | 4 |
| Other candidates (not alerted) | 297 | -1% (291) | -5% (287) | -11% (268) | 34% | 34 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 135 | -1% (134) | -7% (130) | -17% (119) | 33% | 20 |
| Score 40-60 | 151 | -1% (147) | -1% (146) | -8% (138) | 36% | 13 |
| Score 60+ | 238 | -1% (235) | -2% (233) | -11% (218) | 33% | 28 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 189 | +13% | -20% | 17% | 7% | 39% | 16% |
| Alerted, first alert per coin only | 95 | +18% | -32% | 27% | 13% | 52% | 28% |
| Other candidates (not alerted) | 260 | +19% | -25% | 23% | 11% | 42% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 189 | -10% | -15% | -100% |
| Alerted (passed safety) | Stop at -30% | 189 | -12% | -9% | -97% |
| Alerted (passed safety) | Take profit at +100% | 189 | -9% | -9% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 189 | -10% | -4% | -97% |
| Alerted, first alert per coin only | Hold 24h | 95 | -16% | -22% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 95 | -30% | -11% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 95 | -12% | -10% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 95 | -15% | -1% | -97% |
| Other candidates (not alerted) | Hold 24h | 260 | -11% | -13% | -100% |
| Other candidates (not alerted) | Stop at -30% | 260 | -15% | -7% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 260 | -9% | -9% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 260 | -13% | -4% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 229 | 89 | 216 | -7% | -10% | 41% |
| GeckoTerminal trending only | 291 | 121 | 256 | -13% | -17% | 27% |
| Found by both | 4 | 2 | 3 | -39% | -37% | 33% |

## Safety check coverage
Of 238 high-scoring tokens checked: 214 passed, 15 failed, 9 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
