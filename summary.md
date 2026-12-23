# Screener results
_Updated 2026-12-23 17:45 UTC. 255 candidates logged, 98 alerted (55 distinct coins, 43 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 76 | 25 | 33% | -$55.26 | -$0.73 | +$15.00 | -$5.16 | 17 |
| Alerted, first alert per coin only | 44 | 11 | 25% | -$53.51 | -$1.22 | +$15.00 | -$5.16 | 6 |
| Other candidates (not alerted) | 130 | 35 | 27% | -$104.59 | -$0.80 | +$15.00 | -$10.00 | 19 |

Check against the old sell point (+$10): on the 206 trades that are closed under both rules, the current rule made -$159.86 and the old one -$116.45.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-23 17:35 | Monkey | not alerted | stop | 7.3h | -$3.08 |
| 2026-12-23 17:30 | MEOWCIA | alerted | time | 24.0h | +$4.90 |
| 2026-12-23 17:20 | MEOWCIA | not alerted | time | 24.0h | +$6.60 |
| 2026-12-23 17:10 | BIBI | alerted | stop | 10.7h | -$3.06 |
| 2026-12-23 16:50 | Pilly | not alerted | stop | 13.1h | -$3.00 |
| 2026-12-23 16:30 | 67 | alerted | stop | 4.3h | -$3.01 |
| 2026-12-23 16:05 | ZSHIB | not alerted | stop | 5.9h | -$3.54 |
| 2026-12-23 16:00 | PRECIOUS | alerted | stop | 10.5h | -$3.14 |
| 2026-12-23 16:00 | CLAUDIA | repeat alert | time | 24.0h | -$0.40 |
| 2026-12-23 14:15 | FA | not alerted | time | 24.0h | +$0.78 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 98 | -0% (96) | -2% (94) | -9% (77) | 38% | 6 |
| Alerted, first alert per coin only | 55 | +0% (53) | -3% (52) | -14% (45) | 31% | 6 |
| Failed safety (not alerted) | 6 | +7% (6) | +6% (5) | -80% (3) | 33% | 1 |
| Other candidates (not alerted) | 151 | -0% (145) | -6% (147) | -12% (120) | 34% | 18 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 62 | -1% (61) | -10% (60) | -18% (50) | 26% | 10 |
| Score 40-60 | 81 | -0% (77) | -0% (79) | -6% (62) | 40% | 8 |
| Score 60+ | 112 | +0% (109) | -2% (107) | -10% (88) | 38% | 7 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 72 | +13% | -21% | 12% | 4% | 32% | 12% |
| Alerted, first alert per coin only | 40 | +17% | -23% | 18% | 5% | 45% | 22% |
| Other candidates (not alerted) | 112 | +21% | -25% | 27% | 12% | 40% | 27% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 72 | -9% | -11% | -100% |
| Alerted (passed safety) | Stop at -30% | 72 | -11% | -6% | -52% |
| Alerted (passed safety) | Take profit at +100% | 72 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 72 | -11% | -5% | -52% |
| Alerted, first alert per coin only | Hold 24h | 40 | -13% | -21% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 40 | -14% | -11% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 40 | -13% | -19% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 40 | -14% | -9% | -52% |
| Other candidates (not alerted) | Hold 24h | 112 | -13% | -14% | -100% |
| Other candidates (not alerted) | Stop at -30% | 112 | -16% | -8% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 112 | -10% | -8% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 112 | -14% | -5% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 155 | 60 | 134 | -10% | -10% | 42% |
| GeckoTerminal trending only | 100 | 38 | 66 | -16% | -21% | 23% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 112 high-scoring tokens checked: 98 passed, 6 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
