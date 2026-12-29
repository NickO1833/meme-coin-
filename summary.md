# Screener results
_Updated 2026-12-29 19:15 UTC. 548 candidates logged, 223 alerted (112 distinct coins, 111 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 203 | 61 | 30% | -$132.17 | -$0.65 | +$15.00 | -$9.72 | 15 |
| Alerted, first alert per coin only | 100 | 26 | 26% | -$60.22 | -$0.60 | +$15.00 | -$9.72 | 7 |
| Other candidates (not alerted) | 300 | 93 | 31% | -$208.06 | -$0.69 | +$15.00 | -$10.00 | 17 |

Check against the old sell point (+$10): on the 503 trades that are closed under both rules, the current rule made -$340.24 and the old one -$243.10.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-29 18:30 | PEPEX | failed safety | stop | 17.0h | -$3.35 |
| 2026-12-29 17:55 | Opium | not alerted | stop | 0.2h | -$3.74 |
| 2026-12-29 17:30 | pippin | repeat alert | time | 24.0h | -$0.36 |
| 2026-12-29 17:30 | Ban | failed safety | time | 24.0h | +$1.93 |
| 2026-12-29 17:30 | TAPP | not alerted | stop | 23.7h | -$3.07 |
| 2026-12-29 17:00 | baton | alerted | time | 24.0h | +$2.46 |
| 2026-12-29 16:50 | MOLLOP | not alerted | stop | 0.3h | -$3.32 |
| 2026-12-29 16:45 | SOLC | not alerted | time | 24.0h | +$2.58 |
| 2026-12-29 16:25 | WW3 | alerted | stop | 2.2h | -$3.12 |
| 2026-12-29 16:20 | OBLIT | not alerted | stop | 10.1h | -$3.04 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 320 | -$0.67 | - | - | - |
| Skip coins under 2 days old | 229 | -$0.41 | 91 | -$1.32 | 4% |
| Skip coins already up 100%+ the day before | 225 | -$0.45 | 95 | -$1.18 | 8% |
| Skip both kinds | 206 | -$0.40 | 114 | -$1.15 | 6% |

Trades counted so far: 320. Newer ones still in their first day, not counted yet: 45. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 223 | -1% (221) | -3% (218) | -9% (204) | 32% | 23 |
| Alerted, first alert per coin only | 112 | -0% (110) | -4% (110) | -15% (102) | 29% | 21 |
| Failed safety (not alerted) | 16 | +2% (16) | +7% (16) | -4% (14) | 50% | 4 |
| Other candidates (not alerted) | 309 | -1% (304) | -5% (301) | -11% (285) | 34% | 36 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 139 | -1% (138) | -7% (135) | -19% (130) | 32% | 22 |
| Score 40-60 | 157 | -1% (154) | -1% (154) | -8% (144) | 36% | 13 |
| Score 60+ | 252 | -1% (249) | -2% (246) | -10% (229) | 34% | 28 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 199 | +13% | -19% | 17% | 7% | 39% | 16% |
| Alerted, first alert per coin only | 97 | +19% | -32% | 28% | 12% | 52% | 28% |
| Other candidates (not alerted) | 277 | +19% | -25% | 22% | 10% | 43% | 29% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 199 | -9% | -14% | -100% |
| Alerted (passed safety) | Stop at -30% | 199 | -11% | -9% | -97% |
| Alerted (passed safety) | Take profit at +100% | 199 | -8% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 199 | -9% | -4% | -97% |
| Alerted, first alert per coin only | Hold 24h | 97 | -15% | -21% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 97 | -30% | -11% | -97% |
| Alerted, first alert per coin only | Take profit at +100% | 97 | -12% | -9% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 97 | -15% | -1% | -97% |
| Other candidates (not alerted) | Hold 24h | 277 | -11% | -14% | -100% |
| Other candidates (not alerted) | Stop at -30% | 277 | -16% | -7% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 277 | -10% | -10% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 277 | -14% | -5% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 238 | 93 | 225 | -7% | -10% | 42% |
| GeckoTerminal trending only | 306 | 128 | 275 | -12% | -18% | 28% |
| Found by both | 4 | 2 | 3 | -39% | -37% | 33% |

## Safety check coverage
Of 252 high-scoring tokens checked: 225 passed, 16 failed, 11 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
