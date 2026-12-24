# Screener results
_Updated 2026-12-24 15:15 UTC. 307 candidates logged, 120 alerted (64 distinct coins, 56 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 95 | 31 | 33% | -$60.69 | -$0.64 | +$15.00 | -$5.16 | 20 |
| Alerted, first alert per coin only | 52 | 14 | 27% | -$52.65 | -$1.01 | +$15.00 | -$5.16 | 7 |
| Other candidates (not alerted) | 154 | 44 | 29% | -$94.86 | -$0.62 | +$15.00 | -$10.00 | 25 |

Check against the old sell point (+$10): on the 249 trades that are closed under both rules, the current rule made -$155.55 and the old one -$118.17.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-24 11:30 | Qavvi | not alerted | stop | 4.8h | -$3.11 |
| 2026-12-24 10:55 | SENTRY | not alerted | time | 24.0h | +$6.01 |
| 2026-12-24 10:15 | SPC | not alerted | stop | 0.4h | -$3.46 |
| 2026-12-24 09:15 | TWO | repeat alert | time | 24.0h | -$0.88 |
| 2026-12-24 08:45 | OPTIMAS | alerted | stop | 0.2h | -$5.11 |
| 2026-12-24 08:25 | EQUI | not alerted | target | 1.6h | +$15.00 |
| 2026-12-24 08:15 | OPTIMAS | not alerted | stop | 1.5h | -$3.23 |
| 2026-12-24 07:45 | SOLC | alerted | time | 24.0h | +$8.38 |
| 2026-12-24 07:15 | GRIFFAIN | repeat alert | time | 24.0h | -$1.00 |
| 2026-12-24 06:10 | AINK | not alerted | stop | 21.0h | -$3.02 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 120 | -1% (117) | -3% (114) | -9% (96) | 36% | 7 |
| Alerted, first alert per coin only | 64 | -0% (62) | -4% (62) | -14% (54) | 31% | 7 |
| Failed safety (not alerted) | 7 | +6% (7) | +6% (7) | -90% (6) | 33% | 3 |
| Other candidates (not alerted) | 180 | -0% (173) | -5% (172) | -13% (148) | 34% | 20 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 78 | -0% (75) | -7% (72) | -19% (61) | 26% | 12 |
| Score 40-60 | 93 | -0% (90) | -0% (91) | -7% (79) | 41% | 8 |
| Score 60+ | 136 | -1% (132) | -3% (130) | -10% (110) | 36% | 10 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 91 | +14% | -19% | 13% | 4% | 32% | 12% |
| Alerted, first alert per coin only | 49 | +16% | -25% | 20% | 6% | 47% | 22% |
| Other candidates (not alerted) | 140 | +21% | -26% | 26% | 14% | 42% | 28% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 91 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 91 | -10% | -5% | -52% |
| Alerted (passed safety) | Take profit at +100% | 91 | -9% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 91 | -9% | -3% | -52% |
| Alerted, first alert per coin only | Hold 24h | 49 | -14% | -18% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 49 | -16% | -8% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 49 | -14% | -15% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 49 | -15% | -4% | -52% |
| Other candidates (not alerted) | Hold 24h | 140 | -14% | -13% | -100% |
| Other candidates (not alerted) | Stop at -30% | 140 | -17% | -7% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 140 | -10% | -5% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 140 | -16% | -4% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 170 | 64 | 153 | -10% | -11% | 40% |
| GeckoTerminal trending only | 137 | 56 | 97 | -15% | -16% | 28% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 136 high-scoring tokens checked: 121 passed, 7 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
