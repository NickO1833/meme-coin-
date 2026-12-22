# Screener results
_Updated 2026-12-22 20:12 UTC. 207 candidates logged, 78 alerted (45 distinct coins, 33 repeats)._

## Paper trades: $10 on every coin
Rule: buy $10 of the coin at the price when it is logged. Sell it all as soon as the trade is up $15 (the coin's price is 2.5x what you paid, counted at exactly +$15), or if it has fallen 30% (counted at the price seen on the scan that caught it), or after 24 hours at that price, whichever comes first. A win is any trade that ends above $0. No fees or slippage. On Dec 21 the sell point was moved from +$10 (price doubled) to +$15; every trade, old ones included, is scored under the current rule.

| Group | Closed trades | Wins | Win rate | Total P&L | Avg per trade | Best | Worst | Still open |
|---|---|---|---|---|---|---|---|---|
| Alerted, all alerts | 58 | 17 | 29% | -$63.52 | -$1.10 | +$15.00 | -$5.16 | 15 |
| Alerted, first alert per coin only | 35 | 7 | 20% | -$48.11 | -$1.37 | +$15.00 | -$5.16 | 5 |
| Other candidates (not alerted) | 97 | 24 | 25% | -$80.50 | -$0.83 | +$15.00 | -$5.91 | 24 |

Check against the old sell point (+$10): on the 155 trades that are closed under both rules, the current rule made -$144.02 and the old one -$132.44.

Last 10 closed trades (all of them are in paper_trades.csv):

| Closed (UTC) | Coin | Group | Exit | Held | P&L |
|---|---|---|---|---|---|
| 2026-12-22 20:05 | CLANKER | not alerted | stop | 0.1h | -$4.06 |
| 2026-12-22 19:45 | QUADRA | not alerted | stop | 17.5h | -$3.18 |
| 2026-12-22 18:20 | CLANKER | alerted | stop | 22.3h | -$3.43 |
| 2026-12-22 17:50 | MEOWI | not alerted | target | 22.6h | +$15.00 |
| 2026-12-22 17:45 | INKU | not alerted | stop | 18.1h | -$4.02 |
| 2026-12-22 17:00 | testicle | not alerted | time | 24.0h | +$0.72 |
| 2026-12-22 16:40 | GOAT | repeat alert | stop | 6.0h | -$3.13 |
| 2026-12-22 16:35 | SPILLY | not alerted | stop | 0.7h | -$5.26 |
| 2026-12-22 16:15 | XDP | alerted | time | 24.0h | -$0.54 |
| 2026-12-22 16:05 | ODALL | repeat alert | stop | 17.2h | -$3.08 |

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 78 | -0% (75) | -2% (75) | -11% (56) | 36% | 4 |
| Alerted, first alert per coin only | 45 | +0% (43) | -3% (44) | -14% (35) | 26% | 4 |
| Failed safety (not alerted) | 3 | +2% (3) | -9% (3) | -40% (2) | 50% | 1 |
| Other candidates (not alerted) | 126 | -1% (118) | -6% (115) | -12% (92) | 33% | 13 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 52 | -1% (50) | -8% (49) | -19% (36) | 25% | 7 |
| Score 40-60 | 66 | -0% (61) | +1% (59) | -6% (50) | 38% | 6 |
| Score 60+ | 89 | -0% (85) | -3% (85) | -11% (64) | 36% | 5 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 51 | +14% | -21% | 12% | 4% | 31% | 12% |
| Alerted, first alert per coin only | 30 | +16% | -20% | 17% | 7% | 43% | 20% |
| Other candidates (not alerted) | 84 | +22% | -25% | 27% | 12% | 37% | 26% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 51 | -11% | -13% | -100% |
| Alerted (passed safety) | Stop at -30% | 51 | -11% | -8% | -52% |
| Alerted (passed safety) | Take profit at +100% | 51 | -11% | -11% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 51 | -11% | -7% | -52% |
| Alerted, first alert per coin only | Hold 24h | 30 | -13% | -21% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 30 | -13% | -11% | -52% |
| Alerted, first alert per coin only | Take profit at +100% | 30 | -13% | -18% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 30 | -13% | -9% | -52% |
| Other candidates (not alerted) | Hold 24h | 84 | -13% | -12% | -100% |
| Other candidates (not alerted) | Stop at -30% | 84 | -15% | -6% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 84 | -11% | -9% | -100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 84 | -14% | -5% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## 4. Where candidates come from
Whether coins found through GeckoTerminal's trending lists behave differently from DexScreener's. Rows logged before the second source existed count as DexScreener.

| Source | Coins logged | Alerted | 24h measured | 24h median | 24h mean | 24h up |
|---|---|---|---|---|---|---|
| DexScreener lists | 138 | 52 | 114 | -9% | -7% | 42% |
| GeckoTerminal trending only | 69 | 26 | 36 | -18% | -32% | 8% |
| Found by both | 0 | 0 | 0 | - | - | - |

## Safety check coverage
Of 89 high-scoring tokens checked: 78 passed, 3 failed, 8 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
