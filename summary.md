# Screener results
_Updated 2026-12-24 18:35 UTC. 318 candidates logged, 123 alerted (65 distinct coins, 58 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 100 | 31 | 31% | -$73.01 | -$0.73 | +$15.00 | -$5.16 | 18 |
| Alerted, first alert per coin only | 53 | 14 | 26% | -$54.28 | -$1.02 | +$15.00 | -$5.16 | 7 |
| Other candidates (not alerted) | 157 | 46 | 29% | -$79.53 | -$0.51 | +$15.00 | -$10.00 | 30 |

Check against the old sell point (+$10): on the 257 trades that are closed under both rules, the current rule made -$152.54 and the old one -$120.16.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-24 18:35 | wojak | repeat alert | stop | 22.1h | -$3.01 |
| 2026-12-24 18:30 | REPPO | alerted | time | 24.0h | -$1.63 |
| 2026-12-24 18:00 | SOLC | repeat alert | stop | 10.0h | -$3.14 |
| 2026-12-24 17:40 | CLANKER | repeat alert | stop | 3.9h | -$3.18 |
| 2026-12-24 17:30 | GUAC | not alerted | time | 24.0h | +$1.53 |
| 2026-12-24 16:35 | KM | not alerted | target | 13.3h | +$15.00 |
| 2026-12-24 16:15 | CLAUDIA | repeat alert | time | 24.0h | -$1.36 |
| 2026-12-24 16:00 | CLAUDIA | not alerted | time | 24.0h | -$1.20 |
| 2026-12-24 11:30 | Qavvi | not alerted | stop | 4.8h | -$3.11 |
| 2026-12-24 10:55 | SENTRY | not alerted | time | 24.0h | +$6.01 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 123 | -0% (120) | -3% (116) | -9% (99) | 35% | 7 |
| Alerted, first alert per coin only | 65 | -0% (62) | -4% (63) | -15% (56) | 30% | 7 |
| Failed safety (not alerted) | 8 | +4% (8) | +6% (7) | -90% (6) | 33% | 3 |
| Other candidates (not alerted) | 187 | -0% (177) | -4% (177) | -13% (152) | 35% | 21 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 79 | -0% (77) | -7% (76) | -19% (63) | 27% | 13 |
| Score 40-60 | 99 | -0% (92) | -0% (92) | -7% (81) | 41% | 8 |
| Score 60+ | 140 | -0% (136) | -3% (132) | -10% (113) | 35% | 10 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 94 | +13% | -19% | 14% | 4% | 32% | 13% |
| Alerted, first alert per coin only | 51 | +16% | -25% | 22% | 6% | 47% | 24% |
| Other candidates (not alerted) | 144 | +22% | -26% | 27% | 13% | 42% | 28% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 94 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 94 | -11% | -6% | -52% |
| Alerted (passed safety) | Take profit at +100% | 94 | -9% | -9% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 94 | -10% | -4% | -52% |
| Alerted, first alert per coin only | Hold 24h | 51 | -15% | -19% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 51 | -16% | -9% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 51 | -15% | -16% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 51 | -16% | -5% | -52% |
| Other candidates (not alerted) | Hold 24h | 144 | -13% | -13% | -100% |
| Other candidates (not alerted) | Stop at -30% | 144 | -17% | -8% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 144 | -10% | -6% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 144 | -16% | -4% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 175 | 67 | 155 | -10% | -12% | 39% |
| GeckoTerminal trending only | 143 | 56 | 102 | -14% | -15% | 28% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 140 high-scoring tokens checked: 124 passed, 8 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
