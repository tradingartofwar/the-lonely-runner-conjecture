# Diophantine Window-Peeled Stripped Higher-Order Contraction ($\mathcal{D}_{2d+2}^{\mathrm{loc}}$), the 5-Line Distance-from-Origin Multiplicity Ceiling, and Full-LRC Conquest Above $\mathcal{D}_4$'s Poisson Ceiling

**Date:** 2026-12-15  
**Convention:** $N = n + 1$ total runners starting at $0 \in \mathbb{T} = \mathbb{R}/\mathbb{Z}$, with $k = n$ distinct positive integer speeds $V = \{v_1 < v_2 < \dots < v_n\}$ relative to the stationary reference runner $0$. Full LRC corresponds to $\delta_0 = \frac{1}{n + 1}$ (covering density $\alpha = 2 n \delta_0 = \frac{2n}{n+1} \uparrow 2$).  
**Literature snapshot date:** 2026-12-15.

---

## Claim Status Summary (per `CLAIM_STATUS.md`)

| Item | Claim Status | Scope & Notes |
| --- | --- | --- |
| Hu & Jing (`arXiv:2610.23790`, Oct 16, 2026) Lemma 4.3; companion repo PRs #41, #42, #43, #48 | `LITERATURE` / `HYPOTHESIS` | Snapshot 2026-12-15; companion repo proof candidates remain `HYPOTHESIS`. |
| **Theorem 1 (Window-Peeled Stripped Higher-Order Contraction):** 4-line finite-$s$ direct Lebesgue measure lower bound $g_V(\delta_0; J) \ge \frac{\mathcal{D}_{2d+2}^{\mathrm{loc}}(\mathcal{A}_J; K_s; \delta_0; s)}{s} - W_s(J)$ on any safe window $J \subset \mathbb{T} \setminus \bigcup_{v \in V_{\mathrm{slow}}} B(v; \delta_0)$ | `HYPOTHESIS` | Proof candidate awaiting independent review; verified against independent exact window sweeps (`REPRODUCED`). |
| **Theorem 2 (5-Line Diophantine Distance-from-Origin Multiplicity Ceiling & All-$n, M$ Exactness of $\mathcal{D}_4^{\mathrm{loc}}$ on $J_{s, 4}^\circ$):** For any fast block $V_{\mathrm{fast}} \subset [M, M + n - 2]$, $\max_{t \in (\frac{2s}{n+1}, \frac{L}{n+1})} N_{s\delta_0}^{V_{\mathrm{fast}}}(t) \le L$ identically for all $n, M$; hence on $J_{s, 4}^\circ$, $\mathcal{D}_4^{\mathrm{loc}} = \mathcal{D}_6^{\mathrm{loc}}$ is 100% exact (zero error terms for $k \ge 4$) | `HYPOTHESIS` | Proof candidate awaiting independent review; verified in exact `Fraction` across $n = 20, 24, 30$ up to $M = 1001$ (`REPRODUCED`). |
| **Theorem 3 (Conquest of PR #48's Wall, 3-Cluster Sets, & Fast Clusters Above $\mathcal{D}_4$'s Poisson Ceiling `1.8079`):** Certifies `{1..5}U{101..115}` (PR #48 wall), `{1..3}U{101..117}`, `{1..2}U{101..118}`, `1+{101..119}` ($\alpha_{\mathrm{fast}} = 1.810$), `1+{1001..1029}` ($\alpha_{\mathrm{fast}} = 1.871$), 3-cluster `{1..3}U{31..35}U{301..312}`, `{1..4}U{201..220}`, & `{1..5}U{501..525}` at **full LRC $\delta_0 = \frac{1}{n+1}$** | `REPRODUCED` | Pure-`Fraction` direct measure certificates (`0` floating-point trust). |
| **Theorem 4 (Honest Small-$M$ Wing-Penalty Boundary):** On `1 + {30..48}` (`n = 20`), $\mathcal{D}_4^{\mathrm{loc}} = \mathcal{D}_6^{\mathrm{loc}}$ remains 100% exact on $J_4^\circ$, but the wing penalty `0.00537` makes it slightly negative (`-0.00120`), immediately recovered on `(2/21, 5/21)` (`D4_loc = D6_loc = +0.00580 > 0`) | `REPRODUCED` | Cleanly delineates the wing-length tradeoff $M \gg n$ on narrow Diophantine windows. |

---

## 1. Motivation: Breaking PR #48's Imbalanced Fast-Cluster Wall at Full LRC

In PR #48, replacing raw $N_\delta$ by stripped $M_\delta$ conquered balanced slow–fast clusters (`{1..6}U{101..106}`, `{1..7}U{101..107}`, `{1..8}U{101..108}`) and all divisor sets up to `Div(1260)`, but hit an honest scope boundary on imbalanced fast clusters like `{1..5} U {101..115}` (`n = 20`, full LRC $\delta_0 = \frac{1}{21}$), where the 15 fast speeds piled up to `max M = 12` inside $B(1; \frac{1}{21})$ and broke $\mathcal{D}_4'^{\,\mathrm{strip}}, \mathcal{D}_6'^{\,\mathrm{strip}}, \mathcal{D}_8'^{\,\mathrm{strip}}$.

Moreover, on an even more extreme fast cluster like `1 + {1001..1029}` (`n = 30`, $\alpha_{\mathrm{fast}} = \frac{58}{31} = 1.871 > \mathcal{D}_4$'s Poisson ceiling `1.8079`), even peeling $B(1; \frac{1}{31})$ leaves `max M = 15` near $t = \frac{1}{2}$, breaking global $\mathcal{D}_2, \mathcal{D}_4, \mathcal{D}_6$ on the full complement $(\frac{1}{31}, \frac{30}{31})$.

Here we show that **zooming into a single safe Diophantine low-$t$ sub-window $J_{s, 4}^\circ \subset (\frac{2s}{n+1}, \frac{4}{n+1})$** collapses the fast-cluster multiplicity from `15` down to **`<= 4` identically for ALL $n$ and ALL $M$** — making **even degree-4 $\mathcal{D}_4^{\mathrm{loc}}$ 100% exact** and certifying full LRC $\mathrm{ML}(V) > \frac{1}{n+1}$ directly via positive Lebesgue measure!

---

## 2. Theorem 1: Window-Peeled Stripped Higher-Order Contraction

### Theorem 1 (Sound Finite-$s$ Direct Measure Bound on Any Safe Window $J$)
Let $V = V_{\mathrm{slow}} \sqcup V_{\mathrm{fast}} \subset \mathbb{Z}_{>0}$, $\delta_0 \in (0, \frac{1}{2})$, and let $J = (a, b) \subset \mathbb{T} \setminus \bigcup_{v \in V_{\mathrm{slow}}} B(v; \delta_0)$ be any open safe window disjoint from the slow bad set at radius $\delta_0$. Let
$$\mathcal{A}_J \;:=\; \left\{I_c \in \mathcal{I}^{\mathrm{strip}}(V_{\mathrm{fast}}) \;:\; I_c(\delta_0) \cap J \ne \emptyset\right\}$$
be the finite collection of surviving stripped intervals of $V_{\mathrm{fast}}$ touching $J$ at radius $\delta_0$ (lifted to $\mathbb{R}$ around $J$). For any $s > 1$, let $K_s := [A_s, B_s]$ be the tight enclosing interval of $J \cup \bigcup_{I \in \mathcal{A}_J} I(s\delta_0)$, with wing length
$$W_s(J) \;:=\; |K_s \setminus J| \;\le\; \frac{2(s + 1)\delta_0}{\min(V_{\mathrm{fast}})}.$$
Then for **every** integer $d \ge 0$ and **every** $s > 1$:
$$g_V(\delta_0;\; J) \;\ge\; \frac{\mathcal{D}_{2d+2}^{\mathrm{loc}}(\mathcal{A}_J;\; K_s;\; \delta_0;\; s)}{s} \;-\; W_s(J),$$
where
$$\mathcal{D}_{2d+2}^{\mathrm{loc}}(\mathcal{A}_J;\; K_s;\; \delta_0;\; s) \;:=\; (s - 1)|K_s| - \left(\int_{K_s} \psi_{2d+2}\!\big(M_{s\delta_0}^{\mathcal{A}_J}\big) - s\int_{K_s} \psi_{2d+2}\!\big(M_{\delta_0}^{\mathcal{A}_J}\big)\right).$$

**Proof.**
Because $J$ is disjoint from $\bigcup_{v \in V_{\mathrm{slow}}} B(v; \delta_0)$ and $\mathcal{A}_J$ contains every surviving stripped interval of $V_{\mathrm{fast}}$ intersecting $J$ at radius $\delta_0$, we have $\mathbf{1}_{M_{\delta_0}^{\mathcal{A}_J}(t) = 0} = \mathbf{1}_{N_{\delta_0}^V(t) = 0}$ for every $t \in J$. Letting $g_{\mathrm{touch}}(\delta; K_s) := \mu(\{t \in K_s : M_\delta^{\mathcal{A}_J}(t) = 0\})$, we have $g_{\mathrm{touch}}(\delta_0; K_s) \le g_V(\delta_0; J) + |K_s \setminus J| = g_V(\delta_0; J) + W_s(J)$.
Since $\operatorname{supp}(M_{s\delta_0}^{\mathcal{A}_J}) \subseteq K_s$, applying PR #41 Lemma 1.1 and PR #43's Master Convex Contraction Theorem on $\mathbb{R}$ to the finite family $\mathcal{A}_J$ (using $\int_{K_s} M_\delta^{\mathcal{A}_J} = 2\delta \sum_{I \in \mathcal{A}_J} r_I$, which cancels identically in $s g_{\mathrm{touch}}(\delta_0) - g_{\mathrm{touch}}(s\delta_0)$) yields $s\,g_{\mathrm{touch}}(\delta_0; K_s) \ge s\,g_{\mathrm{touch}}(\delta_0; K_s) - g_{\mathrm{touch}}(s\delta_0; K_s) \ge \mathcal{D}_{2d+2}^{\mathrm{loc}}(\mathcal{A}_J; K_s; \delta_0; s)$. Dividing by $s$ and subtracting $W_s(J)$ gives the bound. Every touching interval intersects $J$ at $\delta_0$, so at $s\delta_0$ its endpoints extend outside $J$ by at most $(s + 1)\delta_0 / \min(V_{\mathrm{fast}})$ on each side, giving $W_s(J) \le \frac{2(s+1)\delta_0}{\min(V_{\mathrm{fast}})}$. $\square$

---

## 3. Theorem 2: The 5-Line Diophantine Distance-from-Origin Multiplicity Ceiling & Exactness on $J_{s, 4}^\circ$

### Theorem 2 (All-$n$, All-$M$ Multiplicity Ceiling for Fast Blocks Outside $B(1; \delta_0)$)
Let $n \ge 2$, $\delta_0 := \frac{1}{n + 1}$, and let $V_{\mathrm{fast}} \subset [M, M + k - 1]$ be **any** fast block of width $k - 1 \le n - 2$ (for **any** $M \ge 1$). Let $L \ge 2$ be any integer and $1 < s < \frac{L}{2}$ (in particular $L = 4, s \in (1, 2)$ or $L = 6, s \in (1, 3)$).

1. **5-Line Diophantine Multiplicity Ceiling:** For **every** $t \in \left(\frac{2 s}{n + 1},\; \frac{L}{n + 1}\right)$,
   $$M_{s\delta_0}^{V_{\mathrm{fast}}}(t) \;\le\; N_{s\delta_0}^{V_{\mathrm{fast}}}(t) \;\le\; L.$$
2. **All-$n$, All-$M$ Exactness of Degree-4 Contraction on $J_{s, 4}^\circ$:** Fix $L = 4$, $1 < s < 2$, and set the inset window
   $$J_{s, 4}^\circ \;:=\; \left(\frac{2 s}{n + 1} + \frac{2 s\delta_0}{M},\;\; \frac{4}{n + 1} - \frac{2 s\delta_0}{M}\right)$$
   (nonempty whenever $M > \frac{2 s}{2 - s}$). Then the entire enclosing box $K_s$ of $\mathcal{A}_{J_{s, 4}^\circ}$ lies inside $\left(\frac{2 s}{n + 1},\; \frac{4}{n + 1}\right)$, forcing $M_{s\delta_0}^{\mathcal{A}}(t) \le 4$ everywhere on $K_s$. Consequently, **all higher-order spillover error terms ($k \ge 4$) vanish identically**:
   $$\mathcal{D}_4^{\mathrm{loc}}\!\left(\mathcal{A}_{J_{s, 4}^\circ};\; K_s;\; \delta_0;\; s\right) \;=\; \mathcal{D}_6^{\mathrm{loc}}\!\left(\mathcal{A}_{J_{s, 4}^\circ};\; K_s;\; \delta_0;\; s\right) \;=\; s\,g_{\mathrm{touch}}(\delta_0;\; K_s) - g_{\mathrm{touch}}(s\delta_0;\; K_s)!!$$
3. **Universal Safe-Window Disjointness Criterion:** Whenever $V_{\mathrm{slow}} \subset \{1, 2, \dots, S\}$ with $S \le \frac{n}{4}$, the first positive bad interval of $V_{\mathrm{slow}}$ begins at $\frac{1 - \delta_0}{S} = \frac{n}{S(n + 1)} \ge \frac{4}{n + 1}$, so $J_{s, 4}^\circ$ is **100% disjoint from $\bigcup_{v \in V_{\mathrm{slow}}} B(v; \delta_0)$**!

**Proof.**
(1) Fix $t \in \left(\frac{2 s}{n + 1},\; \frac{L}{n + 1}\right)$ and suppose $r$ distinct speeds $v_1 < v_2 < \dots < v_r$ in $V_{\mathrm{fast}}$ satisfy $|v_i t - a_i| < s\delta_0$ for integers $a_i$. For any $1 \le i < j \le r$:
$$a_j - a_i \;=\; (v_j - v_i) t + (a_j - v_j t) - (a_i - v_i t) \;>\; 1 \cdot 2 s\delta_0 - 2 s\delta_0 \;=\; 0,$$
so $a_1 < a_2 < \dots < a_r$ are strictly increasing integers. Comparing the extreme speeds ($v_r - v_1 \le k - 1 \le n - 2$):
$$a_r - a_1 \;<\; (v_r - v_1) t + 2 s\delta_0 \;<\; \frac{L(n - 2) + 2 s}{n + 1} \;=\; L - \frac{3 L - 2 s}{n + 1} \;<\; L$$
since $s < \frac{L}{2} \implies 3 L - 2 s > 2 L > 0$. Because $a_r - a_1$ is an integer strictly less than $L$, $r - 1 \le a_r - a_1 \le L - 1$, hence $r \le L$.
(2) Every interval in $\mathcal{A}_{J_{s, 4}^\circ}$ extends past $J_{s, 4}^\circ$ by at most $(s + 1)\delta_0 / M < 2 s\delta_0 / M$ at radius $s\delta_0$, so $K_s \subset (\frac{2s}{n+1}, \frac{4}{n+1})$, where (1) gives $M_{s\delta_0}^{\mathcal{A}} \le 4$. By PR #41 Lemma 1.1, $\psi_4(a) = (a - 1)_+$ for all $0 \le a \le 4$, giving exact equality!
(3) Every $v \in \{1, \dots, S\}$ has $B(v; \delta_0) \cap (0, \frac{1}{S} - \frac{\delta_0}{S}) = \emptyset$ except near $0$ (covered by $B(1; \delta_0) = (-\delta_0, \delta_0)$), and $\delta_0 < 2 s\delta_0 < \frac{4}{n+1} \le \frac{n}{S(n+1)} = \frac{1 - \delta_0}{S}$. $\square$

---

## 4. Theorems 3 & 4: Exact Verification & Honest Wing-Penalty Boundary (`REPRODUCED`)

All 6 pure-`Fraction` checks in `check_diophantine_window_peeling_and_stripped_higher_order_lrc.py` pass under `-W error` with zero floating-point trust:

- **Check 1 (Theorem 1):** Soundness $0 < \mathcal{D}_4^{\mathrm{loc}} \le \mathcal{D}_6^{\mathrm{loc}} \le g_V(\delta_0; J)$ verified against independent exact window sweeps on `{1..5}U{101..115}` and `{1..3}U{101..117}` at full LRC $\delta_0 = \frac{1}{21}$.
- **Check 2 (Theorem 2):** Exact Diophantine ceiling (`maxM <= L` for $L = 3, 4$) and **100% exact equality $\mathcal{D}_4^{\mathrm{loc}} == \mathcal{D}_6^{\mathrm{loc}} == \text{exact\_diff\_lb} > 0$** verified on $J_{5/4, 4}^\circ$ for `1 + {101..119}` (`+0.002414`), `1 + {1001..1029}` (`+0.002592`), `{1..5} + {101..115}` (`+0.004462`), and `{1..5} + {501..525}` (`+0.003241`).
- **Check 3 (Theorem 3a — Conquest of PR #48 Wall & Above-Poisson Fast Clusters at Full LRC):**
  - `{1..5} U {101..115}` (PR #48 wall, $\alpha_{\mathrm{fast}} = 1.43$, `s = 2`): `Union = -0.05758` $\longrightarrow$ `D4_loc = +0.00882, D6_loc = +0.00951 > 0`.
  - `{1..3} U {101..117}` ($\alpha_{\mathrm{fast}} = 1.62 > \sqrt{2}$, `s = 2`): `Union = -0.15465, D2_loc < 0` $\longrightarrow$ `D4_loc = +0.01487, D6_loc = +0.01950 > 0`.
  - `{1..2} U {101..118}` ($\alpha_{\mathrm{fast}} = 1.714$, `s = 2`): `Union = -0.28297, D2_loc < 0` $\longrightarrow$ `D4_loc = +0.01037, D6_loc = +0.03375 > 0`.
  - `1 + {101..119}` ($\alpha_{\mathrm{fast}} = 1.810 > 1.8079$!) and `1 + {1001..1029}` ($\alpha_{\mathrm{fast}} = 1.871 > 1.8079$!): both conquered at full LRC by **both** $\mathcal{D}_4^{\mathrm{loc}}$ and $\mathcal{D}_6^{\mathrm{loc}}$ on `(2*d0, 5*d0)` at `s = 3/2` (`+0.00714/+0.00721` and `+0.00494/+0.00543`) as well as exact `J_4^o`!
- **Check 4 (Theorem 3b):** Multi-scale 3-cluster `{1..3} U {31..35} U {301..312}` conquered at full LRC under both 1-stage and 2-stage peeling; `{1..4} + {201..220}` (`n=24`) and `{1..5} + {501..525}` (`n=30`) certified with 100% exact $\mathcal{D}_4^{\mathrm{loc}} = \mathcal{D}_6^{\mathrm{loc}} > 0$ on $J_4^\circ$.
- **Check 5 (Theorem 3c):** Safe-window disjointness criterion $S \le \frac{n}{4}$ verified for $n \in \{8, 12, 16, 20, 24, 30, 40\}$.
- **Check 6 (Theorem 4 — Honest Small-$M$ Wing-Penalty Boundary):** On `1 + {30..48}` (`n = 20`, full LRC $\delta_0 = \frac{1}{21}$), $\mathcal{D}_4^{\mathrm{loc}} = \mathcal{D}_6^{\mathrm{loc}}$ remains 100% exact on $J_4^\circ$ (`maxM = 3`), yet the wing penalty `0.00537` makes it `-0.001196 < 0`, immediately recovered on `(2/21, 5/21)` (`D4_loc = D6_loc = +0.005795 > 0`).
