# Multi-Runner Boolean–Hankel Sieves ($\mathcal{M}_{2k+1}$), Collision-Hypergraph Exactness, and $\pi$-Free Rational LRC Certification

- **Date:** 2026-12-14
- **Branch:** `research/dec14-multi-runner-boolean-hankel-and-collision-hypergraph-lrc`
- **Status:** `HYPOTHESIS` (analytic theorems awaiting independent review); `REPRODUCED` (100% $\pi$-free pure-`Fraction` verifications across 233 non-tight sets and 13 tight-family instances).

## Files

- [`MULTI_RUNNER_BOOLEAN_HANKEL_LRC.md`](MULTI_RUNNER_BOOLEAN_HANKEL_LRC.md): Self-contained proof note covering:
  - **Theorem 1 (`HYPOTHESIS`):** Multi-runner Boolean–Hankel sieve hierarchy $\mathcal{M}_{2k+1}(V; \delta)$ (100% $\pi$-free exact rational lower bound on true uniform Lebesgue lonely measure $g(\delta)$), simultaneous dominance over both uniform $\mathcal{H}_{2k+1}(N_\delta)$ and single-runner conditioned $(1 - 2\delta)\max_{v_0} \mathcal{H}_{2k-1}(N_\delta \mid X_{v_0} = 0)$, and an exact rational polynomial proof of the **non-decaying $\frac{1}{9}$ dissociated floor** $\mathcal{M}_5(V; \frac{1}{n+1}) > \frac{1}{9}$ for **every** $n \ge 3$ and every $5$-dissociated $V$.
  - **Theorem 2 (`HYPOTHESIS`):** Active collision-hypergraph exactness criterion ($\mathcal{M}_{2k+1}(V; \delta) = g(\delta) \iff -\mathbf{1} \in \operatorname{col}(\mathbf{A}_k(V; \delta))$ with exact rational Farkas duality), Zero Critical Threshold Gap corollary ($\varepsilon_{\mathrm{crit}} = 0$ on exact tight families, verified down to $\varepsilon = 10^{-9}$ on `Wills [1..6]` and `Sporadic [1, 3, 4, 7]`), and the exact Wills exactness transition ($\mathcal{M}_5 = 0$ identically for $3 \le n \le 11$, certified strict $< 0$ via a 22-nonzero rational Farkas witness at $n = 12$, restored to exact $\mathcal{M}_7 = 0$ at $k = 3$).
  - **Theorem 3 (`HYPOTHESIS` / `REPRODUCED`):** 100% $\pi$-free pure-`Fraction` certification (zero trigonometry, zero intervals, zero float trust) of **233/233** non-tight sets — `15/16` canonical/extreme benchmarks by $\mathcal{M}_5$ (`3` exact $= g$) and `16/16` by $\mathcal{M}_7$ (`Almost-Wills [1..19, 21]` exact $\mathcal{M}_7 = g$), exhaustive $\binom{9}{6} = 84$ (`83/83` PASS, `37` exact $= g$) and $\binom{10}{7} = 120$ (`119/119` PASS, `18` exact $= g$), plus `15/15` seeded random sets.
- [`check_multi_runner_boolean_hankel_lrc.py`](check_multi_runner_boolean_hankel_lrc.py): Self-contained pure-Python exact `fractions.Fraction` verifier (zero $\pi$, zero float assertions).

## Reproducible Verification

```bash
python3 -W error research/dec14-multi-runner-boolean-hankel-and-collision-hypergraph-lrc/check_multi_runner_boolean_hankel_lrc.py
python3 -W error -m unittest discover -s tests
```
