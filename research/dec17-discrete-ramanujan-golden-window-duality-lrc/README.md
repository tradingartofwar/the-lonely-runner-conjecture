# Discrete Ramanujan–Totient Measures $\nu_q^*$, Golden-Window Excess-Divisibility Duality, & Exact All-$n$ `Almost-Wills` Closure

This research directory attacks the **Zero-Measure / Tight-Set Trap** (Face #1 of the LRC wall) and builds a **Discrete–Continuous Dual-Sieve Architecture** combining primitive-root Ramanujan–totient measures $\nu_q^*$ with our continuous Sperner–Euler + degree-7 Bonferroni sieve (PRs #68–#69):

1. **Theorem 1 (Exact Collision Law & Golden-Window Balls-into-Bins):** Proves the exact closed-form collision probability $p_q(v)$ on $\nu_q^*$ for all $q \ge n + 1$ (including exact $g$-divisor annihilation when $K_q < \gcd(v, q) < q$) and the exact Golden-Window Balls-into-Bins identity $Z_0(q) = (\frac{\varphi(q)}{2} - |V_{\mathrm{cop}}(q)|) + \sum (N_{q,x} - 1)_+$.
2. **Theorem 2 (Tight-Set Elimination & Complete Closed-Form All-$n$ `Almost-Wills` Proof):**
   - Certifies **all Tight Wills $\{1, \dots, n\}$ ($g = 0$)** and known $g = 0$ tight sets with $\mathbb{E}_{\nu_{n+1}^*}[M_V] = 0$ (lonely mass $+1$).
   - Proves `Almost-Wills {1..n-1, n+1}` defeats the **entire Golden Window** $[n+1, 2n+1]$ for every $n \ge 2$ (sharp obstruction!).
   - Proves full LRC for **every `Almost-Wills` $n \ge 2$ to infinity** via the explicit closed-form primitive atom $t_* = \frac{k(n+1) - 1}{p_{\min}(n)(n+1)} \in \operatorname{supp}(\nu_{p_{\min}(n)(n+1)}^*)$ ($k n \equiv 1 \pmod{p_{\min}(n)}$) — verified for all $n = 2..1000$, with degree-1 Markov $\mathbb{E}_{\nu_{2(n+1)}^*}[M_V] = 1 - \frac{1}{\varphi(n+1)} < 1$ for all odd $n \ge 3$ and zero-defect $P_7^{(8)}$ whenever $p_{\min}(n) \in \{2, 3, 5\}$.
3. **Theorem 3 (Excess-Divisibility Duality & Golden-Window Inverse Constraints):** Proves excess divisibility by any $d \ge 2$ (the exact regime that hurts continuous sieves!) gives an instant degree-1 victory $\mathbb{E}_{\nu_{d p}^*}[M_V] < 1$, while defeating all $q \in [n+1, 2n+1]$ forces quasi-uniformity and rigid mod-$q$ anti-collision bounds.
4. **Theorem 4 (Blind 2-Stage Dual Certifier):** Certifies 16 diverse unlabeled speed families — from Tight Wills $n = 500$ ($g = 0$), `Hidden-1009 + (n+1)`, `3D-GAP 6x6x6` ($N = 217$), `Primes(300)` ($N = 301$), to Golden-Window defeaters `Almost-Wills n = 30, 50, 60` (cross-certified by both Stage 2A $\nu_{p(n+1)}^*$ and Stage 2B continuous $d\varpi_{14, 2}^{\mathrm{top}}$) — in **`1.79s`** pure exact `int`/`Fraction`.

## Files

- `DISCRETE_RAMANUJAN_GOLDEN_WINDOW_DUALITY_LRC.md` — Theorems 1–4, complete proofs, verified tables, and honest boundaries.
- `check_discrete_ramanujan_golden_window_duality_lrc.py` — Standalone zero-float-trust pure-`int`/`Fraction` verifier (6/6 checks).

## Reproduce

```bash
python3 -W error research/dec17-discrete-ramanujan-golden-window-duality-lrc/check_discrete_ramanujan_golden_window_duality_lrc.py
```
