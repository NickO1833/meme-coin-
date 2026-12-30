# Screener results
_Updated 2026-12-30 07:05 UTC. 569 candidates logged, 231 alerted (114 distinct coins, 117 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 212 | 67 | 32% | -$116.82 | -$0.55 | +$15.00 | -$9.72 | 14 |
| Alerted, first alert per coin only | 105 | 29 | 28% | -$46.08 | -$0.44 | +$15.00 | -$9.72 | 4 |
| Other candidates (not alerted) | 311 | 97 | 31% | -$219.54 | -$0.71 | +$15.00 | -$10.00 | 19 |

Check against the old sell point (+$10): on the 523 trades that are closed under both rules, the current rule made -$336.35 and the old one -$244.22.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-30 07:00 | three | repeat alert | time | 24.0h | +$0.25 |
| 2026-12-30 06:50 | three | not alerted | time | 24.0h | -$0.06 |
| 2026-12-30 06:45 | PCT | not alerted | stop | 5.2h | -$3.75 |
| 2026-12-30 05:15 | 486 | not alerted | time | 24.0h | -$1.55 |
| 2026-12-30 04:50 | HOGWARTS | not alerted | stop | 3.6h | -$3.43 |
| 2026-12-30 04:45 | CLAUDIA | repeat alert | time | 24.0h | -$0.04 |
| 2026-12-30 04:32 | WHOSRIGHT | not alerted | stop | 5.0h | -$3.10 |
| 2026-12-30 04:00 | CLAUDIA | not alerted | time | 24.0h | +$0.36 |
| 2026-12-30 03:15 | JOB | not alerted | time | 24.0h | +$2.07 |
| 2026-12-30 03:15 | LOOKSMAX | not alerted | time | 24.0h | -$1.49 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 343 | -$0.64 | - | - | - |
| Skip coins under 2 days old | 246 | -$0.40 | 97 | -$1.26 | 4% |
| Skip coins already up 100%+ the day before | 242 | -$0.44 | 101 | -$1.13 | 9% |
| Skip both kinds | 223 | -$0.39 | 120 | -$1.11 | 6% |

Trades counted so far: 343. Newer ones still in their first day, not counted yet: 43. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 231 | -1% (229) | -3% (227) | -9% (213) | 34% | 24 |
| Alerted, first alert per coin only | 114 | -0% (112) | -4% (114) | -14% (106) | 30% | 22 |
| Failed safety (not alerted) | 16 | +2% (16) | +7% (16) | -11% (15) | 47% | 5 |
| Other candidates (not alerted) | 322 | -1% (317) | -5% (314) | -11% (298) | 35% | 37 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 146 | -1% (145) | -8% (141) | -17% (135) | 33% | 22 |
| Score 40-60 | 163 | -1% (160) | -1% (160) | -8% (152) | 36% | 14 |
| Score 60+ | 260 | -1% (257) | -3% (256) | -9% (239) | 35% | 30 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 208 | +13% | -18% | 16% | 6% | 38% | 16% |
| Alerted, first alert per coin only | 101 | +18% | -31% | 28% | 12% | 50% | 28% |
| Other candidates (not alerted) | 290 | +19% | -26% | 22% | 10% | 42% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 208 | -9% | -14% | -100% |
| Alerted (passed safety) | Stop at -30% | 208 | -11% | -8% | -97% |
| Alerted (passed safety) | Take profit at +100% | 208 | -7% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 208 | -9% | -4% | -97% |
| Alerted, first alert per coin only | Hold 24h | 101 | -14% | -21% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 101 | -30% | -10% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 101 | -11% | -9% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 101 | -14% | -1% | -97% |
| Other candidates (not alerted) | Hold 24h | 290 | -11% | -11% | -100% |
| Other candidates (not alerted) | Stop at -30% | 290 | -15% | -4% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 290 | -10% | -10% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 290 | -14% | -5% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 246 | 96 | 231 | -7% | -10% | 42% |
| GeckoTerminal trending only | 319 | 133 | 291 | -12% | -14% | 29% |
| Found by both | 4 | 2 | 4 | -27% | -32% | 25% |

## Safety check coverage
Of 260 high-scoring tokens checked: 233 passed, 16 failed, 11 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
