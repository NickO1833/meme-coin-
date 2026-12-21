# Screener results
_Updated 2026-12-21 21:35 UTC. 159 candidates logged, 57 alerted (35 distinct coins, 22 repeats)._

## Paper trades: $10 on every coin
Rule, fixed in advance: buy $10 of the coin at the price when it is logged. Sell it all at +100% (counted at exactly +100%), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 41 | 16 | 39% | -$30.68 | -$0.75 | +$10.00 | -$5.16 | 11 |
| Alerted, first alert per coin only | 25 | 8 | 32% | -$19.42 | -$0.78 | +$10.00 | -$5.16 | 5 |
| Other candidates (not alerted) | 71 | 19 | 27% | -$50.57 | -$0.71 | +$10.00 | -$5.91 | 23 |

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-21 21:00 | AgenC | alerted | stop | 18.0h | -$3.04 |
| 2026-12-21 20:45 | RATTLE | not alerted | time | 24.0h | -$1.16 |
| 2026-12-21 20:15 | TWO | alerted | time | 24.0h | -$0.59 |
| 2026-12-21 20:02 | USELESS | alerted | time | 24.0h | -$1.14 |
| 2026-12-21 20:02 | TWO | not alerted | time | 24.0h | -$0.85 |
| 2026-12-21 20:02 | O | not alerted | time | 24.0h | -$1.77 |
| 2026-12-21 20:02 | AgenC | not alerted | time | 24.0h | -$2.42 |
| 2026-12-21 20:02 | JOB | not alerted | time | 24.0h | -$0.19 |
| 2026-12-21 20:02 | jellyjelly | not alerted | time | 24.0h | +$0.01 |
| 2026-12-21 20:02 | Punch | not alerted | time | 24.0h | -$1.59 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 57 | +0% (55) | -1% (54) | -10% (43) | 42% | 3 |
| Alerted, first alert per coin only | 35 | +0% (33) | -2% (33) | -11% (27) | 33% | 3 |
| Failed safety (not alerted) | 2 | -14% (2) | -55% (2) | -40% (2) | 50% | 1 |
| Other candidates (not alerted) | 100 | -1% (93) | -6% (87) | -14% (72) | 35% | 9 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 42 | -3% (39) | -8% (33) | -16% (27) | 26% | 3 |
| Score 40-60 | 52 | -1% (49) | +1% (49) | -5% (40) | 42% | 6 |
| Score 60+ | 65 | -0% (62) | -2% (61) | -11% (50) | 40% | 4 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 38 | +18% | -20% | 16% | 5% | 32% | 11% |
| Alerted, first alert per coin only | 22 | +26% | -20% | 23% | 9% | 41% | 18% |
| Other candidates (not alerted) | 64 | +25% | -27% | 28% | 14% | 41% | 27% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 38 | -10% | -11% | -100% |
| Alerted (passed safety) | Stop at -30% | 38 | -11% | -7% | -46% |
| Alerted (passed safety) | Take profit at +100% | 38 | -10% | -9% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 38 | -11% | -5% | -46% |
| Alerted, first alert per coin only | Hold 24h | 22 | -11% | -16% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 22 | -11% | -7% | -46% |
| Alerted, first alert per coin only | Take profit at +100% | 22 | -11% | -13% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 22 | -11% | -4% | -46% |
| Other candidates (not alerted) | Hold 24h | 64 | -14% | -11% | -100% |
| Other candidates (not alerted) | Stop at -30% | 64 | -19% | -6% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 64 | -13% | -5% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 64 | -17% | -4% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 114 | 41 | 97 | -7% | -5% | 44% |
| GeckoTerminal trending only | 45 | 16 | 20 | -37% | -44% | 5% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 65 high-scoring tokens checked: 57 passed, 2 failed, 6 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
