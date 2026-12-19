# Screener results
_Updated 2026-12-19 04:40 UTC. 67 candidates logged, 24 alerted._

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 24 | +2% (22) | +3% (24) | +1% (17) | 53% | 1 |
| Failed safety (not alerted) | 1 | +6% (1) | -9% (1) | +20% (1) | 100% | 0 |
| Other candidates (not alerted) | 42 | -0% (36) | -2% (40) | +2% (31) | 52% | 3 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 15 | +3% (14) | -8% (15) | -15% (12) | 42% | 1 |
| Score 40-60 | 24 | -1% (20) | +9% (22) | +4% (17) | 59% | 2 |
| Score 60+ | 28 | +2% (25) | +2% (28) | +2% (20) | 55% | 1 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 12 | +25% | -10% | 25% | 8% | 33% | 17% |
| Other candidates (not alerted) | 23 | +29% | -22% | 39% | 22% | 35% | 17% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 12 | +5% | -8% | -100% |
| Alerted (passed safety) | Stop at -30% | 12 | +5% | -5% | -46% |
| Alerted (passed safety) | Take profit at +100% | 12 | +9% | +0% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 12 | +9% | +4% | -46% |
| Other candidates (not alerted) | Hold 24h | 23 | -2% | +6% | -99% |
| Other candidates (not alerted) | Stop at -30% | 23 | -4% | +11% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 23 | +5% | +11% | -91% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 23 | -4% | +8% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## Safety check coverage
Of 28 high-scoring tokens checked: 24 passed, 1 failed, 3 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse.
