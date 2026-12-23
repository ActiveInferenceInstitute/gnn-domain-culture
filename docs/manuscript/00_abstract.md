# Abstract

**Context.** Cumulative culture and technology: which social learning rules preserve an invention? This study addresses **Which social learning rules preserve an invention?** within the Active Inference Institute GNN program, field: Cultural evolution.

**Approach.** - 6-bit component artifacts with weighted-sum payoff; 24 learners, 16
  generations, 10 seeds per policy, and **2 demonstrations per learner per
  generation under every policy** (768 demonstration events per run).
- Environment A weights `(5,4,3,-1,-2,-3)` generations 1–8; Environment B
  weights `(-3,-2,-1,5,4,3)` generations 9–16. Optimal A artifact `111000`
  (payoff 12) becomes `-6` under B; optimal B artifact `000111` (payoff 12).
- Three policies:
  - `prestige_bias`: copy the demo with highest copy-count prestige (+1 on
    copied children); mutate one bit with probability 0.15.
  - `payoff_biased_copying`: copy the demo with highest current payoff; mutate
    one bit with probability 0.15.
  - `individual_search`: receives the two demos but ignores them; tries one
    random bit flip from its own artifact, keeping it when payoff is
    non-decreasing or with exploration probability 0.10.
- Known discovery/loss trace under Environment A: `000000` (0) → discovery
  `100000` (5) → high-payoff transmission `100000` (5) → high-prestige copy
  `001000` (3, prestige 2.5 > 0.6).
- 8 tests, 5 evidence files (protocol, population results, known trace,
  analysis, report), deterministic replay manifest.

**Findings.** - **Gate passes:** 30 rows; all three policies present; equal demonstration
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

**Scope.** Synthetic 6-bit artifact population, synthetic copy-count prestige and one
abrupt environment shift; **no versioned artifact component graph or real
transmission records were downloaded**. Payoff-biased copying preserves more
stable-environment improvement while individual search produces more
independent rediscoveries and stronger post-shift recovery; no empirical
cultural-evolution or human-transmission claim follows. See
docs/review.md (`docs/review.md`).

**Outlook.** The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated gate and release boundary. See [@fig:design], [@fig:results], [@fig:sensitivity] and [@fig:checks].

**Keywords:** cultural evolution; paired simulation; evidence registry; reproducibility
