# Screener results
_Updated 2026-12-24 17:30 UTC. 311 candidates logged, 121 alerted (64 distinct coins, 57 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 96 | 31 | 32% | -$62.05 | -$0.65 | +$15.00 | -$5.16 | 20 |
| Alerted, first alert per coin only | 52 | 14 | 27% | -$52.65 | -$1.01 | +$15.00 | -$5.16 | 7 |
| Other candidates (not alerted) | 156 | 45 | 29% | -$81.06 | -$0.52 | +$15.00 | -$10.00 | 26 |

Check against the old sell point (+$10): on the 252 trades that are closed under both rules, the current rule made -$143.11 and the old one -$110.72.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-24 16:35 | KM | not alerted | target | 13.3h | +$15.00 |
| 2026-12-24 16:15 | CLAUDIA | repeat alert | time | 24.0h | -$1.36 |
| 2026-12-24 16:00 | CLAUDIA | not alerted | time | 24.0h | -$1.20 |
| 2026-12-24 11:30 | Qavvi | not alerted | stop | 4.8h | -$3.11 |
| 2026-12-24 10:55 | SENTRY | not alerted | time | 24.0h | +$6.01 |
| 2026-12-24 10:15 | SPC | not alerted | stop | 0.4h | -$3.46 |
| 2026-12-24 09:15 | TWO | repeat alert | time | 24.0h | -$0.88 |
| 2026-12-24 08:45 | OPTIMAS | alerted | stop | 0.2h | -$5.11 |
| 2026-12-24 08:25 | EQUI | not alerted | target | 1.6h | +$15.00 |
| 2026-12-24 08:15 | OPTIMAS | not alerted | stop | 1.5h | -$3.23 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 121 | -1% (118) | -3% (114) | -9% (98) | 36% | 7 |
| Alerted, first alert per coin only | 64 | -0% (62) | -4% (62) | -15% (55) | 31% | 7 |
| Failed safety (not alerted) | 8 | +4% (8) | +6% (7) | -90% (6) | 33% | 3 |
| Other candidates (not alerted) | 182 | -0% (177) | -5% (176) | -13% (150) | 34% | 21 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 78 | -0% (77) | -7% (75) | -20% (62) | 26% | 13 |
| Score 40-60 | 95 | -0% (92) | -0% (92) | -7% (80) | 40% | 8 |
| Score 60+ | 138 | -0% (134) | -3% (130) | -10% (112) | 36% | 10 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 93 | +14% | -19% | 14% | 4% | 32% | 13% |
| Alerted, first alert per coin only | 50 | +17% | -26% | 22% | 6% | 48% | 24% |
| Other candidates (not alerted) | 142 | +21% | -26% | 27% | 13% | 42% | 28% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 93 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 93 | -10% | -6% | -52% |
| Alerted (passed safety) | Take profit at +100% | 93 | -9% | -9% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 93 | -10% | -4% | -52% |
| Alerted, first alert per coin only | Hold 24h | 50 | -14% | -19% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 50 | -17% | -9% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 50 | -14% | -16% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 50 | -16% | -5% | -52% |
| Other candidates (not alerted) | Hold 24h | 142 | -14% | -13% | -100% |
| Other candidates (not alerted) | Stop at -30% | 142 | -17% | -8% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 142 | -11% | -6% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 142 | -16% | -4% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 171 | 65 | 155 | -10% | -12% | 39% |
| GeckoTerminal trending only | 140 | 56 | 99 | -14% | -16% | 27% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 138 high-scoring tokens checked: 122 passed, 8 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
