# Screener results
_Updated 2026-12-18 03:55 UTC. 49 candidates logged, 17 alerted._

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 17 | +3% (15) | +2% (17) | +1% (13) | 54% | 0 |
| Failed safety (not alerted) | 1 | +6% (1) | -9% (1) | - (0) | - | - |
| Other candidates (not alerted) | 31 | +1% (26) | -2% (30) | +2% (22) | 55% | 2 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 12 | +5% (11) | -7% (11) | -14% (7) | 43% | 0 |
| Score 40-60 | 17 | -1% (14) | +5% (17) | +4% (13) | 62% | 2 |
| Score 60+ | 20 | +3% (17) | +0% (20) | +1% (15) | 53% | 0 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 8 | +35% | -4% | 25% | 12% | 25% | 12% |
| Other candidates (not alerted) | 14 | +28% | -18% | 43% | 29% | 29% | 14% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 8 | +5% | -2% | -52% |
| Alerted (passed safety) | Stop at -30% | 8 | +5% | +1% | -31% |
| Alerted (passed safety) | Take profit at +100% | 8 | +13% | +11% | -52% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 8 | +13% | +14% | -31% |
| Other candidates (not alerted) | Hold 24h | 14 | -2% | +19% | -91% |
| Other candidates (not alerted) | Stop at -30% | 14 | -2% | +25% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 14 | -2% | +13% | -91% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 14 | -2% | +20% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## Safety check coverage
Of 20 high-scoring tokens checked: 17 passed, 1 failed, 2 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse.
