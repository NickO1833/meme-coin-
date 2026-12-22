# Screener results
_Updated 2026-12-22 17:58 UTC. 201 candidates logged, 77 alerted (45 distinct coins, 32 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 57 | 17 | 30% | -$60.09 | -$1.05 | +$15.00 | -$5.16 | 15 |
| Alerted, first alert per coin only | 34 | 7 | 21% | -$44.68 | -$1.31 | +$15.00 | -$5.16 | 6 |
| Other candidates (not alerted) | 95 | 24 | 25% | -$73.26 | -$0.77 | +$15.00 | -$5.91 | 21 |

Check against the old sell point (+$10): on the 152 trades that are closed under both rules, the current rule made -$133.35 and the old one -$121.77.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-22 17:50 | MEOWI | not alerted | target | 22.6h | +$15.00 |
| 2026-12-22 17:45 | INKU | not alerted | stop | 18.1h | -$4.02 |
| 2026-12-22 17:00 | testicle | not alerted | time | 24.0h | +$0.72 |
| 2026-12-22 16:40 | GOAT | repeat alert | stop | 6.0h | -$3.13 |
| 2026-12-22 16:35 | SPILLY | not alerted | stop | 0.7h | -$5.26 |
| 2026-12-22 16:15 | XDP | alerted | time | 24.0h | -$0.54 |
| 2026-12-22 16:05 | ODALL | repeat alert | stop | 17.2h | -$3.08 |
| 2026-12-22 15:50 | testicle | alerted | stop | 18.1h | -$3.04 |
| 2026-12-22 15:45 | Cheese | alerted | stop | 5.0h | -$3.02 |
| 2026-12-22 15:40 | LEWT | not alerted | time | 24.0h | +$2.87 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 77 | -0% (74) | -2% (74) | -11% (55) | 36% | 4 |
| Alerted, first alert per coin only | 45 | +0% (42) | -3% (44) | -13% (34) | 26% | 4 |
| Failed safety (not alerted) | 3 | +2% (3) | -9% (3) | -40% (2) | 50% | 1 |
| Other candidates (not alerted) | 121 | -1% (114) | -6% (113) | -13% (91) | 32% | 13 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 50 | -1% (49) | -8% (48) | -19% (35) | 23% | 7 |
| Score 40-60 | 63 | -0% (58) | +1% (58) | -6% (50) | 38% | 6 |
| Score 60+ | 88 | -0% (84) | -3% (84) | -11% (63) | 37% | 5 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 50 | +15% | -20% | 12% | 4% | 30% | 12% |
| Alerted, first alert per coin only | 29 | +16% | -19% | 17% | 7% | 41% | 21% |
| Other candidates (not alerted) | 83 | +21% | -25% | 27% | 11% | 37% | 27% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 50 | -11% | -12% | -100% |
| Alerted (passed safety) | Stop at -30% | 50 | -11% | -8% | -52% |
| Alerted (passed safety) | Take profit at +100% | 50 | -11% | -11% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 50 | -11% | -6% | -52% |
| Alerted, first alert per coin only | Hold 24h | 29 | -12% | -20% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 29 | -12% | -10% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 29 | -12% | -18% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 29 | -12% | -8% | -52% |
| Other candidates (not alerted) | Hold 24h | 83 | -14% | -14% | -100% |
| Other candidates (not alerted) | Stop at -30% | 83 | -16% | -8% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 83 | -12% | -10% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 83 | -14% | -7% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 134 | 51 | 114 | -9% | -7% | 42% |
| GeckoTerminal trending only | 67 | 26 | 34 | -18% | -38% | 6% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 88 high-scoring tokens checked: 77 passed, 3 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
