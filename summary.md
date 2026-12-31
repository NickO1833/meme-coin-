# Screener results
_Updated 2026-12-31 09:15 UTC. 615 candidates logged, 252 alerted (121 distinct coins, 131 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 231 | 74 | 32% | -$131.94 | -$0.57 | +$15.00 | -$9.82 | 16 |
| Alerted, first alert per coin only | 112 | 30 | 27% | -$61.87 | -$0.55 | +$15.00 | -$9.82 | 4 |
| Other candidates (not alerted) | 338 | 104 | 31% | -$252.11 | -$0.75 | +$15.00 | -$10.00 | 17 |

Check against the old sell point (+$10): on the 569 trades that are closed under both rules, the current rule made -$384.05 and the old one -$267.31.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-31 09:00 | SKYAI | repeat alert | time | 24.0h | -$1.31 |
| 2026-12-31 05:45 | AgenC | repeat alert | time | 24.0h | +$5.65 |
| 2026-12-31 05:30 | Imagine | not alerted | time | 24.0h | +$5.13 |
| 2026-12-31 05:15 | TROLL | repeat alert | time | 24.0h | +$0.30 |
| 2026-12-31 05:15 | CLAUDIA | repeat alert | time | 24.0h | +$0.08 |
| 2026-12-31 04:45 | CLAUDIA | not alerted | time | 24.0h | -$0.03 |
| 2026-12-31 03:15 | SOLC | not alerted | time | 24.0h | +$2.36 |
| 2026-12-31 03:15 | LOOKSMAX | not alerted | time | 24.0h | -$0.63 |
| 2026-12-31 03:00 | PEPAD | repeat alert | time | 24.0h | -$0.36 |
| 2026-12-31 02:50 | PEPAD | not alerted | time | 24.0h | -$0.33 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 393 | -$0.65 | - | - | - |
| Skip coins under 2 days old | 284 | -$0.41 | 109 | -$1.29 | 3% |
| Skip coins already up 100%+ the day before | 280 | -$0.46 | 113 | -$1.12 | 8% |
| Skip both kinds | 258 | -$0.40 | 135 | -$1.14 | 5% |

Trades counted so far: 393. Newer ones still in their first day, not counted yet: 39. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 252 | -1% (250) | -3% (247) | -9% (233) | 34% | 25 |
| Alerted, first alert per coin only | 121 | -0% (119) | -4% (119) | -15% (115) | 30% | 23 |
| Failed safety (not alerted) | 17 | +2% (17) | +7% (17) | -4% (16) | 50% | 5 |
| Other candidates (not alerted) | 346 | -1% (340) | -4% (342) | -11% (327) | 34% | 40 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 157 | -1% (156) | -7% (156) | -17% (148) | 32% | 24 |
| Score 40-60 | 176 | -1% (172) | -2% (173) | -8% (166) | 35% | 15 |
| Score 60+ | 282 | -1% (279) | -3% (277) | -9% (262) | 35% | 31 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 228 | +12% | -18% | 17% | 7% | 36% | 15% |
| Alerted, first alert per coin only | 110 | +17% | -29% | 28% | 14% | 50% | 27% |
| Other candidates (not alerted) | 319 | +18% | -25% | 22% | 9% | 42% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 228 | -8% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 228 | -10% | -5% | -97% |
| Alerted (passed safety) | Take profit at +100% | 228 | -7% | -7% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 228 | -8% | -3% | -97% |
| Alerted, first alert per coin only | Hold 24h | 110 | -14% | -14% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 110 | -28% | -4% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 110 | -12% | -8% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 110 | -14% | +0% | -97% |
| Other candidates (not alerted) | Hold 24h | 319 | -11% | -12% | -100% |
| Other candidates (not alerted) | Stop at -30% | 319 | -16% | -5% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 319 | -10% | -11% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 319 | -14% | -6% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 263 | 104 | 249 | -6% | -11% | 40% |
| GeckoTerminal trending only | 346 | 146 | 322 | -11% | -12% | 30% |
| Found by both | 6 | 2 | 5 | -39% | -36% | 20% |

## Safety check coverage
Of 282 high-scoring tokens checked: 254 passed, 17 failed, 11 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
