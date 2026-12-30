# Screener results
_Updated 2026-12-30 09:10 UTC. 576 candidates logged, 233 alerted (115 distinct coins, 118 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 214 | 68 | 32% | -$113.24 | -$0.53 | +$15.00 | -$9.72 | 14 |
| Alerted, first alert per coin only | 107 | 30 | 28% | -$42.50 | -$0.40 | +$15.00 | -$9.72 | 3 |
| Other candidates (not alerted) | 314 | 98 | 31% | -$220.89 | -$0.70 | +$15.00 | -$10.00 | 21 |

Check against the old sell point (+$10): on the 528 trades that are closed under both rules, the current rule made -$334.13 and the old one -$217.39.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-30 09:00 | PEPIUS | failed safety | time | 24.0h | +$1.82 |
| 2026-12-30 09:00 | $1 | not alerted | time | 24.0h | -$0.53 |
| 2026-12-30 08:30 | 灭霸 | alerted | time | 24.0h | +$4.84 |
| 2026-12-30 08:15 | BANK | not alerted | time | 24.0h | -$2.64 |
| 2026-12-30 07:15 | 2027 | alerted | time | 24.0h | -$1.26 |
| 2026-12-30 07:00 | three | repeat alert | time | 24.0h | +$0.25 |
| 2026-12-30 06:50 | three | not alerted | time | 24.0h | -$0.06 |
| 2026-12-30 06:45 | PCT | not alerted | stop | 5.2h | -$3.75 |
| 2026-12-30 05:15 | 486 | not alerted | time | 24.0h | -$1.55 |
| 2026-12-30 04:50 | HOGWARTS | not alerted | stop | 3.6h | -$3.43 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 348 | -$0.62 | - | - | - |
| Skip coins under 2 days old | 249 | -$0.39 | 99 | -$1.23 | 4% |
| Skip coins already up 100%+ the day before | 244 | -$0.45 | 104 | -$1.05 | 11% |
| Skip both kinds | 225 | -$0.40 | 123 | -$1.04 | 9% |

Trades counted so far: 348. Newer ones still in their first day, not counted yet: 45. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 233 | -1% (229) | -3% (228) | -9% (215) | 34% | 24 |
| Alerted, first alert per coin only | 115 | -0% (112) | -4% (114) | -13% (108) | 31% | 22 |
| Failed safety (not alerted) | 16 | +2% (16) | +7% (16) | -4% (16) | 50% | 5 |
| Other candidates (not alerted) | 327 | -1% (319) | -5% (317) | -11% (300) | 34% | 37 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 148 | -1% (146) | -8% (142) | -17% (135) | 33% | 22 |
| Score 40-60 | 166 | -1% (161) | -1% (162) | -8% (154) | 36% | 14 |
| Score 60+ | 262 | -1% (257) | -3% (257) | -9% (242) | 35% | 30 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 210 | +13% | -18% | 17% | 7% | 38% | 16% |
| Alerted, first alert per coin only | 103 | +19% | -26% | 29% | 14% | 50% | 27% |
| Other candidates (not alerted) | 292 | +19% | -26% | 22% | 10% | 42% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 210 | -9% | -13% | -100% |
| Alerted (passed safety) | Stop at -30% | 210 | -11% | -8% | -97% |
| Alerted (passed safety) | Take profit at +100% | 210 | -7% | -7% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 210 | -9% | -3% | -97% |
| Alerted, first alert per coin only | Hold 24h | 103 | -13% | -20% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 103 | -20% | -10% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 103 | -11% | -7% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 103 | -12% | +1% | -97% |
| Other candidates (not alerted) | Hold 24h | 292 | -11% | -11% | -100% |
| Other candidates (not alerted) | Stop at -30% | 292 | -15% | -4% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 292 | -10% | -10% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 292 | -14% | -5% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 249 | 97 | 232 | -7% | -10% | 42% |
| GeckoTerminal trending only | 322 | 134 | 295 | -12% | -14% | 29% |
| Found by both | 5 | 2 | 4 | -27% | -32% | 25% |

## Safety check coverage
Of 262 high-scoring tokens checked: 235 passed, 16 failed, 11 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
