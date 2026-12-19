# Divisibility-Poset Covering Squeeze, Erdős–Hooley $\Delta$-Sum Floor, Sharp Primorial Hit Cap, and Asymmetric Missing-$m$ Witness (PR #115)

This directory contains the analytic note and exact `int`/`Fraction` verification suite attacking **Frontier #2** (general $g = 1$, super-polynomial $k^* = 1$ cores) of the Lonely Runner Conjecture.

## Files

- [`DIVISIBILITY_POSET_ERDOS_HOOLEY_AND_PRIMORIAL_DENSITY_FLOOR_LRC.md`](DIVISIBILITY_POSET_ERDOS_HOOLEY_AND_PRIMORIAL_DENSITY_FLOOR_LRC.md) — Full analytic derivations (`HYPOTHESIS`), literature attributions (`LITERATURE`), exact verification table (`REPRODUCED`), and honest surviving Boss #2 frontier (`OPEN QUESTION`).
- [`check_divisibility_poset_erdos_hooley_and_primorial_density_floor_lrc.py`](check_divisibility_poset_erdos_hooley_and_primorial_density_floor_lrc.py) — Self-contained 100% exact `int`/`Fraction` verifier (Checks 1–6, zero float assertions).

## Main Results (`HYPOTHESIS`, Checks 1–6 `REPRODUCED`)

1. **Theorem 1 & Corollary 1A (Erdős–Hooley $\Delta$-Sum Floor, Antichain-Quotient Compression Law, & Exact $m$-Dichotomy):** On every counterexample $V$ to $\operatorname{LRC}(n)$, $\sum_{v \in V} \Delta(v; \frac{v}{n+1}) \ge \lceil\frac{n+1}{2}\rceil$, every runner covering $s$ elements of $\mathcal{M}_{n+1}$ satisfies $v \ge (2s-1)(\lfloor\frac{n+1}{2}\rfloor+1)$ and $v = g_F L_F$ with $L_F \ge A(s)$, and any $m$-runner cover of $\mathcal{M}_{n+1}$ forces $\max(V) \ge \lceil L_{n+1}^{1/m} \rceil$ and $\prod v \ge \max(L_{n+1}, M_0^m(2S-2m+1))$ simultaneously.
2. **Theorem 2 & Corollaries 2A–2B (Sharp Universal Primorial Hit Cap & Unconditional Small-Prime Density Floor):** For any primorial multiple $P_r \mid q \le p_{r+1}(n+1)$ and every proper divisor $1 \le g < q$: $H_q(1) \le 2$, $H_q(g) \le 2(p_{r+1}-1)$ for $1 < g < p_{r+1}$ (sharp with zero slack: $H_{2100}(10) = 20$ at $n=200$), and $H_q(g) = 0$ for all $p_{r+1} \le g < q$. Whenever $\varphi(q) > 2n$ and $q \nmid v$ for all $v \in V$, this forces $k_{\mathrm{comp}}(r) \ge \lceil\frac{\varphi(q)-2n}{2(p_{r+1}-2)}\rceil$ and exact zero-slack prime-density LP duals boxing Boss #2 alongside PR #114's $g$-orbit union caps.
3. **Theorem 3 (Asymmetric Quadratic-Height Missing-$m$ Witness & 4-Line Closure of ALL $V \subset \{1, \dots, n+1\}$):** If $m \in \{1, \dots, \lfloor\frac{n+1}{2}\rfloor\}$ is missing from $V$, with non-multiples $\le 2(n+1-m)$ and multiples of $m$ up to $2mn \le n^2$, then $t^* = \frac{2n+1}{2m(n+1)}$ certifies $\operatorname{LRC}(n)$ unconditionally (closing all $n$-element subsets of $\{1, \dots, n+1\}$ in 4 prime-free lines).

## Reproducibility

```bash
python3 -W error research/dec19-divisibility-poset-erdos-hooley-and-primorial-density-floor-lrc/check_divisibility_poset_erdos_hooley_and_primorial_density_floor_lrc.py
```
