# Screener results
_Updated 2026-12-23 15:56 UTC. 252 candidates logged, 97 alerted (55 distinct coins, 42 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 71 | 24 | 34% | -$50.55 | -$0.71 | +$15.00 | -$5.16 | 21 |
| Alerted, first alert per coin only | 40 | 10 | 25% | -$49.20 | -$1.23 | +$15.00 | -$5.16 | 10 |
| Other candidates (not alerted) | 126 | 34 | 27% | -$101.57 | -$0.81 | +$15.00 | -$10.00 | 21 |

Check against the old sell point (+$10): on the 197 trades that are closed under both rules, the current rule made -$152.13 and the old one -$134.94.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-23 14:15 | FA | not alerted | time | 24.0h | +$0.78 |
| 2026-12-23 14:00 | AgenC | repeat alert | time | 24.0h | -$0.86 |
| 2026-12-23 13:15 | CLAUDIA | not alerted | time | 24.0h | +$0.13 |
| 2026-12-23 13:10 | zANT | not alerted | stop | 4.4h | -$3.99 |
| 2026-12-23 13:05 | GRINCH | not alerted | stop | 1.3h | -$3.64 |
| 2026-12-23 12:40 | Qavvi | not alerted | target | 5.9h | +$15.00 |
| 2026-12-23 12:35 | PRECIOUS | not alerted | target | 7.2h | +$15.00 |
| 2026-12-23 12:35 | 20267 | not alerted | stop | 3.3h | -$3.29 |
| 2026-12-23 10:05 | TART | alerted | time | 24.0h | +$2.73 |
| 2026-12-23 09:30 | mihao | alerted | time | 24.0h | -$1.64 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 97 | -0% (94) | -2% (94) | -10% (75) | 37% | 6 |
| Alerted, first alert per coin only | 55 | +0% (52) | -3% (52) | -14% (44) | 30% | 6 |
| Failed safety (not alerted) | 6 | +7% (6) | +6% (5) | -80% (3) | 33% | 1 |
| Other candidates (not alerted) | 149 | -0% (143) | -6% (144) | -12% (117) | 34% | 17 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 62 | -1% (60) | -10% (58) | -17% (49) | 27% | 9 |
| Score 40-60 | 79 | -0% (76) | -0% (78) | -6% (60) | 40% | 8 |
| Score 60+ | 111 | -0% (107) | -2% (107) | -11% (86) | 37% | 7 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 70 | +13% | -21% | 11% | 4% | 33% | 13% |
| Alerted, first alert per coin only | 39 | +16% | -25% | 15% | 5% | 46% | 23% |
| Other candidates (not alerted) | 109 | +21% | -25% | 25% | 11% | 39% | 26% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 70 | -10% | -12% | -100% |
| Alerted (passed safety) | Stop at -30% | 70 | -11% | -7% | -52% |
| Alerted (passed safety) | Take profit at +100% | 70 | -10% | -11% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 70 | -11% | -6% | -52% |
| Alerted, first alert per coin only | Hold 24h | 39 | -14% | -22% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 39 | -15% | -12% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 39 | -14% | -21% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 39 | -15% | -10% | -52% |
| Other candidates (not alerted) | Hold 24h | 109 | -13% | -14% | -100% |
| Other candidates (not alerted) | Stop at -30% | 109 | -16% | -8% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 109 | -11% | -9% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 109 | -14% | -6% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 155 | 60 | 131 | -10% | -10% | 41% |
| GeckoTerminal trending only | 97 | 37 | 64 | -16% | -21% | 23% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 111 high-scoring tokens checked: 97 passed, 6 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
