# Screener results
_Updated 2027-01-01 22:57 UTC. 675 candidates logged, 278 alerted (130 distinct coins, 148 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 260 | 83 | 32% | -$112.96 | -$0.43 | +$15.00 | -$9.82 | 13 |
| Alerted, first alert per coin only | 121 | 34 | 28% | -$28.47 | -$0.24 | +$15.00 | -$9.82 | 4 |
| Other candidates (not alerted) | 378 | 117 | 31% | -$244.18 | -$0.65 | +$15.00 | -$10.00 | 11 |

Check against the old sell point (+$10): on the 638 trades that are closed under both rules, the current rule made -$357.14 and the old one -$267.57.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2027-01-01 22:50 | CBUCKS | not alerted | time | 24.0h | +$0.21 |
| 2027-01-01 22:10 | ZOGE | not alerted | time | 24.0h | -$1.95 |
| 2027-01-01 21:57 | SOLC | repeat alert | stop | 3.7h | -$3.12 |
| 2027-01-01 21:45 | SF | not alerted | stop | 9.2h | -$3.27 |
| 2027-01-01 21:35 | MARGARET | not alerted | stop | 3.3h | -$3.71 |
| 2027-01-01 21:25 | $LEANBOY | not alerted | stop | 3.7h | -$3.06 |
| 2027-01-01 20:25 | LUNARIANS | not alerted | time | 24.0h | +$0.97 |
| 2027-01-01 20:20 | faucet | not alerted | stop | 10.1h | -$3.68 |
| 2027-01-01 20:05 | three | not alerted | time | 24.0h | -$2.64 |
| 2027-01-01 20:05 | GG | not alerted | stop | 3.2h | -$3.08 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 453 | -$0.70 | - | - | - |
| Skip coins under 2 days old | 329 | -$0.40 | 124 | -$1.50 | 0% |
| Skip coins already up 100%+ the day before | 331 | -$0.47 | 122 | -$1.30 | 2% |
| Skip both kinds | 302 | -$0.38 | 151 | -$1.34 | 1% |

Trades counted so far: 453. Newer ones still in their first day, not counted yet: 39. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 278 | -1% (276) | -3% (276) | -9% (259) | 33% | 26 |
| Alerted, first alert per coin only | 130 | -0% (128) | -4% (130) | -16% (123) | 28% | 24 |
| Failed safety (not alerted) | 17 | +2% (17) | +7% (17) | -4% (17) | 47% | 5 |
| Other candidates (not alerted) | 380 | -1% (375) | -4% (378) | -11% (360) | 33% | 43 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 170 | -1% (169) | -7% (168) | -17% (161) | 32% | 27 |
| Score 40-60 | 197 | -1% (194) | -2% (197) | -8% (186) | 34% | 15 |
| Score 60+ | 308 | -1% (305) | -2% (306) | -9% (289) | 34% | 32 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 254 | +12% | -18% | 16% | 6% | 37% | 15% |
| Alerted, first alert per coin only | 118 | +16% | -32% | 26% | 13% | 51% | 28% |
| Other candidates (not alerted) | 352 | +18% | -25% | 22% | 9% | 42% | 28% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 254 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 254 | -11% | -6% | -98% |
| Alerted (passed safety) | Take profit at +100% | 254 | -8% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 254 | -9% | -4% | -98% |
| Alerted, first alert per coin only | Hold 24h | 118 | -16% | -15% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 118 | -30% | -6% | -98% |
| Alerted, first alert per coin only | Take profit at +100% | 118 | -12% | -10% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 118 | -16% | -2% | -98% |
| Other candidates (not alerted) | Hold 24h | 352 | -11% | -12% | -100% |
| Other candidates (not alerted) | Stop at -30% | 352 | -15% | -6% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 352 | -10% | -11% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 352 | -14% | -6% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 282 | 111 | 277 | -7% | -12% | 39% |
| GeckoTerminal trending only | 387 | 165 | 353 | -12% | -12% | 29% |
| Found by both | 6 | 2 | 6 | -27% | -32% | 17% |

## Safety check coverage
Of 308 high-scoring tokens checked: 280 passed, 17 failed, 11 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
