# Screener results
_Updated 2026-12-25 14:10 UTC. 354 candidates logged, 141 alerted (76 distinct coins, 65 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 120 | 36 | 30% | -$92.35 | -$0.77 | +$15.00 | -$5.16 | 16 |
| Alerted, first alert per coin only | 64 | 16 | 25% | -$71.08 | -$1.11 | +$15.00 | -$5.16 | 7 |
| Other candidates (not alerted) | 191 | 65 | 34% | -$56.49 | -$0.30 | +$15.00 | -$10.00 | 14 |

Check against the old sell point (+$10): on the 311 trades that are closed under both rules, the current rule made -$148.83 and the old one -$99.97.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-25 13:50 | GIRK | not alerted | time | 24.0h | +$5.38 |
| 2026-12-25 13:50 | Imagine | not alerted | stop | 19.8h | -$3.01 |
| 2026-12-25 13:45 | USELESS | repeat alert | time | 24.0h | -$0.43 |
| 2026-12-25 13:35 | FKFS | not alerted | stop | 0.7h | -$9.87 |
| 2026-12-25 13:12 | ZECT | alerted | stop | 1.7h | -$3.38 |
| 2026-12-25 12:50 | Ladder | not alerted | stop | 4.3h | -$4.02 |
| 2026-12-25 12:25 | Grinch | alerted | stop | 22.4h | -$3.02 |
| 2026-12-25 12:00 | TWO | repeat alert | time | 24.0h | -$1.20 |
| 2026-12-25 12:00 | PLAY | not alerted | time | 24.0h | +$2.21 |
| 2026-12-25 11:55 | ZECT | not alerted | target | 14.8h | +$15.00 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 141 | -0% (139) | -2% (137) | -9% (119) | 34% | 8 |
| Alerted, first alert per coin only | 76 | -0% (74) | -4% (72) | -13% (64) | 31% | 8 |
| Failed safety (not alerted) | 10 | +2% (10) | +6% (9) | -80% (7) | 43% | 3 |
| Other candidates (not alerted) | 203 | -0% (198) | -4% (199) | -10% (178) | 40% | 22 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 88 | +0% (87) | -7% (86) | -15% (76) | 37% | 13 |
| Score 40-60 | 106 | -0% (103) | -0% (104) | -6% (93) | 42% | 9 |
| Score 60+ | 160 | -0% (157) | -2% (155) | -9% (135) | 36% | 11 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 114 | +13% | -19% | 14% | 4% | 33% | 11% |
| Alerted, first alert per coin only | 59 | +16% | -21% | 22% | 5% | 46% | 22% |
| Other candidates (not alerted) | 170 | +22% | -24% | 28% | 14% | 40% | 26% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 114 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 114 | -11% | -7% | -52% |
| Alerted (passed safety) | Take profit at +100% | 114 | -9% | -9% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 114 | -10% | -5% | -52% |
| Alerted, first alert per coin only | Hold 24h | 59 | -12% | -18% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 59 | -16% | -10% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 59 | -12% | -15% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 59 | -15% | -6% | -52% |
| Other candidates (not alerted) | Hold 24h | 170 | -10% | -7% | -100% |
| Other candidates (not alerted) | Stop at -30% | 170 | -14% | -3% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 170 | -7% | -3% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 170 | -13% | -1% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 183 | 70 | 169 | -8% | -9% | 43% |
| GeckoTerminal trending only | 169 | 69 | 135 | -12% | -11% | 31% |
| Found by both | 2 | 2 | 0 | - | - | - |

## Safety check coverage
Of 160 high-scoring tokens checked: 142 passed, 10 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
