# Screener results
_Updated 2026-12-25 17:44 UTC. 363 candidates logged, 145 alerted (78 distinct coins, 67 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 126 | 38 | 30% | -$94.27 | -$0.75 | +$15.00 | -$9.72 | 14 |
| Alerted, first alert per coin only | 67 | 17 | 25% | -$69.08 | -$1.03 | +$15.00 | -$9.72 | 6 |
| Other candidates (not alerted) | 197 | 68 | 35% | -$66.76 | -$0.34 | +$15.00 | -$10.00 | 13 |

Check against the old sell point (+$10): on the 323 trades that are closed under both rules, the current rule made -$161.03 and the old one -$117.16.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-25 17:10 | KEKIUS | not alerted | stop | 1.4h | -$9.72 |
| 2026-12-25 17:10 | KEKIUS | alerted | stop | 0.4h | -$9.72 |
| 2026-12-25 16:45 | testicle | repeat alert | time | 24.0h | +$0.18 |
| 2026-12-25 16:32 | GRINCHMAS | alerted | stop | 10.0h | -$3.28 |
| 2026-12-25 16:15 | CLAUDIA | not alerted | time | 24.0h | -$0.48 |
| 2026-12-25 16:10 | Jesus | repeat alert | stop | 22.7h | -$3.41 |
| 2026-12-25 15:25 | RIZOMAS | alerted | target | 5.2h | +$15.00 |
| 2026-12-25 15:15 | BIRB | failed safety | time | 24.0h | +$0.89 |
| 2026-12-25 14:45 | RATS | repeat alert | time | 24.0h | -$0.70 |
| 2026-12-25 14:34 | testicle | not alerted | time | 24.0h | +$0.69 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 145 | -0% (142) | -2% (139) | -9% (122) | 34% | 8 |
| Alerted, first alert per coin only | 78 | -0% (75) | -4% (74) | -13% (64) | 31% | 8 |
| Failed safety (not alerted) | 10 | +2% (10) | +3% (10) | -39% (8) | 50% | 3 |
| Other candidates (not alerted) | 208 | -0% (203) | -4% (202) | -10% (183) | 40% | 23 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 89 | +0% (88) | -7% (87) | -15% (78) | 38% | 13 |
| Score 40-60 | 110 | -0% (107) | -0% (106) | -7% (96) | 41% | 10 |
| Score 60+ | 164 | -0% (160) | -2% (158) | -9% (139) | 36% | 11 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 117 | +13% | -18% | 14% | 3% | 33% | 11% |
| Alerted, first alert per coin only | 59 | +16% | -21% | 22% | 5% | 46% | 22% |
| Other candidates (not alerted) | 175 | +22% | -24% | 28% | 13% | 40% | 26% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 117 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 117 | -10% | -7% | -52% |
| Alerted (passed safety) | Take profit at +100% | 117 | -9% | -9% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 117 | -10% | -5% | -52% |
| Alerted, first alert per coin only | Hold 24h | 59 | -12% | -18% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 59 | -16% | -10% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 59 | -12% | -15% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 59 | -15% | -6% | -52% |
| Other candidates (not alerted) | Hold 24h | 175 | -10% | -8% | -100% |
| Other candidates (not alerted) | Stop at -30% | 175 | -14% | -3% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 175 | -6% | -3% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 175 | -12% | -1% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 183 | 70 | 173 | -8% | -9% | 43% |
| GeckoTerminal trending only | 178 | 73 | 140 | -11% | -12% | 31% |
| Found by both | 2 | 2 | 0 | - | - | - |

## Safety check coverage
Of 164 high-scoring tokens checked: 146 passed, 10 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
