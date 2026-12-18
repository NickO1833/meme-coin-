# Screener results
_Updated 2026-12-18 12:50 UTC. 53 candidates logged, 18 alerted._

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 18 | +3% (16) | +2% (17) | +1% (15) | 53% | 1 |
| Failed safety (not alerted) | 1 | +6% (1) | -9% (1) | - (0) | - | - |
| Other candidates (not alerted) | 34 | +1% (28) | -3% (32) | +2% (28) | 54% | 3 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 13 | +5% (11) | -8% (12) | -14% (11) | 45% | 1 |
| Score 40-60 | 19 | -1% (16) | +4% (18) | +4% (15) | 60% | 2 |
| Score 60+ | 21 | +3% (18) | +0% (20) | +1% (17) | 53% | 1 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 10 | +35% | -7% | 30% | 10% | 30% | 20% |
| Other candidates (not alerted) | 20 | +31% | -23% | 45% | 25% | 35% | 15% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 10 | +5% | -10% | -100% |
| Alerted (passed safety) | Stop at -30% | 10 | +5% | -2% | -46% |
| Alerted (passed safety) | Take profit at +100% | 10 | +13% | +1% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 10 | +13% | +8% | -46% |
| Other candidates (not alerted) | Hold 24h | 20 | +1% | +9% | -99% |
| Other candidates (not alerted) | Stop at -30% | 20 | -8% | +14% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 20 | +7% | +15% | -91% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 20 | -8% | +10% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## Safety check coverage
Of 21 high-scoring tokens checked: 18 passed, 1 failed, 2 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse.
