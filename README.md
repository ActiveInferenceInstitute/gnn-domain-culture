# Cumulative culture and technology: which social learning rules preserve an invention?

[Read the paper](paper/gnn-domain-culture.pdf) · [Manuscript source](docs/manuscript/) · [Reproduce the work](docs/release.md) · [Evidence](evidence/) · [Source release v2026.12.23.1](https://github.com/ActiveInferenceInstitute/gnn-domain-culture/tree/v2026.12.23.1)

Daniel Ari Friedman · Active Inference Institute · [daniel@activeinference.institute](mailto:daniel@activeinference.institute)

**Preprint** · [DOI 10.5281/zenodo.25579917](https://doi.org/10.5281/zenodo.25579917) · [Concept DOI 10.5281/zenodo.25579916](https://doi.org/10.5281/zenodo.25579916) · [Zenodo record 25579917](https://zenodo.org/records/25579917) · [alphaXiv AI Track discussion](https://www.alphaxiv.org/abs/2612.cumulative-culture-social-learning-invention) · [Source release v2026.12.23.1](https://github.com/ActiveInferenceInstitute/gnn-domain-culture/releases/tag/v2026.12.23.1) · [Offline HTML](paper/gnn-domain-culture.html) · [Source on main](https://github.com/ActiveInferenceInstitute/gnn-domain-culture/tree/main)

**Status: published research preprint; DOI [10.5281/zenodo.25579917](https://doi.org/10.5281/zenodo.25579917) · Source release [v2026.12.23.1](https://github.com/ActiveInferenceInstitute/gnn-domain-culture/tree/v2026.12.23.1).** Publication-ready manuscript for Cumulative culture and technology in the Active Inference Institute GNN domain series, with the verified pilot code, pinned evidence, tests, historical receipt, six-chapter manuscript and tracked PDF, HTML and offline receipt.

## Question

Which social learning rules preserve an invention?

## Findings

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

## Reproduce

```sh
PYTHON=python3.15 sh run.sh check
PYTHON=python3.14 sh run.sh check
PYTHON=python3.15 sh run.sh evidence
PYTHON=python3.15 sh run.sh paper   # requires TEMPLATE_ROOT pinned Template checkout
```

`sh run.sh check` runs the pilot tests plus publication checks. `sh run.sh evidence` verifies the committed evidence manifest and source hashes. The tracked artifacts are `paper/gnn-domain-culture.pdf`, `paper/gnn-domain-culture.html` and `paper/receipt.json`.

## Scope and boundary

Publish artifact genealogies with controlled losses of transmission. Remove access to demonstrator identity and measure when many copies of one innovation crowd out independent experiments.

See `docs/review.md` and `docs/claims.md` for limitations and claim provenance. Data and software provenance follow citation and FAIR-data practice.
