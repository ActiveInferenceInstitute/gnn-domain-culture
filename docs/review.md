# Protocol, review and gate disposition

- **Question:** Which social learning rules preserve an invention?
- **Pinned synthetic protocol:** 24 learners, 16 generations, 6-bit artifacts,
  2 demos per learner per generation, 10 seeds × 3 policies (`prestige_bias`,
  `payoff_biased_copying`, `individual_search`). Environment A weights
  `(5,4,3,-1,-2,-3)` for generations 1–8; Environment B
  `(-3,-2,-1,5,4,3)` for generations 9–16. Copying policies mutate one bit
  with probability 0.15 and inherit prestige +1; individual search ignores
  demos and tries one random bit flip with 0.10 exploration. Scripted known
  discovery/loss trace under A replays `000000→100000→100000→001000` with
  payoffs `0→5→5→3` and rising prestige `0.1→0.2→0.6→2.5`.
- **Gate satisfied locally:** 30 rows; equal demonstration budgets (2 demos/
  learner/generation, 768 events/run); all policies present; finite metrics;
  rediscoveries tracked; known discovery and loss replayed; deterministic
  replay.
- **Findings:** payoff-biased copying retains the most A-phase improvement
  (+8.00) but suffers post-shift lock-in (final B 3.08); individual search has
  strongest recovery (+7.49) and 92.6 mean rediscoveries vs 13.5; prestige
  bias is slow in A (+2.70) yet ends B at 6.70 with best artifact 10.10.
- **Out of scope:** real versioned artifact graphs, transmission records,
  demonstrator reliability inference, overlapping generations, teaching,
  payoff observation noise and empirical cultural claims.
- **Boundary:** synthetic protocol only; no remote/public/archive action; prior
  receipts preserved.
