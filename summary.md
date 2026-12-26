# Screener results
_Updated 2026-12-26 15:40 UTC. 396 candidates logged, 159 alerted (82 distinct coins, 77 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 141 | 45 | 32% | -$84.84 | -$0.60 | +$15.00 | -$9.72 | 13 |
| Alerted, first alert per coin only | 74 | 19 | 26% | -$59.16 | -$0.80 | +$15.00 | -$9.72 | 3 |
| Other candidates (not alerted) | 215 | 74 | 34% | -$78.46 | -$0.36 | +$15.00 | -$10.00 | 14 |

Check against the old sell point (+$10): on the 356 trades that are closed under both rules, the current rule made -$163.30 and the old one -$121.36.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-26 15:30 | GRINCHMAS | repeat alert | stop | 8.8h | -$3.49 |
| 2026-12-26 15:15 | BIRB | not alerted | time | 24.0h | -$1.10 |
| 2026-12-26 15:00 | RATS | not alerted | time | 24.0h | -$0.55 |
| 2026-12-26 14:25 | WLCCC | not alerted | stop | 0.6h | -$3.14 |
| 2026-12-26 12:55 | TECH | alerted | time | 24.0h | -$0.22 |
| 2026-12-26 08:15 | SOLC | not alerted | time | 24.0h | -$1.66 |
| 2026-12-26 08:15 | ZEC | not alerted | time | 24.0h | -$0.13 |
| 2026-12-26 07:45 | ZOGE | repeat alert | time | 24.0h | +$1.58 |
| 2026-12-26 07:00 | SKYAI | repeat alert | time | 24.0h | +$1.81 |
| 2026-12-26 06:30 | SKYAI | not alerted | time | 24.0h | +$2.70 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 175 | -$0.06 | - | - | - |
| Skip coins under 2 days old | 117 | +$0.01 | 58 | -$0.21 | 40% |
| Skip coins already up 100%+ the day before | 114 | -$0.11 | 61 | +$0.02 | 56% |
| Skip both kinds | 102 | -$0.14 | 73 | +$0.05 | 60% |

Trades counted so far: 175. Newer ones still in their first day, not counted yet: 38. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 159 | -0% (156) | -2% (156) | -9% (143) | 35% | 13 |
| Alerted, first alert per coin only | 82 | -0% (80) | -4% (81) | -15% (77) | 30% | 13 |
| Failed safety (not alerted) | 10 | +2% (10) | +3% (10) | -39% (10) | 50% | 4 |
| Other candidates (not alerted) | 227 | -0% (221) | -4% (221) | -10% (205) | 39% | 25 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 100 | -0% (98) | -7% (97) | -15% (88) | 38% | 15 |
| Score 40-60 | 117 | -0% (114) | -0% (114) | -7% (108) | 40% | 10 |
| Score 60+ | 179 | -0% (175) | -2% (176) | -10% (162) | 36% | 17 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 138 | +14% | -19% | 15% | 6% | 37% | 14% |
| Alerted, first alert per coin only | 72 | +18% | -32% | 25% | 10% | 51% | 26% |
| Other candidates (not alerted) | 197 | +22% | -24% | 27% | 14% | 40% | 26% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 138 | -9% | -12% | -100% |
| Alerted (passed safety) | Stop at -30% | 138 | -11% | -7% | -52% |
| Alerted (passed safety) | Take profit at +100% | 138 | -8% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 138 | -10% | -3% | -52% |
| Alerted, first alert per coin only | Hold 24h | 72 | -14% | -20% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 72 | -30% | -10% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 72 | -12% | -12% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 72 | -16% | -3% | -52% |
| Other candidates (not alerted) | Hold 24h | 197 | -10% | -7% | -100% |
| Other candidates (not alerted) | Stop at -30% | 197 | -14% | -2% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 197 | -7% | -3% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 197 | -12% | -1% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 192 | 73 | 183 | -7% | -9% | 43% |
| GeckoTerminal trending only | 201 | 84 | 173 | -11% | -12% | 32% |
| Found by both | 3 | 2 | 2 | -36% | -36% | 50% |

## Safety check coverage
Of 179 high-scoring tokens checked: 161 passed, 10 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
