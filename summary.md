# Screener results
_Updated 2026-12-28 11:20 UTC. 483 candidates logged, 196 alerted (100 distinct coins, 96 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 180 | 54 | 30% | -$106.28 | -$0.59 | +$15.00 | -$9.72 | 11 |
| Alerted, first alert per coin only | 90 | 23 | 26% | -$45.00 | -$0.50 | +$15.00 | -$9.72 | 5 |
| Other candidates (not alerted) | 257 | 82 | 32% | -$160.96 | -$0.63 | +$15.00 | -$10.00 | 22 |

Check against the old sell point (+$10): on the 437 trades that are closed under both rules, the current rule made -$267.24 and the old one -$178.45.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-28 10:25 | ZOGE | repeat alert | time | 24.0h | -$0.62 |
| 2026-12-28 09:50 | P3P3 | alerted | stop | 8.1h | -$3.34 |
| 2026-12-28 09:40 | Pilly | repeat alert | stop | 15.7h | -$3.39 |
| 2026-12-28 08:25 | FINE | alerted | target | 5.4h | +$15.00 |
| 2026-12-28 08:15 | PINO | not alerted | time | 24.0h | -$0.48 |
| 2026-12-28 07:30 | LITT | repeat alert | stop | 11.4h | -$3.17 |
| 2026-12-28 07:30 | FUKU | alerted | stop | 5.0h | -$4.39 |
| 2026-12-28 07:15 | AgenC | not alerted | time | 24.0h | -$2.97 |
| 2026-12-28 07:05 | OpiumBird | not alerted | stop | 16.8h | -$3.08 |
| 2026-12-28 07:05 | OpiumBird | alerted | stop | 15.6h | -$3.53 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 246 | -$0.46 | - | - | - |
| Skip coins under 2 days old | 172 | -$0.18 | 74 | -$1.11 | 7% |
| Skip coins already up 100%+ the day before | 168 | -$0.23 | 78 | -$0.95 | 13% |
| Skip both kinds | 152 | -$0.19 | 94 | -$0.89 | 13% |

Trades counted so far: 246. Newer ones still in their first day, not counted yet: 54. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 196 | -0% (194) | -2% (194) | -9% (174) | 33% | 18 |
| Alerted, first alert per coin only | 100 | -0% (98) | -3% (100) | -13% (88) | 30% | 16 |
| Failed safety (not alerted) | 13 | +2% (13) | +6% (13) | -39% (10) | 50% | 4 |
| Other candidates (not alerted) | 274 | -1% (268) | -4% (267) | -11% (245) | 36% | 31 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 123 | -1% (122) | -7% (119) | -15% (110) | 35% | 18 |
| Score 40-60 | 140 | -0% (136) | -1% (137) | -7% (125) | 38% | 12 |
| Score 60+ | 220 | -0% (217) | -2% (218) | -10% (194) | 35% | 23 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 169 | +14% | -18% | 17% | 7% | 37% | 15% |
| Alerted, first alert per coin only | 83 | +19% | -26% | 28% | 12% | 49% | 27% |
| Other candidates (not alerted) | 237 | +20% | -24% | 25% | 12% | 41% | 28% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 169 | -9% | -12% | -100% |
| Alerted (passed safety) | Stop at -30% | 169 | -11% | -7% | -97% |
| Alerted (passed safety) | Take profit at +100% | 169 | -9% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 169 | -10% | -3% | -97% |
| Alerted, first alert per coin only | Hold 24h | 83 | -13% | -19% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 83 | -18% | -9% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 83 | -12% | -10% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 83 | -14% | -1% | -97% |
| Other candidates (not alerted) | Hold 24h | 237 | -11% | -12% | -100% |
| Other candidates (not alerted) | Stop at -30% | 237 | -14% | -5% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 237 | -9% | -7% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 237 | -13% | -3% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 221 | 85 | 200 | -7% | -9% | 44% |
| GeckoTerminal trending only | 259 | 109 | 226 | -12% | -16% | 28% |
| Found by both | 3 | 2 | 3 | -39% | -37% | 33% |

## Safety check coverage
Of 220 high-scoring tokens checked: 198 passed, 13 failed, 9 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
