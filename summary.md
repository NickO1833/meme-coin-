# Screener results
_Updated 2026-12-29 16:15 UTC. 541 candidates logged, 221 alerted (112 distinct coins, 109 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 199 | 60 | 30% | -$128.02 | -$0.64 | +$15.00 | -$9.72 | 17 |
| Alerted, first alert per coin only | 97 | 25 | 26% | -$56.42 | -$0.58 | +$15.00 | -$9.72 | 10 |
| Other candidates (not alerted) | 293 | 91 | 31% | -$196.05 | -$0.67 | +$15.00 | -$10.00 | 19 |

Check against the old sell point (+$10): on the 492 trades that are closed under both rules, the current rule made -$324.07 and the old one -$240.28.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-29 16:15 | pippin | not alerted | time | 24.0h | -$0.66 |
| 2026-12-29 15:30 | Punch | repeat alert | time | 24.0h | -$0.14 |
| 2026-12-29 14:00 | USELESS | repeat alert | time | 24.0h | -$0.57 |
| 2026-12-29 14:00 | Punch | not alerted | time | 24.0h | +$2.02 |
| 2026-12-29 13:45 | Max | not alerted | target | 10.7h | +$15.00 |
| 2026-12-29 12:45 | ELSA | not alerted | time | 24.0h | +$0.41 |
| 2026-12-29 12:30 | ZOGE | repeat alert | time | 24.0h | +$0.29 |
| 2026-12-29 10:25 | ZOGE | not alerted | time | 24.0h | +$0.17 |
| 2026-12-29 09:35 | SQUEEZE | not alerted | stop | 6.2h | -$3.14 |
| 2026-12-29 09:00 | $1 | repeat alert | time | 24.0h | +$0.29 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 312 | -$0.66 | - | - | - |
| Skip coins under 2 days old | 223 | -$0.42 | 89 | -$1.27 | 6% |
| Skip coins already up 100%+ the day before | 219 | -$0.46 | 93 | -$1.14 | 10% |
| Skip both kinds | 200 | -$0.41 | 112 | -$1.12 | 8% |

Trades counted so far: 312. Newer ones still in their first day, not counted yet: 46. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 221 | -1% (218) | -3% (217) | -10% (201) | 32% | 23 |
| Alerted, first alert per coin only | 112 | -0% (109) | -3% (109) | -15% (101) | 29% | 21 |
| Failed safety (not alerted) | 16 | +2% (16) | +7% (16) | -11% (13) | 46% | 4 |
| Other candidates (not alerted) | 304 | -1% (298) | -5% (300) | -11% (281) | 35% | 36 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 136 | -1% (135) | -7% (135) | -19% (128) | 32% | 22 |
| Score 40-60 | 155 | -1% (152) | -1% (154) | -7% (142) | 37% | 13 |
| Score 60+ | 250 | -1% (245) | -2% (244) | -10% (225) | 33% | 28 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 196 | +13% | -19% | 17% | 7% | 39% | 16% |
| Alerted, first alert per coin only | 96 | +19% | -33% | 28% | 12% | 52% | 28% |
| Other candidates (not alerted) | 273 | +19% | -25% | 22% | 11% | 42% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 196 | -9% | -14% | -100% |
| Alerted (passed safety) | Stop at -30% | 196 | -11% | -9% | -97% |
| Alerted (passed safety) | Take profit at +100% | 196 | -8% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 196 | -9% | -4% | -97% |
| Alerted, first alert per coin only | Hold 24h | 96 | -16% | -21% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 96 | -30% | -11% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 96 | -12% | -9% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 96 | -16% | -1% | -97% |
| Other candidates (not alerted) | Hold 24h | 273 | -11% | -14% | -100% |
| Other candidates (not alerted) | Stop at -30% | 273 | -15% | -7% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 273 | -9% | -10% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 273 | -13% | -5% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 236 | 92 | 224 | -7% | -10% | 42% |
| GeckoTerminal trending only | 301 | 127 | 268 | -13% | -18% | 27% |
| Found by both | 4 | 2 | 3 | -39% | -37% | 33% |

## Safety check coverage
Of 250 high-scoring tokens checked: 223 passed, 16 failed, 11 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
