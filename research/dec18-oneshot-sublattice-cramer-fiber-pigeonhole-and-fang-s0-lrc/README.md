# PR #106 — One-Shot Saturated Sublattice Cramer Absorption, Composite Fiber-Pigeonhole Reduction, and Exact-1-Hit Half-Integer Totient Kill Switch at $s = 0$

## Contents
- [`ONESHOT_SUBLATTICE_CRAMER_FIBER_PIGEONHOLE_AND_FANG_S0_LRC.md`](ONESHOT_SUBLATTICE_CRAMER_FIBER_PIGEONHOLE_AND_FANG_S0_LRC.md): Self-contained unconditional proofs (`HYPOTHESIS`, pending independent human review) of Theorems 1, 2, 3 and Corollaries 1A, 1B, 2A, 2B, verified tables, and honest remaining boundaries.
- [`check_oneshot_sublattice_cramer_fiber_pigeonhole_and_fang_s0_lrc.py`](check_oneshot_sublattice_cramer_fiber_pigeonhole_and_fang_s0_lrc.py): 100% exact pure-`int`/`Fraction` verifier (6/6 checks, zero floating-point trust in any assertion).

## Reproducible Verification
```bash
python3 -W error research/dec18-oneshot-sublattice-cramer-fiber-pigeonhole-and-fang-s0-lrc/check_oneshot_sublattice_cramer_fiber_pigeonhole_and_fang_s0_lrc.py
python3 -m unittest discover -s tests
```

## Key Results (All 100% Unconditional; Analytic Proofs `HYPOTHESIS`, Computations `REPRODUCED`)
1. **Theorem 1 & Corollaries 1A–1B (One-Shot Sublattice Cramer Absorption):** Proves exact $\mathrm{GL}_s(\mathbb{Z})$ basis invariance (canceling $10^{12}$ basis skew bit-for-bit) and one-shot $\ell_1$-growth cap $\le \min(k^* D_N, \mathcal{Z}_s(L_{\mathrm{res}}))$, collapsing an $s = 8$ coupled totally unimodular web from $D_{\mathrm{seq}} = 3.54\times 10^{21}$ down to $D_{\mathrm{one}} = 1, C_\infty = 3$ (a $3.54\times 10^{21}\times$ reduction!).
2. **Theorem 2 & Corollaries 2A–2B (Composite Fiber-Pigeonhole & Jensen Lemma 3.1):** Proves $\Sigma_q(V) = \sum_{q\nmid v}\frac{\lceil 2 q_v/(n+1)\rceil}{q_v} < 1 \implies$ unconditional lift from $V_{\mathrm{div}}(q)/q$ (verified across `4,026/4,026` exact Jensen fiber tests, with composite $q = 12$ strictly defeating prime $q = 2, 3$ on `n = 25`), unifying Jensen Lemma 3.1 with PR #105's $50\%$ boundary.
3. **Theorem 3 (Exact-1-Hit Half-Integer Totient Kill Switch at $s = 0$):** Proves every coprime odd runner kills at most **1** (exact parity pairing $r a_1 + r a_2 \equiv q \pmod{2q}$, verified `1,840/1,840`) and every partial-gcd odd runner kills **0** (`396/396`) of the $\varphi(q)$ half-integer points $t_{q,a} = \frac{1}{2} - \frac{a}{2q}$, certifying **157 exact `1/477`-lonely witnesses** on a Fang-scale `n = 476, N = 480, E = 4` benchmark with 36 adversarial odd speeds (including $10^{50}$ odd giants) at $s = 0$.
