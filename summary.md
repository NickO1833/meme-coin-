# Screener results
_Updated 2026-12-22 13:10 UTC. 190 candidates logged, 74 alerted (44 distinct coins, 30 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 50 | 17 | 34% | -$43.41 | -$0.87 | +$15.00 | -$5.16 | 19 |
| Alerted, first alert per coin only | 29 | 7 | 24% | -$34.21 | -$1.18 | +$15.00 | -$5.16 | 10 |
| Other candidates (not alerted) | 86 | 21 | 24% | -$70.77 | -$0.82 | +$15.00 | -$5.91 | 22 |

Check against the old sell point (+$10): on the 136 trades that are closed under both rules, the current rule made -$114.18 and the old one -$97.60.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-22 10:45 | SANTADOGE | alerted | stop | 0.5h | -$3.80 |
| 2026-12-22 10:35 | BOB | not alerted | time | 24.0h | -$0.59 |
| 2026-12-22 10:35 | ALI | not alerted | time | 24.0h | -$1.91 |
| 2026-12-22 10:05 | GOAT | repeat alert | time | 24.0h | +$2.68 |
| 2026-12-22 09:00 | CLAUDIA | not alerted | time | 24.0h | -$0.32 |
| 2026-12-22 08:05 | BANTHROPIC | not alerted | stop | 8.8h | -$3.87 |
| 2026-12-22 07:30 | Surplus | not alerted | time | 24.0h | -$0.63 |
| 2026-12-22 05:00 | Cheese | not alerted | stop | 4.3h | -$3.48 |
| 2026-12-22 03:15 | SENSE | not alerted | time | 24.0h | +$0.30 |
| 2026-12-22 02:15 | QUADRA | not alerted | time | 24.0h | -$0.19 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 74 | -0% (72) | -2% (68) | -11% (53) | 38% | 4 |
| Alerted, first alert per coin only | 44 | +0% (42) | -3% (40) | -14% (32) | 28% | 4 |
| Failed safety (not alerted) | 3 | +2% (3) | -55% (2) | -40% (2) | 50% | 1 |
| Other candidates (not alerted) | 113 | -1% (108) | -5% (112) | -13% (86) | 31% | 11 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 48 | -2% (47) | -8% (48) | -18% (33) | 24% | 5 |
| Score 40-60 | 58 | -0% (55) | +1% (57) | -6% (48) | 38% | 6 |
| Score 60+ | 84 | -0% (81) | -3% (77) | -12% (60) | 37% | 5 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 48 | +16% | -21% | 12% | 4% | 31% | 12% |
| Alerted, first alert per coin only | 27 | +17% | -21% | 19% | 7% | 44% | 22% |
| Other candidates (not alerted) | 78 | +21% | -25% | 24% | 12% | 37% | 26% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 48 | -11% | -13% | -100% |
| Alerted (passed safety) | Stop at -30% | 48 | -12% | -8% | -52% |
| Alerted (passed safety) | Take profit at +100% | 48 | -11% | -11% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 48 | -12% | -6% | -52% |
| Alerted, first alert per coin only | Hold 24h | 27 | -14% | -22% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 27 | -14% | -11% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 27 | -14% | -19% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 27 | -14% | -8% | -52% |
| Other candidates (not alerted) | Hold 24h | 78 | -14% | -13% | -100% |
| Other candidates (not alerted) | Stop at -30% | 78 | -16% | -8% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 78 | -11% | -9% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 78 | -15% | -6% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 128 | 50 | 109 | -9% | -6% | 42% |
| GeckoTerminal trending only | 62 | 24 | 32 | -21% | -40% | 6% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 84 high-scoring tokens checked: 74 passed, 3 failed, 7 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
