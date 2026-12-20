# Screener results
_Updated 2026-12-20 19:10 UTC. 97 candidates logged, 36 alerted (20 distinct coins, 16 repeats)._

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 36 | +2% (34) | +3% (36) | -3% (29) | 48% | 1 |
| Alerted, first alert per coin only | 20 | +4% (18) | +2% (20) | -10% (19) | 42% | 1 |
| Failed safety (not alerted) | 1 | +6% (1) | -9% (1) | +20% (1) | 100% | 0 |
| Other candidates (not alerted) | 60 | -1% (55) | -6% (60) | -4% (49) | 43% | 5 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 22 | +5% (21) | -10% (22) | -15% (18) | 33% | 2 |
| Score 40-60 | 33 | -1% (30) | +2% (33) | +3% (26) | 54% | 3 |
| Score 60+ | 42 | +1% (39) | +1% (42) | -9% (35) | 46% | 1 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 24 | +29% | -12% | 25% | 8% | 21% | 8% |
| Alerted, first alert per coin only | 14 | +45% | -14% | 36% | 14% | 29% | 14% |
| Other candidates (not alerted) | 41 | +29% | -25% | 39% | 20% | 37% | 24% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 24 | -1% | -1% | -100% |
| Alerted (passed safety) | Stop at -30% | 24 | -1% | +0% | -46% |
| Alerted (passed safety) | Take profit at +100% | 24 | +5% | +1% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 24 | +5% | +3% | -46% |
| Alerted, first alert per coin only | Hold 24h | 14 | -7% | -3% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 14 | -7% | +2% | -46% |
| Alerted, first alert per coin only | Take profit at +100% | 14 | -1% | +2% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 14 | -1% | +7% | -46% |
| Other candidates (not alerted) | Hold 24h | 41 | -10% | -0% | -99% |
| Other candidates (not alerted) | Stop at -30% | 41 | -14% | +1% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 41 | -4% | +7% | -98% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 41 | -14% | +4% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## Safety check coverage
Of 42 high-scoring tokens checked: 36 passed, 1 failed, 5 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
