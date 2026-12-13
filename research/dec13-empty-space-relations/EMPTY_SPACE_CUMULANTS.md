# Exact empty-space wave cumulant anatomy

**Date:** December 13, 2026  
**Status:** Exact finite calculations **REPRODUCED** / **OBSERVED** using standard-library `Fraction` arithmetic and independently cross-checked against `lonely_runner.checker.feasible_intervals`. No general proof or novelty claim is implied.  
**Context:** Directly tests Vance's December 13 "mapping the empty spaces with waves" intuition and pairs with [LEAVE_ONE_OUT_RELATIONS.md](LEAVE_ONE_OUT_RELATIONS.md).

Run from the repository root:

```bash
python3 research/dec13-empty-space-relations/check_leave_one_out_relations.py
```

---

## 1. Exact order-by-order decomposition of shared empty space

Fix total runner count $N \ge 3$ ($k = N - 1$ positive integer opponent speeds $V$), common start, red at $0$, and threshold $\delta = 1/N$. For each runner $v \in V$, define its flat-top **empty-space indicator** and **zero-mean empty-space wave**:

$$e_v(t) = \mathbf{1}_{\|vt\| \ge 1/N}, \qquad p = \int_0^1 e_v(t)\,dt = 1 - \frac{2}{N}, \qquad \tilde{e}_v(t) = e_v(t) - p = -\sum_{m \ne 0} \frac{\sin(2\pi m/N)}{\pi m} e^{2\pi i m v t}.$$

The shared empty-space measure $U = \int_0^1 \prod_{v \in V} e_v(t)\,dt$ expands identically by **wave-interference order** $m = |S|$:

$$U = \sum_{m=0}^k U_m, \qquad U_m := p^{k-m} \sum_{\substack{S \subseteq V \\ |S| = m}} \int_0^1 \prod_{v \in S} \tilde{e}_v(t)\,dt.$$

Here:
- **$U_0 = (1 - 2/N)^{N-1} \to e^{-2} \approx +0.135335$** is the uncoupled (zero-interference) baseline empty space.
- **$U_1 = 0$** identically (each wave has zero mean).
- **$U_2 = p^{k-2} \sum_{a < b} \big(\rho(a,b) - 4/N^2\big)$** is the net **pairwise** wave interference: positively correlated pairs ($\rho > 4/N^2$, such as $2:1$ doubling) contribute **positively** (creating empty space).
- **$U_3 = -p^{k-3} \sum_{a < b < c} \int_0^1 (b_a - 2/N)(b_b - 2/N)(b_c - 2/N)\,dt$** is the net **triple** wave interference: because $\tilde{e}_v = -(b_v - 2/N)$ carries a minus sign, every **additive triple** $a + b = c$ (an odd-sum $\{-1,0,+1\}$ relation!) contributes a strongly **negative** term, erasing empty space.

### Fast exact rational evaluation

On each constant-status cell of the exact rational partition cut at $(j \pm 1/N)/v$, the elementary symmetric sums of $(\tilde{e}_v)$ depend only on the count $c(t) \in \{0, \dots, k\}$ of currently clear runners. Accumulating exact rational cell durations $\mu_c = |\{t : c(t) = c\}|$ gives the generating polynomial

$$\sum_{m=0}^k U_m z^m = \sum_{c=0}^k \mu_c \, (p + (1-p)z)^c (p - p z)^{k-c},$$

which is evaluated in exact `Fraction` arithmetic and cross-checked identically against `lonely_runner.checker.feasible_intervals`.

---

## 2. Exact measurements across tight, near-tight, and lacunary clocks (`OBSERVED`)

| Clock ($N$, speeds $V$) | Exact $U$ | $U_0$ | $U_2$ | $U_3$ | Higher orders ($U_4 \dots U_k$) |
| --- | ---: | ---: | ---: | ---: | --- |
| $N=4$ tight $\{1,2,3\}$ | $0$ | $+0.12500$ | $-0.04167$ | **$-0.08333$** | — |
| $N=5$ tight $\{1,2,3,4\}$ | $0$ | $+0.12960$ | $-0.00960$ | **$-0.11920$** | $U_4 = -0.00080$ |
| $N=5$ tight GW $\{1,3,4,7\}$ | $0$ | $+0.12960$ | $-0.02846$ | **$-0.08720$** | $U_4 = -0.01394$ |
| $N=7$ tight ZF $\{1,3,4,5,7,24\}$ | $1/147$ | $+0.13281$ | $-0.01045$ | **$-0.10703$** | $+0.00379, -0.01178, -0.00054$ |
| $N=8$ tight $\{1,\dots,7\}$ | $0$ | $+0.13348$ | **$+0.04336$** | **$-0.24983$** | $+0.14890, -0.10361, +0.03229, -0.00460$ |
| $N=8$ tight `Z20` $\{1..5,7,12\}$ | $0$ | $+0.13348$ | **$+0.02189$** | **$-0.19860$** | $+0.09039, -0.06192, +0.01707, -0.00231$ |
| $N=8$ tight `Z28` $\{1,4,5,6,7,11,13\}$ | $0$ | $+0.13348$ | $-0.00753$ | **$-0.15853$** | $+0.07530, -0.05654, +0.01649, -0.00268$ |
| $N=8$ tight ZF $\{1..5,7,24\}$ | $13/1680$ | $+0.13348$ | $+0.01695$ | **$-0.16814$** | $+0.05300, -0.03356, +0.00639, -0.00039$ |
| $N=8$ open $\{1,4,5,6,7,8,11\}$ | $29/1232$ | $+0.13348$ | $+0.00752$ | **$-0.17331$** | $+0.10433, -0.06555, +0.01981, -0.00274$ |
| $N=8$ lacunary $\{1,2,4,8,16,32,64\}$ | $55/256$ | $+0.13348$ | $+0.08899$ | $-0.02472$ | $+0.02307, -0.00824, +0.00275, -0.00049$ |

---

## 3. Structural takeaway

1. **Pairs do not erase empty space on tight $N = 8$ clocks — triples do.** On both $\{1,\dots,7\}$ and `Z20`, $U_2 > 0$ (pairwise correlations actually *add* $+4.3\%$ and $+2.2\%$ empty space above the $13.3\%$ baseline). In every single tight clock tested, the dominant empty-space killer is **$U_3$** ($-15.9\%$ to $-25.0\%$ at $N=8$), driven by additive triples $a + b = c$.
2. **Even vs. odd alternation:** Across all six 8-runner clocks tested, $U_4, U_6 > 0$ (even-order wave interference creates empty space) while $U_3, U_5, U_7 < 0$ (odd-order wave interference destroys it).
3. **Countercheck against naive smooth empty-space waves:** Replacing the flat-top indicator $e_v(t)$ with a smooth wave that keeps rising past $1/N$, such as $M(t) = \prod_{v \in V} \sin^2(\pi vt)$, peaks at a **failing** time on all five tight clocks tested and gives $\ln M(197/19800) > \ln M(199/19800)$ on Session 32's $N=100$ clock. Yet using that exact same function $2\sin^2(\pi vt) = 1 - \cos(2\pi vt)$ inside the **Leave-One-Out average inequality** (`LEAVE_ONE_OUT_RELATIONS.md`, Theorem 2) directly proves that every failing or tight clock with $N \ge 19$ must contain a $\{-1,0,+1\}$ odd-sum relation!
