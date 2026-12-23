# Introduction

Publish artifact genealogies with controlled losses of transmission. Remove access to demonstrator identity and measure when many copies of one innovation crowd out independent experiments.

This paper reports **Cumulative culture and technology** in the GNN program's Independent evidence track at stage `Explore`. The motivating question is: **Which social learning rules preserve an invention?** The study tests the comparison "Hold demonstrations per learner constant. Compare prestige bias, payoff-biased copying and individual search. Score retained improvements, independent rediscoveries and performance after an environmental shift." in a bounded local design.

**Research questions and contributions.** The pilot builds: - 6-bit component artifacts with weighted-sum payoff; 24 learners, 16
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
  analysis, report), determinis It retains all local evidence and reports limitations and release boundaries explicitly.

## Relation to prior work

The study is anchored in the sources recorded with the proposal @anchor24x1 and follows simulation-study, preregistration, FAIR-data and software-citation practice [@morris2019simulation; @nosek2018preregistration; @gnnsoftware; @ontologyvfive; @fepsoftware]. These sources provide domain context and methodological discipline; they do not validate the synthetic pilot or imply field performance.

## Design at a glance

The study design is summarized in [@fig:design].

| Element | Choice |
|:---|:---|
| Question | Which social learning rules preserve an invention? |
| Field / program | Cultural evolution / Independent evidence |
| Mechanism | Learners infer component effects and demonstrator reliability from partial designs and payoffs. Copy, modify, combine or teach. Prefer effective artifacts within a learning budget. |
| Comparison | Hold demonstrations per learner constant. Compare prestige bias, payoff-biased copying and individual search. Score retained improvements, independent rediscoveries and performance after an environmental shift. |
| Data | Versioned artifact component graph, payoff function, transmission mechanism and independent lineage seeds with explicit lineage IDs. |

The remainder describes the protocol and methods (Section 2), reports the committed results (Section 3), discusses validity boundaries and next tests (Section 4), and records reproduction and claim provenance (Section 5).
