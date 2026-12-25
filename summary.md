# Screener results
_Updated 2026-12-25 06:35 UTC. 343 candidates logged, 135 alerted (72 distinct coins, 63 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 111 | 33 | 30% | -$85.62 | -$0.77 | +$15.00 | -$5.16 | 19 |
| Alerted, first alert per coin only | 60 | 15 | 25% | -$62.91 | -$1.05 | +$15.00 | -$5.16 | 7 |
| Other candidates (not alerted) | 175 | 56 | 32% | -$68.88 | -$0.39 | +$15.00 | -$10.00 | 25 |

Check against the old sell point (+$10): on the 286 trades that are closed under both rules, the current rule made -$154.51 and the old one -$95.65.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-25 06:00 | Ultron | not alerted | stop | 1.0h | -$3.26 |
| 2026-12-25 05:50 | MOOVEON | not alerted | stop | 12.2h | -$3.17 |
| 2026-12-25 05:38 | SKYAI | repeat alert | stop | 23.4h | -$3.24 |
| 2026-12-25 05:30 | KEKIMAS | alerted | stop | 2.7h | -$3.02 |
| 2026-12-25 05:15 | AZL | not alerted | time | 24.0h | +$5.56 |
| 2026-12-25 04:15 | Qavvi | alerted | stop | 6.0h | -$3.01 |
| 2026-12-25 03:45 | SKYNET | alerted | stop | 3.5h | -$3.35 |
| 2026-12-25 03:15 | Jesus | not alerted | time | 24.0h | +$1.00 |
| 2026-12-25 02:45 | SKYAI | not alerted | time | 24.0h | +$0.78 |
| 2026-12-25 02:05 | INKCELS | not alerted | time | 24.0h | +$1.63 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 135 | -0% (131) | -3% (130) | -9% (110) | 35% | 7 |
| Alerted, first alert per coin only | 72 | -0% (69) | -5% (68) | -12% (61) | 31% | 7 |
| Failed safety (not alerted) | 9 | +2% (9) | +6% (9) | -80% (7) | 43% | 3 |
| Other candidates (not alerted) | 199 | -0% (192) | -4% (195) | -10% (164) | 38% | 21 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 86 | +0% (85) | -7% (84) | -17% (70) | 33% | 13 |
| Score 40-60 | 104 | -0% (99) | -0% (102) | -6% (85) | 42% | 8 |
| Score 60+ | 153 | -0% (148) | -3% (148) | -9% (126) | 36% | 10 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 105 | +14% | -19% | 13% | 4% | 32% | 11% |
| Alerted, first alert per coin only | 56 | +17% | -21% | 21% | 5% | 45% | 21% |
| Other candidates (not alerted) | 156 | +22% | -25% | 28% | 13% | 40% | 26% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 105 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 105 | -10% | -6% | -52% |
| Alerted (passed safety) | Take profit at +100% | 105 | -9% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 105 | -10% | -5% | -52% |
| Alerted, first alert per coin only | Hold 24h | 56 | -12% | -17% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 56 | -16% | -9% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 56 | -12% | -14% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 56 | -14% | -5% | -52% |
| Other candidates (not alerted) | Hold 24h | 156 | -11% | -9% | -100% |
| Other candidates (not alerted) | Stop at -30% | 156 | -16% | -4% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 156 | -8% | -3% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 156 | -14% | -2% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 180 | 68 | 162 | -9% | -11% | 41% |
| GeckoTerminal trending only | 163 | 67 | 119 | -11% | -10% | 31% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 153 high-scoring tokens checked: 136 passed, 9 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
