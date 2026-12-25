# Screener results
_Updated 2026-12-25 11:30 UTC. 350 candidates logged, 138 alerted (73 distinct coins, 65 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 115 | 35 | 30% | -$85.68 | -$0.75 | +$15.00 | -$5.16 | 18 |
| Alerted, first alert per coin only | 61 | 15 | 25% | -$66.05 | -$1.08 | +$15.00 | -$5.16 | 7 |
| Other candidates (not alerted) | 185 | 62 | 34% | -$62.17 | -$0.34 | +$15.00 | -$10.00 | 19 |

Check against the old sell point (+$10): on the 300 trades that are closed under both rules, the current rule made -$147.85 and the old one -$93.99.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-25 11:20 | SKYNET | not alerted | stop | 12.1h | -$3.02 |
| 2026-12-25 10:50 | 中文币 | not alerted | time | 24.0h | +$1.27 |
| 2026-12-25 10:25 | KEKIUS | not alerted | stop | 5.5h | -$3.19 |
| 2026-12-25 10:15 | Pepemas | failed safety | stop | 2.0h | -$3.24 |
| 2026-12-25 09:30 | RIZOMAS | not alerted | target | 3.3h | +$15.00 |
| 2026-12-25 09:20 | SKYNET | repeat alert | stop | 9.8h | -$3.02 |
| 2026-12-25 09:15 | TWO | not alerted | time | 24.0h | -$1.45 |
| 2026-12-25 09:15 | LAURA | not alerted | time | 24.0h | +$0.03 |
| 2026-12-25 08:40 | DOUGH | alerted | stop | 11.2h | -$3.14 |
| 2026-12-25 08:30 | GRIFFAIN | repeat alert | time | 24.0h | +$0.38 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 138 | -0% (136) | -2% (133) | -9% (114) | 35% | 8 |
| Alerted, first alert per coin only | 73 | -0% (71) | -4% (71) | -13% (62) | 31% | 8 |
| Failed safety (not alerted) | 10 | +2% (10) | +6% (9) | -80% (7) | 43% | 3 |
| Other candidates (not alerted) | 202 | -0% (197) | -4% (197) | -10% (176) | 39% | 22 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 87 | +0% (86) | -7% (86) | -16% (75) | 36% | 13 |
| Score 40-60 | 106 | -0% (103) | -0% (102) | -7% (92) | 41% | 9 |
| Score 60+ | 157 | -0% (154) | -2% (151) | -9% (130) | 36% | 11 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 109 | +13% | -19% | 14% | 4% | 33% | 12% |
| Alerted, first alert per coin only | 57 | +16% | -21% | 21% | 5% | 46% | 23% |
| Other candidates (not alerted) | 168 | +22% | -25% | 27% | 14% | 40% | 26% |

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
| Other candidates (not alerted) | Hold 24h | 168 | -11% | -8% | -100% |
| Other candidates (not alerted) | Stop at -30% | 168 | -15% | -3% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 168 | -7% | -3% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 168 | -13% | -2% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 180 | 68 | 167 | -9% | -9% | 43% |
| GeckoTerminal trending only | 169 | 69 | 130 | -11% | -11% | 32% |
| Found by both | 1 | 1 | 0 | - | - | - |

## Safety check coverage
Of 157 high-scoring tokens checked: 139 passed, 10 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
