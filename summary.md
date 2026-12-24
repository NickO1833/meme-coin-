# Screener results
_Updated 2026-12-24 00:15 UTC. 273 candidates logged, 107 alerted (60 distinct coins, 47 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 88 | 29 | 33% | -$57.22 | -$0.65 | +$15.00 | -$5.16 | 14 |
| Alerted, first alert per coin only | 48 | 12 | 25% | -$52.81 | -$1.10 | +$15.00 | -$5.16 | 7 |
| Other candidates (not alerted) | 143 | 42 | 29% | -$88.45 | -$0.62 | +$15.00 | -$10.00 | 15 |

Check against the old sell point (+$10): on the 231 trades that are closed under both rules, the current rule made -$145.67 and the old one -$107.27.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-23 23:45 | CBUCKS | repeat alert | time | 24.0h | +$1.06 |
| 2026-12-23 23:20 | SKYAI | repeat alert | stop | 20.8h | -$3.16 |
| 2026-12-23 23:00 | USELESS | repeat alert | time | 24.0h | -$0.21 |
| 2026-12-23 22:55 | ZOGE | repeat alert | time | 24.0h | -$0.14 |
| 2026-12-23 22:50 | Fapcoin | not alerted | time | 24.0h | -$0.72 |
| 2026-12-23 22:50 | FLOKIMAS | failed safety | target | 8.3h | +$15.00 |
| 2026-12-23 22:45 | USELESS | not alerted | time | 24.0h | +$0.05 |
| 2026-12-23 22:40 | ODALL | repeat alert | stop | 1.0h | -$3.03 |
| 2026-12-23 22:35 | CLANKER | not alerted | stop | 1.6h | -$4.32 |
| 2026-12-23 21:45 | testicle | not alerted | time | 24.0h | -$1.83 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 107 | -0% (104) | -2% (98) | -7% (85) | 39% | 6 |
| Alerted, first alert per coin only | 60 | -0% (58) | -3% (55) | -14% (47) | 32% | 6 |
| Failed safety (not alerted) | 7 | +6% (7) | +12% (6) | -80% (5) | 40% | 2 |
| Other candidates (not alerted) | 159 | -0% (152) | -5% (152) | -11% (133) | 35% | 19 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 65 | -1% (64) | -8% (63) | -18% (53) | 26% | 11 |
| Score 40-60 | 85 | -0% (81) | -0% (81) | -6% (72) | 42% | 8 |
| Score 60+ | 123 | -0% (118) | -2% (112) | -8% (98) | 39% | 8 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 80 | +13% | -18% | 12% | 4% | 29% | 11% |
| Alerted, first alert per coin only | 42 | +17% | -21% | 19% | 5% | 43% | 21% |
| Other candidates (not alerted) | 125 | +21% | -25% | 25% | 10% | 39% | 26% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 80 | -6% | -8% | -100% |
| Alerted (passed safety) | Stop at -30% | 80 | -8% | -4% | -52% |
| Alerted (passed safety) | Take profit at +100% | 80 | -6% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 80 | -8% | -3% | -52% |
| Alerted, first alert per coin only | Hold 24h | 42 | -13% | -18% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 42 | -14% | -8% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 42 | -13% | -16% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 42 | -14% | -6% | -52% |
| Other candidates (not alerted) | Hold 24h | 125 | -12% | -14% | -100% |
| Other candidates (not alerted) | Stop at -30% | 125 | -15% | -8% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 125 | -10% | -8% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 125 | -14% | -5% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 160 | 62 | 143 | -9% | -10% | 41% |
| GeckoTerminal trending only | 113 | 45 | 80 | -12% | -17% | 29% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 123 high-scoring tokens checked: 108 passed, 7 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
