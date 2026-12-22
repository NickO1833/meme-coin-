# Screener results
_Updated 2026-12-22 23:15 UTC. 221 candidates logged, 84 alerted (47 distinct coins, 37 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 62 | 19 | 31% | -$62.08 | -$1.00 | +$15.00 | -$5.16 | 17 |
| Alerted, first alert per coin only | 35 | 7 | 20% | -$48.11 | -$1.37 | +$15.00 | -$5.16 | 7 |
| Other candidates (not alerted) | 109 | 28 | 26% | -$93.85 | -$0.86 | +$15.00 | -$7.35 | 20 |

Check against the old sell point (+$10): on the 171 trades that are closed under both rules, the current rule made -$155.93 and the old one -$127.00.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-22 22:52 | ZOGE | repeat alert | time | 24.0h | +$2.13 |
| 2026-12-22 22:50 | CBUCKS | repeat alert | time | 24.0h | +$2.01 |
| 2026-12-22 22:45 | USELESS | repeat alert | time | 24.0h | -$0.21 |
| 2026-12-22 22:45 | CBUCKS | not alerted | time | 24.0h | +$1.85 |
| 2026-12-22 22:35 | ZOGE | not alerted | time | 24.0h | +$3.24 |
| 2026-12-22 21:35 | RYOSHI  | not alerted | stop | 3.3h | -$3.17 |
| 2026-12-22 21:15 | USELESS | not alerted | time | 24.0h | -$0.02 |
| 2026-12-22 21:00 | SWEENY | not alerted | stop | 4.3h | -$7.35 |
| 2026-12-22 20:50 | INSTAR | not alerted | stop | 16.3h | -$3.07 |
| 2026-12-22 20:30 | RATTLE | not alerted | stop | 2.7h | -$3.13 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 84 | +0% (80) | -2% (76) | -11% (62) | 35% | 4 |
| Alerted, first alert per coin only | 47 | +0% (45) | -3% (44) | -14% (36) | 25% | 4 |
| Failed safety (not alerted) | 4 | +4% (4) | -9% (3) | -40% (2) | 50% | 1 |
| Other candidates (not alerted) | 133 | -0% (126) | -6% (119) | -11% (103) | 34% | 14 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 53 | -1% (52) | -8% (50) | -17% (43) | 23% | 8 |
| Score 40-60 | 72 | -0% (67) | +0% (61) | -4% (54) | 43% | 6 |
| Score 60+ | 96 | +0% (91) | -3% (87) | -11% (70) | 36% | 5 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 57 | +14% | -21% | 11% | 4% | 32% | 11% |
| Alerted, first alert per coin only | 31 | +16% | -21% | 16% | 6% | 45% | 19% |
| Other candidates (not alerted) | 95 | +21% | -25% | 25% | 12% | 36% | 24% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 57 | -11% | -12% | -100% |
| Alerted (passed safety) | Stop at -30% | 57 | -11% | -8% | -52% |
| Alerted (passed safety) | Take profit at +100% | 57 | -11% | -11% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 57 | -11% | -7% | -52% |
| Alerted, first alert per coin only | Hold 24h | 31 | -14% | -21% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 31 | -14% | -12% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 31 | -14% | -19% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 31 | -14% | -10% | -52% |
| Other candidates (not alerted) | Hold 24h | 95 | -11% | -11% | -100% |
| Other candidates (not alerted) | Stop at -30% | 95 | -14% | -6% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 95 | -10% | -8% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 95 | -14% | -5% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 142 | 55 | 120 | -8% | -7% | 43% |
| GeckoTerminal trending only | 79 | 29 | 47 | -17% | -26% | 13% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 96 high-scoring tokens checked: 84 passed, 4 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
