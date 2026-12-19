# Screener results
_Updated 2026-12-19 18:30 UTC. 78 candidates logged, 28 alerted._

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 28 | +3% (26) | +3% (26) | -7% (20) | 45% | 1 |
| Failed safety (not alerted) | 1 | +6% (1) | -9% (1) | +20% (1) | 100% | 0 |
| Other candidates (not alerted) | 49 | -0% (43) | -5% (46) | -2% (37) | 49% | 4 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 18 | +5% (17) | -10% (16) | -15% (14) | 36% | 1 |
| Score 40-60 | 26 | -1% (23) | +6% (26) | +4% (21) | 57% | 3 |
| Score 60+ | 34 | +2% (30) | +2% (31) | -3% (23) | 48% | 1 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 15 | +22% | -15% | 27% | 7% | 33% | 13% |
| Other candidates (not alerted) | 29 | +29% | -22% | 41% | 24% | 34% | 21% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 15 | -3% | -11% | -100% |
| Alerted (passed safety) | Stop at -30% | 15 | -3% | -9% | -46% |
| Alerted (passed safety) | Take profit at +100% | 15 | +1% | -5% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 15 | +1% | -2% | -46% |
| Other candidates (not alerted) | Hold 24h | 29 | -4% | +2% | -99% |
| Other candidates (not alerted) | Stop at -30% | 29 | -4% | +9% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 29 | +5% | +13% | -91% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 29 | -4% | +12% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## Safety check coverage
Of 34 high-scoring tokens checked: 28 passed, 1 failed, 5 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse.
