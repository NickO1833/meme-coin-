# Screener results
_Updated 2026-12-26 19:50 UTC. 405 candidates logged, 163 alerted (86 distinct coins, 77 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 148 | 48 | 32% | -$85.50 | -$0.58 | +$15.00 | -$9.72 | 10 |
| Alerted, first alert per coin only | 76 | 20 | 26% | -$53.62 | -$0.71 | +$15.00 | -$9.72 | 5 |
| Other candidates (not alerted) | 217 | 75 | 35% | -$86.29 | -$0.40 | +$15.00 | -$10.00 | 17 |

Check against the old sell point (+$10): on the 365 trades that are closed under both rules, the current rule made -$171.79 and the old one -$95.66.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-26 19:25 | PEPIUS | repeat alert | stop | 15.4h | -$4.82 |
| 2026-12-26 19:25 | GRINCHMAS | not alerted | stop | 12.9h | -$9.73 |
| 2026-12-26 19:15 | three | repeat alert | stop | 19.6h | -$3.10 |
| 2026-12-26 19:00 | noice | repeat alert | time | 24.0h | +$1.75 |
| 2026-12-26 18:55 | $1 | alerted | target | 13.7h | +$15.00 |
| 2026-12-26 18:35 | PIE | repeat alert | time | 24.0h | +$0.66 |
| 2026-12-26 18:05 | ASTERMAS | alerted | stop | 17.3h | -$9.46 |
| 2026-12-26 18:00 | Imagine | not alerted | time | 24.0h | +$1.90 |
| 2026-12-26 16:30 | RATS | repeat alert | time | 24.0h | -$0.69 |
| 2026-12-26 15:30 | GRINCHMAS | repeat alert | stop | 8.8h | -$3.49 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 186 | -$0.24 | - | - | - |
| Skip coins under 2 days old | 123 | -$0.01 | 63 | -$0.69 | 20% |
| Skip coins already up 100%+ the day before | 120 | -$0.12 | 66 | -$0.45 | 33% |
| Skip both kinds | 108 | -$0.15 | 78 | -$0.36 | 41% |

Trades counted so far: 186. Newer ones still in their first day, not counted yet: 36. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 163 | -0% (161) | -2% (158) | -9% (147) | 35% | 14 |
| Alerted, first alert per coin only | 86 | -0% (84) | -4% (82) | -15% (78) | 29% | 14 |
| Failed safety (not alerted) | 10 | +2% (10) | +3% (10) | -39% (10) | 50% | 4 |
| Other candidates (not alerted) | 232 | -0% (226) | -4% (225) | -11% (212) | 38% | 28 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 104 | -0% (102) | -7% (98) | -16% (93) | 37% | 16 |
| Score 40-60 | 118 | -0% (115) | -1% (117) | -7% (110) | 39% | 12 |
| Score 60+ | 183 | -0% (180) | -2% (178) | -9% (166) | 37% | 18 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 142 | +14% | -19% | 15% | 6% | 37% | 14% |
| Alerted, first alert per coin only | 73 | +17% | -32% | 25% | 10% | 52% | 27% |
| Other candidates (not alerted) | 204 | +22% | -25% | 27% | 13% | 42% | 28% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 142 | -9% | -12% | -100% |
| Alerted (passed safety) | Stop at -30% | 142 | -11% | -7% | -97% |
| Alerted (passed safety) | Take profit at +100% | 142 | -8% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 142 | -9% | -4% | -97% |
| Alerted, first alert per coin only | Hold 24h | 73 | -15% | -21% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 73 | -30% | -11% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 73 | -13% | -14% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 73 | -16% | -4% | -97% |
| Other candidates (not alerted) | Hold 24h | 204 | -11% | -9% | -100% |
| Other candidates (not alerted) | Stop at -30% | 204 | -15% | -3% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 204 | -8% | -6% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 204 | -13% | -2% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 197 | 76 | 186 | -7% | -9% | 44% |
| GeckoTerminal trending only | 205 | 85 | 181 | -12% | -14% | 31% |
| Found by both | 3 | 2 | 2 | -36% | -36% | 50% |

## Safety check coverage
Of 183 high-scoring tokens checked: 165 passed, 10 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
