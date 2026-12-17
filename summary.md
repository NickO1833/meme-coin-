# Screener results
_Updated 2026-12-17 19:45 UTC. 45 candidates logged, 16 alerted._

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 16 | +3% (14) | +1% (15) | -3% (11) | 45% | 0 |
| Failed safety (not alerted) | 0 | - (0) | - (0) | - (0) | - | - |
| Other candidates (not alerted) | 29 | +1% (24) | -3% (28) | +3% (18) | 61% | 2 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 11 | +3% (10) | -7% (11) | -1% (4) | 50% | 0 |
| Score 40-60 | 16 | -0% (13) | +9% (15) | +4% (13) | 62% | 2 |
| Score 60+ | 18 | +1% (15) | -0% (17) | -1% (12) | 50% | 0 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 6 | +39% | -9% | 33% | 17% | 33% | 17% |
| Other candidates (not alerted) | 10 | +49% | -17% | 50% | 30% | 20% | 10% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 6 | -1% | -9% | -52% |
| Alerted (passed safety) | Stop at -30% | 6 | -1% | -5% | -31% |
| Alerted (passed safety) | Take profit at +100% | 6 | +5% | +9% | -52% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 6 | +5% | +12% | -31% |
| Other candidates (not alerted) | Hold 24h | 10 | +11% | +32% | -91% |
| Other candidates (not alerted) | Stop at -30% | 10 | +11% | +38% | -37% |
| Other candidates (not alerted) | Take profit at +100% | 10 | +11% | +23% | -91% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 10 | +11% | +28% | -37% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## Safety check coverage
Of 18 high-scoring tokens checked: 16 passed, 0 failed, 2 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse.
