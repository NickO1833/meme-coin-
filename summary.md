# Screener results
_Updated 2026-12-26 17:41 UTC. 398 candidates logged, 161 alerted (84 distinct coins, 77 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 142 | 45 | 32% | -$85.52 | -$0.60 | +$15.00 | -$9.72 | 14 |
| Alerted, first alert per coin only | 74 | 19 | 26% | -$59.16 | -$0.80 | +$15.00 | -$9.72 | 5 |
| Other candidates (not alerted) | 215 | 74 | 34% | -$78.46 | -$0.36 | +$15.00 | -$10.00 | 14 |

Check against the old sell point (+$10): on the 357 trades that are closed under both rules, the current rule made -$163.98 and the old one -$122.04.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-26 16:30 | RATS | repeat alert | time | 24.0h | -$0.69 |
| 2026-12-26 15:30 | GRINCHMAS | repeat alert | stop | 8.8h | -$3.49 |
| 2026-12-26 15:15 | BIRB | not alerted | time | 24.0h | -$1.10 |
| 2026-12-26 15:00 | RATS | not alerted | time | 24.0h | -$0.55 |
| 2026-12-26 14:25 | WLCCC | not alerted | stop | 0.6h | -$3.14 |
| 2026-12-26 12:55 | TECH | alerted | time | 24.0h | -$0.22 |
| 2026-12-26 08:15 | SOLC | not alerted | time | 24.0h | -$1.66 |
| 2026-12-26 08:15 | ZEC | not alerted | time | 24.0h | -$0.13 |
| 2026-12-26 07:45 | ZOGE | repeat alert | time | 24.0h | +$1.58 |
| 2026-12-26 07:00 | SKYAI | repeat alert | time | 24.0h | +$1.81 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 180 | -$0.21 | - | - | - |
| Skip coins under 2 days old | 118 | +$0.01 | 62 | -$0.62 | 21% |
| Skip coins already up 100%+ the day before | 115 | -$0.11 | 65 | -$0.39 | 36% |
| Skip both kinds | 103 | -$0.14 | 77 | -$0.30 | 41% |

Trades counted so far: 180. Newer ones still in their first day, not counted yet: 35. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 161 | -1% (159) | -2% (157) | -9% (145) | 34% | 14 |
| Alerted, first alert per coin only | 84 | -0% (82) | -4% (81) | -15% (78) | 29% | 14 |
| Failed safety (not alerted) | 10 | +2% (10) | +3% (10) | -39% (10) | 50% | 4 |
| Other candidates (not alerted) | 227 | -0% (222) | -4% (222) | -10% (208) | 38% | 27 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 100 | -0% (99) | -7% (97) | -15% (89) | 37% | 15 |
| Score 40-60 | 117 | -0% (114) | -1% (115) | -7% (110) | 39% | 12 |
| Score 60+ | 181 | -0% (178) | -2% (177) | -10% (164) | 36% | 18 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 140 | +14% | -19% | 15% | 6% | 37% | 14% |
| Alerted, first alert per coin only | 73 | +17% | -32% | 25% | 10% | 52% | 27% |
| Other candidates (not alerted) | 200 | +22% | -25% | 27% | 14% | 41% | 27% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 140 | -9% | -12% | -100% |
| Alerted (passed safety) | Stop at -30% | 140 | -11% | -7% | -97% |
| Alerted (passed safety) | Take profit at +100% | 140 | -8% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 140 | -10% | -4% | -97% |
| Alerted, first alert per coin only | Hold 24h | 73 | -15% | -21% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 73 | -30% | -11% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 73 | -13% | -14% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 73 | -16% | -4% | -97% |
| Other candidates (not alerted) | Hold 24h | 200 | -11% | -9% | -100% |
| Other candidates (not alerted) | Stop at -30% | 200 | -14% | -3% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 200 | -7% | -5% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 200 | -13% | -2% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 193 | 74 | 183 | -7% | -9% | 43% |
| GeckoTerminal trending only | 202 | 85 | 178 | -12% | -13% | 31% |
| Found by both | 3 | 2 | 2 | -36% | -36% | 50% |

## Safety check coverage
Of 181 high-scoring tokens checked: 163 passed, 10 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
