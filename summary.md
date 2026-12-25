# Screener results
_Updated 2026-12-25 03:40 UTC. 336 candidates logged, 132 alerted (70 distinct coins, 62 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 107 | 33 | 31% | -$73.00 | -$0.68 | +$15.00 | -$5.16 | 20 |
| Alerted, first alert per coin only | 57 | 15 | 26% | -$53.53 | -$0.94 | +$15.00 | -$5.16 | 8 |
| Other candidates (not alerted) | 172 | 55 | 32% | -$68.02 | -$0.40 | +$15.00 | -$10.00 | 24 |

Check against the old sell point (+$10): on the 279 trades that are closed under both rules, the current rule made -$141.02 and the old one -$99.62.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-25 03:15 | Jesus | not alerted | time | 24.0h | +$1.00 |
| 2026-12-25 02:45 | SKYAI | not alerted | time | 24.0h | +$0.78 |
| 2026-12-25 02:05 | INKCELS | not alerted | time | 24.0h | +$1.63 |
| 2026-12-25 01:30 | doginme | alerted | time | 24.0h | -$0.60 |
| 2026-12-25 01:15 | GOAT | not alerted | stop | 3.2h | -$3.18 |
| 2026-12-25 00:30 | AgenC | repeat alert | time | 24.0h | -$1.31 |
| 2026-12-24 23:55 | CBUCKS | repeat alert | time | 24.0h | +$0.79 |
| 2026-12-24 23:55 | KEKIMAS | not alerted | stop | 0.9h | -$4.28 |
| 2026-12-24 23:50 | CBUCKS | not alerted | time | 24.0h | +$0.78 |
| 2026-12-24 23:20 | Ladder | not alerted | stop | 14.8h | -$4.02 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 132 | -1% (129) | -3% (125) | -9% (109) | 35% | 7 |
| Alerted, first alert per coin only | 70 | -0% (67) | -4% (66) | -12% (61) | 31% | 7 |
| Failed safety (not alerted) | 9 | +2% (9) | +6% (9) | -80% (7) | 43% | 3 |
| Other candidates (not alerted) | 195 | -0% (190) | -3% (190) | -11% (163) | 38% | 21 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 84 | +0% (83) | -7% (80) | -17% (69) | 32% | 13 |
| Score 40-60 | 102 | -0% (99) | -0% (101) | -6% (85) | 42% | 8 |
| Score 60+ | 150 | -0% (146) | -3% (143) | -9% (125) | 36% | 10 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 104 | +14% | -19% | 13% | 4% | 32% | 12% |
| Alerted, first alert per coin only | 56 | +17% | -21% | 21% | 5% | 45% | 21% |
| Other candidates (not alerted) | 155 | +22% | -25% | 27% | 13% | 41% | 26% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 104 | -9% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 104 | -10% | -6% | -52% |
| Alerted (passed safety) | Take profit at +100% | 104 | -8% | -8% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 104 | -9% | -4% | -52% |
| Alerted, first alert per coin only | Hold 24h | 56 | -12% | -17% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 56 | -16% | -9% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 56 | -12% | -14% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 56 | -14% | -5% | -52% |
| Other candidates (not alerted) | Hold 24h | 155 | -11% | -9% | -100% |
| Other candidates (not alerted) | Stop at -30% | 155 | -16% | -5% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 155 | -8% | -4% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 155 | -14% | -3% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 178 | 68 | 162 | -9% | -11% | 41% |
| GeckoTerminal trending only | 158 | 64 | 117 | -11% | -10% | 31% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 150 high-scoring tokens checked: 133 passed, 9 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
