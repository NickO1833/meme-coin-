# Screener results
_Updated 2026-12-20 12:05 UTC. 97 candidates logged, 36 alerted (20 distinct coins, 16 repeats)._

## 1. Did alerted coins beat the rest, and did safety checks help?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Alerted (passed safety) | 36 | +2% (34) | +3% (35) | +3% (26) | 54% | 1 |
| Alerted, first alert per coin only | 20 | +4% (18) | +2% (20) | -3% (17) | 47% | 1 |
| Failed safety (not alerted) | 1 | +6% (1) | -9% (1) | +20% (1) | 100% | 0 |
| Other candidates (not alerted) | 60 | -1% (55) | -6% (57) | -4% (45) | 47% | 4 |

## 2. Does a higher score mean better outcomes?
| Group | Rows | 1h median (n) | 6h median (n) | 24h median (n) | 24h up | 24h lost 80%+ |
|---|---|---|---|---|---|---|
| Score under 40 | 22 | +5% (21) | -8% (21) | -15% (16) | 38% | 1 |
| Score 40-60 | 33 | -1% (30) | +2% (31) | +4% (25) | 56% | 3 |
| Score 60+ | 42 | +1% (39) | +1% (41) | +1% (31) | 52% | 1 |

## 3. Price path and paper exit rules
How far coins ran and sagged during their first 24h, and what simple exit rules would have returned on paper. Only rows logged since path tracking began, and only once their 24h window is complete.

| Group | Rows (24h done) | Median best point | Median worst point | Hit +50% | Hit +100% | Hit -30% | Hit -50% |
|---|---|---|---|---|---|---|---|
| Alerted (passed safety) | 21 | +31% | -11% | 29% | 10% | 24% | 10% |
| Alerted, first alert per coin only | 12 | +49% | -11% | 42% | 17% | 33% | 17% |
| Other candidates (not alerted) | 37 | +32% | -27% | 43% | 22% | 38% | 24% |

| Group | Exit rule (paper) | Rows | Median | Mean | Worst |
|---|---|---|---|---|---|
| Alerted (passed safety) | Hold 24h | 21 | +8% | -0% | -100% |
| Alerted (passed safety) | Stop at -30% | 21 | +8% | +2% | -46% |
| Alerted (passed safety) | Take profit at +100% | 21 | +9% | +3% | -100% |
| Alerted (passed safety) | Stop -30% + take profit +100% | 21 | +9% | +5% | -46% |
| Alerted, first alert per coin only | Hold 24h | 12 | +3% | -2% | -100% |
| Alerted, first alert per coin only | Stop at -30% | 12 | +3% | +4% | -46% |
| Alerted, first alert per coin only | Take profit at +100% | 12 | +9% | +4% | -100% |
| Alerted, first alert per coin only | Stop -30% + take profit +100% | 12 | +9% | +10% | -46% |
| Other candidates (not alerted) | Hold 24h | 37 | -4% | +3% | -99% |
| Other candidates (not alerted) | Stop at -30% | 37 | -14% | +4% | -59% |
| Other candidates (not alerted) | Take profit at +100% | 37 | -2% | +11% | -91% |
| Other candidates (not alerted) | Stop -30% + take profit +100% | 37 | -14% | +6% | -59% |

Caveat: prices are sampled only when a scan runs, so peaks and dips between scans are missed. Peaks are understated and a stop can be jumped over, so these results lean optimistic. Stops fill at the price first seen beyond the line, not at the line; take-profits fill at exactly +100%. Costs and slippage are ignored.

## Safety check coverage
Of 42 high-scoring tokens checked: 36 passed, 1 failed, 5 could not be checked (API down, unsupported chain, or token too new). A big 'could not be checked' share means those tokens are being skipped, not approved.

**How to read this:** you need well over 30-50 measured rows per group before it means much. Compare medians and the 'lost 80%+' column; a mean can be driven by one freak winner. Alerted coins only prove anything if they beat 'Other candidates' and the score buckets rise from low to high. Returns ignore slippage, fees and your reaction delay, so real results will be worse. A coin alerted again a day or more later is a repeat, not a new independent result, so lean on the 'first alert per coin' rows.
