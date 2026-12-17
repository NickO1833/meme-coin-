# Screener results
_Updated 2026-12-17 06:35 UTC. 36 candidates logged, 14 alerted._

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 14 | +3% (12) | -0% (13) | -15% (7) | 43% | 0 |
| Failed safety (not alerted) | 0 | - (0) | - (0) | - (0) | - | - |
| Other candidates (not alerted) | 22 | -1% (17) | -1% (21) | +3% (9) | 67% | 1 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 7 | +3% (6) | -5% (6) | -15% (3) | 33% | 0 |
| Score 40-60 | 13 | -2% (10) | +9% (13) | +4% (5) | 80% | 1 |
| Score 60+ | 16 | +1% (13) | -1% (15) | -6% (8) | 50% | 0 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 2 | +71% | -27% | 50% | 0% | 50% | 50% |
| Other candidates (not alerted) | 1 | +396% | +0% | 100% | 100% | 0% | 0% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 2 | -22% | -22% | -52% |
| Alerted (passed safety) | Stop at -30% | 2 | -12% | -12% | -31% |
| Alerted (passed safety) | Take profit at +100% | 2 | -22% | -22% | -52% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 2 | -12% | -12% | -31% |
| Other candidates (not alerted) | Hold 24h | 1 | +301% | +301% | +301% |
| Other candidates (not alerted) | Stop at -30% | 1 | +301% | +301% | +301% |
| Other candidates (not alerted) | Take profit at +100% | 1 | +100% | +100% | +100% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 1 | +100% | +100% | +100% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## Safety check coverage
Of 16 high-scoring tokens checked: 14 passed, 0 failed, 2 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse.
