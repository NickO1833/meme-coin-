# Screener results
_Updated 2026-12-26 12:55 UTC. 392 candidates logged, 158 alerted (82 distinct coins, 76 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 139 | 45 | 32% | -$81.13 | -$0.58 | +$15.00 | -$9.72 | 14 |
| Alerted, first alert per coin only | 73 | 19 | 26% | -$58.93 | -$0.81 | +$15.00 | -$9.72 | 4 |
| Other candidates (not alerted) | 212 | 74 | 35% | -$73.68 | -$0.35 | +$15.00 | -$10.00 | 14 |

Check against the old sell point (+$10): on the 351 trades that are closed under both rules, the current rule made -$154.80 and the old one -$112.86.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-26 08:15 | SOLC | not alerted | time | 24.0h | -$1.66 |
| 2026-12-26 08:15 | ZEC | not alerted | time | 24.0h | -$0.13 |
| 2026-12-26 07:45 | ZOGE | repeat alert | time | 24.0h | +$1.58 |
| 2026-12-26 07:00 | SKYAI | repeat alert | time | 24.0h | +$1.81 |
| 2026-12-26 06:30 | SKYAI | not alerted | time | 24.0h | +$2.70 |
| 2026-12-26 06:15 | AgenC | repeat alert | time | 24.0h | -$1.06 |
| 2026-12-26 06:03 | 我要一杯 | not alerted | stop | 1.2h | -$3.27 |
| 2026-12-26 05:26 | SOLC | repeat alert | stop | 14.7h | -$3.00 |
| 2026-12-26 05:15 | KELD | alerted | stop | 16.8h | -$3.04 |
| 2026-12-26 03:10 | Jesus | not alerted | stop | 8.0h | -$3.03 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 169 | +$0.04 | - | - | - |
| Skip coins under 2 days old | 113 | +$0.06 | 56 | +$0.02 | 51% |
| Skip coins already up 100%+ the day before | 110 | -$0.07 | 59 | +$0.25 | 67% |
| Skip both kinds | 98 | -$0.10 | 71 | +$0.24 | 68% |

Trades counted so far: 169. Newer ones still in their first day, not counted yet: 40. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 158 | -1% (155) | -2% (155) | -9% (140) | 36% | 12 |
| Alerted, first alert per coin only | 82 | -0% (79) | -4% (81) | -15% (75) | 31% | 12 |
| Failed safety (not alerted) | 10 | +2% (10) | +3% (10) | -39% (10) | 50% | 4 |
| Other candidates (not alerted) | 224 | -0% (217) | -5% (216) | -10% (202) | 40% | 24 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 98 | -0% (96) | -7% (95) | -15% (87) | 38% | 14 |
| Score 40-60 | 116 | -0% (112) | -1% (111) | -7% (106) | 41% | 10 |
| Score 60+ | 178 | -0% (174) | -2% (175) | -9% (159) | 37% | 16 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 135 | +14% | -19% | 16% | 6% | 36% | 13% |
| Alerted, first alert per coin only | 70 | +18% | -32% | 26% | 10% | 51% | 26% |
| Other candidates (not alerted) | 194 | +22% | -24% | 28% | 14% | 40% | 26% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 135 | -9% | -11% | -100% |
| Alerted (passed safety) | Stop at -30% | 135 | -11% | -6% | -52% |
| Alerted (passed safety) | Take profit at +100% | 135 | -8% | -7% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 135 | -10% | -3% | -52% |
| Alerted, first alert per coin only | Hold 24h | 70 | -14% | -19% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 70 | -30% | -9% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 70 | -12% | -11% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 70 | -16% | -3% | -52% |
| Other candidates (not alerted) | Hold 24h | 194 | -10% | -7% | -100% |
| Other candidates (not alerted) | Stop at -30% | 194 | -14% | -2% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 194 | -6% | -3% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 194 | -12% | -0% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 190 | 73 | 181 | -7% | -8% | 44% |
| GeckoTerminal trending only | 199 | 83 | 169 | -11% | -11% | 33% |
| Found by both | 3 | 2 | 2 | -36% | -36% | 50% |

## Safety check coverage
Of 178 high-scoring tokens checked: 160 passed, 10 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
