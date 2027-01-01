# Screener results
_Updated 2027-01-01 08:10 UTC. 656 candidates logged, 269 alerted (127 distinct coins, 142 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 252 | 80 | 32% | -$130.43 | -$0.52 | +$15.00 | -$9.82 | 12 |
| Alerted, first alert per coin only | 118 | 32 | 27% | -$55.46 | -$0.47 | +$15.00 | -$9.82 | 4 |
| Other candidates (not alerted) | 361 | 111 | 31% | -$248.89 | -$0.69 | +$15.00 | -$10.00 | 18 |

Check against the old sell point (+$10): on the 613 trades that are closed under both rules, the current rule made -$379.33 and the old one -$269.75.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2027-01-01 07:56 | 美祥善 | alerted | time | 24.0h | -$1.63 |
| 2027-01-01 07:40 | BABYZOGE | repeat alert | stop | 13.2h | -$3.16 |
| 2027-01-01 06:20 | $1 | not alerted | stop | 16.3h | -$3.06 |
| 2027-01-01 06:20 | $1 | repeat alert | stop | 16.1h | -$3.05 |
| 2027-01-01 06:15 | CLAUDIA | repeat alert | time | 24.0h | -$1.78 |
| 2027-01-01 05:45 | AgenC | repeat alert | time | 24.0h | -$1.99 |
| 2027-01-01 05:30 | TROLL | repeat alert | time | 24.0h | -$0.58 |
| 2027-01-01 05:30 | CLAUDIA | not alerted | time | 24.0h | -$1.68 |
| 2027-01-01 03:50 | Pnut  | not alerted | stop | 23.6h | -$3.04 |
| 2027-01-01 03:15 | USELESS | repeat alert | time | 24.0h | -$1.25 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 431 | -$0.64 | - | - | - |
| Skip coins under 2 days old | 314 | -$0.35 | 117 | -$1.43 | 1% |
| Skip coins already up 100%+ the day before | 312 | -$0.41 | 119 | -$1.26 | 2% |
| Skip both kinds | 287 | -$0.32 | 144 | -$1.28 | 1% |

Trades counted so far: 431. Newer ones still in their first day, not counted yet: 42. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 269 | -1% (266) | -3% (264) | -8% (252) | 34% | 26 |
| Alerted, first alert per coin only | 127 | -0% (124) | -4% (126) | -15% (121) | 29% | 24 |
| Failed safety (not alerted) | 17 | +2% (17) | +7% (17) | -4% (17) | 47% | 5 |
| Other candidates (not alerted) | 370 | -1% (364) | -4% (364) | -11% (345) | 34% | 42 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 163 | -1% (162) | -7% (162) | -17% (157) | 32% | 26 |
| Score 40-60 | 194 | -1% (190) | -2% (189) | -7% (175) | 35% | 15 |
| Score 60+ | 299 | -1% (295) | -3% (294) | -8% (282) | 34% | 32 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 247 | +12% | -17% | 16% | 6% | 36% | 15% |
| Alerted, first alert per coin only | 116 | +16% | -29% | 27% | 13% | 50% | 28% |
| Other candidates (not alerted) | 337 | +18% | -25% | 22% | 9% | 42% | 28% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 247 | -8% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 247 | -10% | -5% | -98% |
| Alerted (passed safety) | Take profit at +100% | 247 | -7% | -7% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 247 | -8% | -3% | -98% |
| Alerted, first alert per coin only | Hold 24h | 116 | -16% | -15% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 116 | -28% | -5% | -98% |
| Alerted, first alert per coin only | Take profit at +100% | 116 | -12% | -9% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 116 | -16% | -1% | -98% |
| Other candidates (not alerted) | Hold 24h | 337 | -11% | -12% | -100% |
| Other candidates (not alerted) | Stop at -30% | 337 | -15% | -5% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 337 | -9% | -11% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 337 | -14% | -6% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 280 | 110 | 263 | -6% | -11% | 40% |
| GeckoTerminal trending only | 370 | 157 | 345 | -11% | -12% | 30% |
| Found by both | 6 | 2 | 6 | -27% | -32% | 17% |

## Safety check coverage
Of 299 high-scoring tokens checked: 271 passed, 17 failed, 11 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
