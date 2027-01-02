# Screener results
_Updated 2027-01-02 07:15 UTC. 687 candidates logged, 283 alerted (132 distinct coins, 151 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 269 | 85 | 32% | -$122.04 | -$0.45 | +$15.00 | -$9.82 | 9 |
| Alerted, first alert per coin only | 124 | 36 | 29% | -$31.02 | -$0.25 | +$15.00 | -$9.82 | 3 |
| Other candidates (not alerted) | 388 | 119 | 31% | -$254.62 | -$0.66 | +$15.00 | -$10.00 | 8 |

Check against the old sell point (+$10): on the 657 trades that are closed under both rules, the current rule made -$376.67 and the old one -$287.09.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2027-01-02 06:30 | CLAUDIA | repeat alert | time | 24.0h | -$0.40 |
| 2027-01-02 05:45 | TROLL | repeat alert | time | 24.0h | -$0.51 |
| 2027-01-02 05:31 | TROLL | not alerted | time | 24.0h | -$0.52 |
| 2027-01-02 05:30 | AINN | not alerted | time | 24.0h | +$5.49 |
| 2027-01-02 05:00 | POPCAT | not alerted | time | 24.0h | +$1.27 |
| 2027-01-02 04:45 | USELESS | repeat alert | time | 24.0h | -$0.42 |
| 2027-01-02 04:35 | DIABLO | not alerted | stop | 0.8h | -$3.03 |
| 2027-01-02 03:30 | USELESS | not alerted | time | 24.0h | -$0.29 |
| 2027-01-02 02:30 | Punch | repeat alert | time | 24.0h | -$0.91 |
| 2027-01-02 01:45 | Punch | not alerted | time | 24.0h | -$0.70 |

## Side-by-side tests: would a stricter rule lose less?
The same paper trade as above, but each rule skips the coins it would not have bought. Only coins logged since 2026-12-22 09:10 UTC count, because these rules were found by looking at earlier data and the earlier coins would flatter them. A coin counts once it has had its full 24 hours: trades that hit a stop or a target close early while slow ones are still running, so counting trades as they close would skew the early numbers. Phone alerts are not changed by any of this.

| Rule | Bought: trades | Bought: avg per trade | Skipped: trades | Skipped: avg per trade | Chance the gap is luck |
|---|---|---|---|---|---|
| Buy everything (what the bot does) | 471 | -$0.59 | - | - | - |
| Skip coins under 2 days old | 345 | -$0.35 | 126 | -$1.24 | 2% |
| Skip coins already up 100%+ the day before | 346 | -$0.47 | 125 | -$0.91 | 15% |
| Skip both kinds | 317 | -$0.38 | 154 | -$1.02 | 6% |

Trades counted so far: 471. Newer ones still in their first day, not counted yet: 33. A rule is working if its 'Bought' column loses less than its 'Skipped' column and the luck number is small (under about 5%). Three rules are tried at once, so one small number on its own can still be luck, and with fewer than about 50 trades on a side any gap is a hint, not a result. Even a rule that works only makes money if its 'Bought' column is above $0.00.
Holder numbers (top-holder share, insider share, creator share, locked liquidity) are also being logged in candidates_log.csv for coins that reach the safety check. We will look at them once there are enough.

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 283 | -1% (280) | -3% (281) | -9% (268) | 33% | 26 |
| Alerted, first alert per coin only | 132 | -0% (130) | -3% (131) | -15% (126) | 29% | 24 |
| Failed safety (not alerted) | 17 | +2% (17) | +7% (17) | -4% (17) | 47% | 5 |
| Other candidates (not alerted) | 387 | -1% (382) | -4% (381) | -11% (369) | 33% | 43 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 174 | -1% (173) | -7% (171) | -17% (163) | 33% | 27 |
| Score 40-60 | 200 | -1% (197) | -2% (197) | -7% (193) | 34% | 15 |
| Score 60+ | 313 | -1% (309) | -2% (311) | -9% (298) | 34% | 32 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 263 | +12% | -17% | 16% | 6% | 36% | 15% |
| Alerted, first alert per coin only | 121 | +16% | -27% | 26% | 13% | 50% | 27% |
| Other candidates (not alerted) | 361 | +19% | -25% | 22% | 9% | 41% | 28% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 263 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 263 | -10% | -6% | -98% |
| Alerted (passed safety) | Take profit at +100% | 263 | -7% | -7% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 263 | -9% | -4% | -98% |
| Alerted, first alert per coin only | Hold 24h | 121 | -15% | -15% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 121 | -26% | -5% | -98% |
| Alerted, first alert per coin only | Take profit at +100% | 121 | -12% | -9% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 121 | -15% | -1% | -98% |
| Other candidates (not alerted) | Hold 24h | 361 | -11% | -12% | -100% |
| Other candidates (not alerted) | Stop at -30% | 361 | -15% | -5% | -99% |
| Other candidates (not alerted) | Take profit at +100% | 361 | -9% | -11% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 361 | -14% | -6% | -99% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 288 | 113 | 280 | -7% | -12% | 39% |
| GeckoTerminal trending only | 393 | 168 | 368 | -11% | -11% | 29% |
| Found by both | 6 | 2 | 6 | -27% | -32% | 17% |

## Safety check coverage
Of 313 high-scoring tokens checked: 285 passed, 17 failed, 11 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
