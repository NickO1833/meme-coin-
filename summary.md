# Screener results
_Updated 2026-12-17 11:45 UTC. 41 candidates logged, 14 alerted._

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 14 | +3% (12) | +0% (14) | -3% (9) | 44% | 0 |
| Failed safety (not alerted) | 0 | - (0) | - (0) | - (0) | - | - |
| Other candidates (not alerted) | 27 | -0% (21) | -2% (22) | +3% (12) | 67% | 1 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 10 | +3% (8) | -7% (7) | -15% (3) | 33% | 0 |
| Score 40-60 | 15 | -1% (12) | +9% (13) | +7% (8) | 75% | 1 |
| Score 60+ | 16 | +1% (13) | -1% (16) | -1% (10) | 50% | 0 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 4 | +71% | -9% | 50% | 25% | 25% | 25% |
| Other candidates (not alerted) | 4 | +99% | +0% | 75% | 50% | 0% | 0% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 4 | -1% | -11% | -52% |
| Alerted (passed safety) | Stop at -30% | 4 | -1% | -6% | -31% |
| Alerted (passed safety) | Take profit at +100% | 4 | +5% | +14% | -52% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 4 | +5% | +19% | -31% |
| Other candidates (not alerted) | Hold 24h | 4 | +43% | +92% | -20% |
| Other candidates (not alerted) | Stop at -30% | 4 | +43% | +92% | -20% |
| Other candidates (not alerted) | Take profit at +100% | 4 | +55% | +48% | -20% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 4 | +55% | +48% | -20% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## Safety check coverage
Of 16 high-scoring tokens checked: 14 passed, 0 failed, 2 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse.
