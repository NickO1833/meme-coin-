# Screener results
_Updated 2026-12-25 08:35 UTC. 349 candidates logged, 137 alerted (72 distinct coins, 65 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 113 | 35 | 31% | -$79.52 | -$0.70 | +$15.00 | -$5.16 | 19 |
| Alerted, first alert per coin only | 60 | 15 | 25% | -$62.91 | -$1.05 | +$15.00 | -$5.16 | 7 |
| Other candidates (not alerted) | 178 | 59 | 33% | -$67.58 | -$0.38 | +$15.00 | -$10.00 | 26 |

Check against the old sell point (+$10): on the 291 trades that are closed under both rules, the current rule made -$147.10 and the old one -$88.24.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-25 08:30 | GRIFFAIN | repeat alert | time | 24.0h | +$0.38 |
| 2026-12-25 08:15 | GPRO | not alerted | time | 24.0h | +$0.62 |
| 2026-12-25 07:45 | ZOGE | repeat alert | time | 24.0h | +$5.72 |
| 2026-12-25 07:45 | GRIFFAIN | not alerted | time | 24.0h | +$0.30 |
| 2026-12-25 06:55 | TULSA | not alerted | time | 24.0h | +$0.38 |
| 2026-12-25 06:00 | Ultron | not alerted | stop | 1.0h | -$3.26 |
| 2026-12-25 05:50 | MOOVEON | not alerted | stop | 12.2h | -$3.17 |
| 2026-12-25 05:38 | SKYAI | repeat alert | stop | 23.4h | -$3.24 |
| 2026-12-25 05:30 | KEKIMAS | alerted | stop | 2.7h | -$3.02 |
| 2026-12-25 05:15 | AZL | not alerted | time | 24.0h | +$5.56 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 137 | -0% (134) | -3% (131) | -9% (114) | 35% | 8 |
| Alerted, first alert per coin only | 72 | -0% (70) | -4% (69) | -13% (62) | 31% | 8 |
| Failed safety (not alerted) | 10 | +2% (9) | +6% (9) | -80% (7) | 43% | 3 |
| Other candidates (not alerted) | 202 | -0% (194) | -4% (195) | -10% (172) | 39% | 22 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 87 | +0% (85) | -7% (84) | -16% (72) | 35% | 13 |
| Score 40-60 | 106 | -0% (101) | -0% (102) | -6% (91) | 42% | 9 |
| Score 60+ | 156 | -0% (151) | -3% (149) | -9% (130) | 36% | 11 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 109 | +13% | -19% | 14% | 4% | 33% | 12% |
| Alerted, first alert per coin only | 57 | +16% | -21% | 21% | 5% | 46% | 23% |
| Other candidates (not alerted) | 164 | +22% | -25% | 28% | 14% | 41% | 26% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 109 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 109 | -10% | -6% | -52% |
| Alerted (passed safety) | Take profit at +100% | 109 | -9% | -9% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 109 | -10% | -5% | -52% |
| Alerted, first alert per coin only | Hold 24h | 57 | -12% | -18% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 57 | -16% | -10% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 57 | -12% | -15% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 57 | -15% | -6% | -52% |
| Other candidates (not alerted) | Hold 24h | 164 | -11% | -8% | -100% |
| Other candidates (not alerted) | Stop at -30% | 164 | -16% | -3% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 164 | -7% | -3% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 164 | -13% | -1% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 180 | 68 | 165 | -9% | -9% | 42% |
| GeckoTerminal trending only | 168 | 68 | 128 | -11% | -11% | 31% |
| Found by both | 1 | 1 | 0 | - | - | - |

## Safety check coverage
Of 156 high-scoring tokens checked: 138 passed, 10 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
