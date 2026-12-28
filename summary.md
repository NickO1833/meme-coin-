# Screener results
_Updated 2026-12-28 07:05 UTC. 478 candidates logged, 195 alerted (100 distinct coins, 95 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 174 | 53 | 30% | -$106.38 | -$0.61 | +$15.00 | -$9.72 | 16 |
| Alerted, first alert per coin only | 87 | 22 | 25% | -$52.28 | -$0.60 | +$15.00 | -$9.72 | 8 |
| Other candidates (not alerted) | 255 | 82 | 32% | -$157.51 | -$0.62 | +$15.00 | -$10.00 | 20 |

Check against the old sell point (+$10): on the 429 trades that are closed under both rules, the current rule made -$263.89 and the old one -$184.49.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-28 07:05 | OpiumBird | not alerted | stop | 16.8h | -$3.08 |
| 2026-12-28 07:05 | OpiumBird | alerted | stop | 15.6h | -$3.53 |
| 2026-12-28 05:40 | $1 | alerted | stop | 0.4h | -$3.30 |
| 2026-12-28 04:55 | SKYAI | repeat alert | stop | 21.7h | -$3.04 |
| 2026-12-28 04:55 | 4ZKORE | alerted | stop | 13.1h | -$3.20 |
| 2026-12-28 04:46 | TAOTAO | not alerted | stop | 0.2h | -$4.04 |
| 2026-12-28 04:30 | XDP | repeat alert | time | 24.0h | +$0.09 |
| 2026-12-28 04:20 | POPCZ | not alerted | stop | 8.0h | -$3.09 |
| 2026-12-28 04:00 | LOOKSMAX | not alerted | stop | 0.8h | -$3.47 |
| 2026-12-28 03:30 | CLAUDIA | repeat alert | time | 24.0h | -$0.95 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 240 | -$0.41 | - | - | - |
| Skip coins under 2 days old | 166 | -$0.10 | 74 | -$1.11 | 6% |
| Skip coins already up 100%+ the day before | 162 | -$0.15 | 78 | -$0.95 | 10% |
| Skip both kinds | 146 | -$0.11 | 94 | -$0.89 | 11% |

Trades counted so far: 240. Newer ones still in their first day, not counted yet: 55. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 195 | -0% (192) | -2% (187) | -9% (170) | 34% | 18 |
| Alerted, first alert per coin only | 100 | -0% (98) | -3% (95) | -13% (88) | 30% | 16 |
| Failed safety (not alerted) | 13 | +2% (13) | +3% (12) | -39% (10) | 50% | 4 |
| Other candidates (not alerted) | 270 | -0% (263) | -4% (263) | -11% (243) | 37% | 31 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 120 | -0% (118) | -7% (117) | -16% (109) | 35% | 18 |
| Score 40-60 | 139 | -0% (135) | -1% (135) | -7% (124) | 38% | 12 |
| Score 60+ | 219 | -0% (215) | -2% (210) | -9% (190) | 35% | 23 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 165 | +14% | -18% | 18% | 7% | 36% | 15% |
| Alerted, first alert per coin only | 83 | +19% | -26% | 28% | 12% | 49% | 27% |
| Other candidates (not alerted) | 235 | +20% | -24% | 25% | 12% | 42% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 165 | -9% | -12% | -100% |
| Alerted (passed safety) | Stop at -30% | 165 | -11% | -7% | -97% |
| Alerted (passed safety) | Take profit at +100% | 165 | -8% | -7% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 165 | -9% | -3% | -97% |
| Alerted, first alert per coin only | Hold 24h | 83 | -13% | -19% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 83 | -18% | -9% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 83 | -12% | -10% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 83 | -14% | -1% | -97% |
| Other candidates (not alerted) | Hold 24h | 235 | -11% | -12% | -100% |
| Other candidates (not alerted) | Stop at -30% | 235 | -14% | -5% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 235 | -9% | -7% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 235 | -13% | -3% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 219 | 85 | 199 | -7% | -9% | 44% |
| GeckoTerminal trending only | 256 | 108 | 221 | -12% | -16% | 29% |
| Found by both | 3 | 2 | 3 | -39% | -37% | 33% |

## Safety check coverage
Of 219 high-scoring tokens checked: 197 passed, 13 failed, 9 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
