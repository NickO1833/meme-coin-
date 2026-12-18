# Screener results
_Updated 2026-12-18 00:35 UTC. 48 candidates logged, 17 alerted._

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 17 | +3% (15) | +1% (16) | +1% (13) | 54% | 0 |
| Failed safety (not alerted) | 1 | +6% (1) | - (0) | - (0) | - | - |
| Other candidates (not alerted) | 30 | -0% (25) | -3% (29) | +3% (21) | 57% | 2 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 11 | +3% (10) | -7% (11) | -1% (6) | 50% | 0 |
| Score 40-60 | 17 | -1% (14) | +7% (16) | +4% (13) | 62% | 2 |
| Score 60+ | 20 | +3% (17) | +0% (18) | +1% (15) | 53% | 0 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 8 | +35% | -4% | 25% | 12% | 25% | 12% |
| Other candidates (not alerted) | 13 | +29% | -14% | 46% | 31% | 23% | 15% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 8 | +5% | -2% | -52% |
| Alerted (passed safety) | Stop at -30% | 8 | +5% | +1% | -31% |
| Alerted (passed safety) | Take profit at +100% | 8 | +13% | +11% | -52% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 8 | +13% | +14% | -31% |
| Other candidates (not alerted) | Hold 24h | 13 | +10% | +24% | -91% |
| Other candidates (not alerted) | Stop at -30% | 13 | +10% | +30% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 13 | +10% | +18% | -91% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 13 | +10% | +24% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## Safety check coverage
Of 20 high-scoring tokens checked: 17 passed, 1 failed, 2 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse.
