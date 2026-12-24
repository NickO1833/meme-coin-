# Screener results
_Updated 2026-12-24 03:25 UTC. 279 candidates logged, 109 alerted (61 distinct coins, 48 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 90 | 29 | 32% | -$62.10 | -$0.69 | +$15.00 | -$5.16 | 14 |
| Alerted, first alert per coin only | 49 | 12 | 24% | -$55.93 | -$1.14 | +$15.00 | -$5.16 | 7 |
| Other candidates (not alerted) | 148 | 42 | 28% | -$103.05 | -$0.70 | +$15.00 | -$10.00 | 14 |

Check against the old sell point (+$10): on the 238 trades that are closed under both rules, the current rule made -$165.15 and the old one -$126.75.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-24 03:13 | Jesus | repeat alert | time | 24.0h | -$1.76 |
| 2026-12-24 02:40 | RYOSHI  | not alerted | stop | 3.4h | -$3.19 |
| 2026-12-24 02:30 | GRIFFAIN | not alerted | time | 24.0h | -$2.31 |
| 2026-12-24 02:00 | DOUGH | not alerted | stop | 8.3h | -$4.35 |
| 2026-12-24 01:55 | Jesus | not alerted | time | 24.0h | -$1.56 |
| 2026-12-24 01:25 | QUADRA | not alerted | stop | 22.9h | -$3.19 |
| 2026-12-24 00:30 | SAPLING | alerted | stop | 11.5h | -$3.12 |
| 2026-12-23 23:45 | CBUCKS | repeat alert | time | 24.0h | +$1.06 |
| 2026-12-23 23:20 | SKYAI | repeat alert | stop | 20.8h | -$3.16 |
| 2026-12-23 23:00 | USELESS | repeat alert | time | 24.0h | -$0.21 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 109 | -0% (107) | -3% (104) | -8% (88) | 38% | 7 |
| Alerted, first alert per coin only | 61 | -0% (59) | -4% (59) | -14% (48) | 31% | 7 |
| Failed safety (not alerted) | 7 | +6% (7) | +6% (7) | -80% (5) | 40% | 2 |
| Other candidates (not alerted) | 163 | -0% (155) | -6% (153) | -12% (137) | 34% | 20 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 69 | -1% (65) | -9% (64) | -19% (55) | 25% | 12 |
| Score 40-60 | 85 | -0% (82) | -0% (81) | -7% (74) | 41% | 8 |
| Score 60+ | 125 | -0% (122) | -3% (119) | -9% (101) | 38% | 9 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 83 | +13% | -19% | 12% | 4% | 30% | 12% |
| Alerted, first alert per coin only | 43 | +16% | -21% | 19% | 5% | 44% | 23% |
| Other candidates (not alerted) | 129 | +21% | -25% | 24% | 10% | 40% | 26% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 83 | -8% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 83 | -9% | -5% | -52% |
| Alerted (passed safety) | Take profit at +100% | 83 | -8% | -9% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 83 | -9% | -4% | -52% |
| Alerted, first alert per coin only | Hold 24h | 43 | -14% | -20% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 43 | -15% | -9% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 43 | -14% | -18% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 43 | -15% | -7% | -52% |
| Other candidates (not alerted) | Hold 24h | 129 | -13% | -14% | -100% |
| Other candidates (not alerted) | Stop at -30% | 129 | -16% | -8% | -74% |
| Other candidates (not alerted) | Take profit at +100% | 129 | -11% | -9% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 129 | -14% | -6% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 162 | 62 | 145 | -9% | -10% | 41% |
| GeckoTerminal trending only | 117 | 47 | 85 | -15% | -19% | 27% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 125 high-scoring tokens checked: 110 passed, 7 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
