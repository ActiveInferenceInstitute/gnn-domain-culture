# Results

Primary evidence is shown in [@fig:results], secondary comparison in [@fig:sensitivity] and gate verification in [@fig:checks].

Local exploratory synthetic artifact-lineage pilot for GNN Research Study 24. No remote write or public release occurred.

## Gate checks

- Rows **30**; all policies present: **True**; equal demonstration budgets: **True** (2 demos/learner/generation, 768 events/run).
- All metrics finite: **True**; independent rediscoveries tracked: **True**; known discovery/loss trace replayed: **True**.
- Environments differ: **True**; shift at generation **8**.

## Policy comparison (mean over 10 seeds)

| Policy | Initial | End ENV_A | Retained A improvement | First ENV_B | Final ENV_B (last 4) | Post-shift recovery | Best artifact ENV_B | Rediscoveries |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| prestige_bias | 1.55 | 4.25 | 2.70 | 1.83 | 6.70 | 4.87 | 10.10 | 13.4 |
| payoff_biased_copying | 1.64 | 9.64 | 8.00 | -3.09 | 3.08 | 6.17 | 8.50 | 13.5 |
| individual_search | 1.63 | 8.21 | 6.58 | -0.83 | 6.66 | 7.49 | 11.80 | 92.6 |

## Known discovery and loss trace (ENV_A)

| Stage | Action | Artifact | Prestige | Payoff |
|---|---|---|---:|---:|
| initial | founder | 000000 | 0.1 | 0.0 |
| discovery | mutate_on | 100000 | 0.2 | 5.0 |
| retained_transmission | copy_high_payoff | 100000 | 0.6 | 5.0 |
| prestige_loss | copy_high_prestige | 001000 | 2.5 | 3.0 |

## Interpretation boundary

Synthetic 6-bit artifact population with weighted-sum payoff, synthetic copy-count prestige and one abrupt environment shift. Payoff-biased copying retains more improvement in the stable environment, while individual search records many more independent rediscoveries and stronger post-shift recovery; neither prestige-biased copying nor copying in general is supported as an empirical human-transmission law. No remote or public claim follows.
