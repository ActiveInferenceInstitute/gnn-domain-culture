# Discussion

## What the evidence supports

- **Gate passes:** 30 rows; all three policies present; equal demonstration
  budgets verified (2 per learner/generation, 768 events/run); all metrics
  finite; independent rediscoveries tracked; known discovery and loss trace
  replayed exactly; environments differ and shift at generation 8.
- **Policy comparison (mean over 10 seeds):**
  - `payoff_biased_copying` retains the most stable-environment improvement:
    initial 1.64 → end A **9.64** (retained +8.00), but after the shift its
    first B payoff drops to **−3.09** and final B (last 4 gens) is **3.08**
    with only **13.5** independent rediscoveries.
  - `individual_search` reaches end A 8.21 (retained +6.58), first B −0.83,
    final B **6.66** with the strongest post-shift recovery **+7.49**, best
    artifact B **11.80**, and **92.6** independent rediscoveries.
  - `prestige_bias` retains only +2.70 in A (end A 4.25) but final B **6.70**
    (best artifact B 10.10) with 13.4 rediscoveries.
- Full tables: evidence/report.md (`evidence/report.md`), analysis.json (`evidence/analysis.json`).

The comparison is bounded by the recorded gate and release boundary: Publish artifact genealogies with controlled losses of transmission. Remove access to demonstrator identity and measure when many copies of one innovation crowd out independent experiments.

## Relation to prior work and program context

The anchors recorded for this study @anchor24x1 provide the domain framing; methodological and provenance practice follows [@morris2019simulation; @nosek2018preregistration; @gnnsoftware; @ontologyvfive; @fepsoftware]. The pilot does not claim empirical or field validation beyond its synthetic or constructed fixtures.

## Threats to validity and limitations

Synthetic 6-bit artifact population, synthetic copy-count prestige and one
abrupt environment shift; **no versioned artifact component graph or real
transmission records were downloaded**. Payoff-biased copying preserves more
stable-environment improvement while individual search produces more
independent rediscoveries and stronger post-shift recovery; no empirical
cultural-evolution or human-transmission claim follows. See
docs/review.md (`docs/review.md`).

## Implications and next tests

The study's scale path is: Begin with one artifact passed down a chain. Expand to overlapping generations, tool families, communication networks and changing environments. Separate copying a design from understanding its function. Next tests should preserve the committed gate, separate synthetic fixtures from empirical data, and evaluate acquisition, inference or policy alternatives under matched budgets.

## Conclusion

Cumulative culture and technology is a verified, reproducible local study. Its headline results, gate checks and limitations are recorded in the committed evidence and summarized in the results; empirical and deployment claims remain outside this pilot unless independently validated.
