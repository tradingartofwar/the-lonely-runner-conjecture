# Farey-Moat Isolation and Bridge-Capacity Theory: Linear-Budget Strict LRC, Multi-Entry Goddyn–Wong Rigidity, and Half-Interval Rigidity

**Date:** December 13, 2026  
**Claim status:**  
- **Proof candidates awaiting independent mathematical review (`HYPOTHESIS`):** Theorems 1, 2, 3, and 4 below.  
- **Exact rational verifications (`REPRODUCED` / `OBSERVED`):** All finite checks and exact rational certificates in [`check_farey_moat_and_bridge_capacity.py`](check_farey_moat_and_bridge_capacity.py) (standard library only, 100% exact integer / `Fraction` arithmetic, cross-checked against [`lonely_runner/checker.py`](../../lonely_runner/checker.py), zero uncertified floats).  
- **Literature snapshot:** Checked December 13, 2026, building on the Farey-Bridge representation and relating to Goddyn & Wong (2006), Bohman & Peng (2022), Pomerance (2022), Hu & Jing (`arXiv:2610.23790v1`, Oct 16, 2026), and Yuhan Zhang (`arXiv:2608.13599v3`, Oct 18, 2026, complete classification of tight one-entry modifications and two-entry prohibition for $2 \le q \le N/10$ once $N \ge \max(40, 10 q)$). No claim of priority or resolution of the general conjecture is made.

Run the complete exact-arithmetic verifier from the repository root:

```bash
python3 -W error research/dec13-farey-moat-bridge-capacity/check_farey_moat_and_bridge_capacity.py
```

---

## 1. Overview: From Farey-Bridge Connectivity to Moat & Boundary Bridge Capacities

Let $N \ge 3$, $n = N - 1$, and $V \subset \mathbb{Z}_{>0}$ be **any** set of $n$ distinct positive integer speeds (not assumed to be a modification of $[N-1]$, and with no upper bound on $\max V$ unless explicitly stated). Write
$$\mathrm{ML}(V) \;:=\; \max_{t \in \mathbb{T}} \min_{v \in V} \|t v\|, \qquad \overline{B}(v; \delta) \;:=\; \{t \in \mathbb{T} : \|t v\| \le \delta\},$$
$$Q(V) \;:=\; \{q \in \mathbb{Z}_{>0} : \exists\, v \in V,\; q \mid v\}, \qquad v_q \;:=\; \min\{v \in V : q \mid v\} \quad (q \in Q(V)),$$
and partition $V$ into internal speeds $V_{\le N} := \{v \in V : v \le N\}$ and external speeds $V_{> N} := \{v \in V : v > N\}$, setting $k := |V_{> N}|$.

In the Farey-Bridge picture at threshold $1/N$, every missing integer $q_* \in \{1, \dots, N - 1\} \setminus V$ with minimal multiple $v_{q_*} = m q_*$ ($m \ge 2$) shrinks the pillar arcs around its $\varphi(q_*)$ reduced centers $a/q_*$ by a factor of at least $m$. This creates two complementary geometric obstructions that **no internal speed $v \le N$ can penetrate**:

1. **Continuous $\mathcal{F}_N$-Free Moats $M_+(q_*)$ (Theorems 1–2):** Whenever $q_* < (1 - \frac{1}{m}) N$, each center $a/q_*$ is flanked by an open moat of width $L = \frac{(m-1)N - m q_*}{m N^2 q_*} > 0$ completely disjoint from $\bigcup_{v \in V_{\le N}} \overline{B}(v; 1/N)$. Every external speed $w \in V_{>N}$ — regardless of how large $w$ is, even when $q_* \mid w$ — can cover strictly less than a fraction $\frac{q_*}{\varphi(q_*)} \max\!\left(\frac{4}{N},\; \frac{2}{(1 - 1/m)N - q_*}\right)$ of $M_+(q_*)$. Summing over $V_{>N}$ yields:
   - **Linear-budget strict LRC ($\mathrm{ML}(V) > \frac{1}{N}$)** for arbitrary unbounded speed sets missing any $q_* < N/2$ with $k \le \frac{\varphi(q_*)}{q_*} \cdot \frac{N - 2 q_*}{4}$ (extending two-entry prohibitions to arbitrary $k = \Omega(N / \ln\ln N)$, widening the prime forbidden range from $N/10$ to $\frac{N}{2} - O(k)$, and requiring no assumption on $V_{\le N}$);
   - **Multi-entry Goddyn–Wong acceleration rigidity** above $N/2$: forcing $m < \frac{N}{N - q_* - 2 k q_*/\varphi(q_*)}$ (recovering the exact Goddyn–Wong ceiling $m \le \frac{N}{N - q_*}$ at $k = 1$, forcing $2 q_* \in V_{>N}$ for $q_* \in (\frac{N}{2}, \frac{2}{3} N - 2 k \frac{q_*}{\varphi(q_*)}]$, and ruling out shared minimal multiples $v_{r_1} = v_{r_2}$ for missing pairs $r_1 < r_2$ away from $N$).
2. **Exact Boundary-Endpoint Bridges $T_+(q_*)$ (Theorems 3–4):** All the way up to $q_* = \lfloor N/2 \rfloor$ **inclusive** (even where $N - 2 q_* = 0$), escaping the $\varphi(q_*)$ boundary points $t_+(a/q_*) = \frac{a}{q_*} + \frac{1}{N v_{q_*}}$ forces each bridging speed $w \in V_{>N}$ to satisfy $w \ge m(N d - q_*)$ ($d = \gcd(w, q_*)$) while covering at most $\frac{\varphi(q_*)}{\varphi(q_*/d)}$ boundary points. Locking Theorems 2 and 3 together eliminates the gap near $N/2$ completely for bounded speeds $\max V \le 3 N - 1$, proving **complete half-interval rigidity** $\{1, \dots, \lfloor N/2 \rfloor\} \subseteq V$ whenever $k \le \frac{N}{6} \min_{1 \le q \le \lfloor N/2 \rfloor} \frac{\varphi(q)}{q}$ (and forcing all primes $p \le \lfloor N/2 \rfloor$ into $V$ whenever $\max V \le \frac{3}{2} N - 3$ for every $N \ge 6$).

---

## 2. Theorem 1 — Universal $\mathcal{F}_N$-Moat Isolation, Entry-Threshold Law, and Moat-Capacity Bounds

### Statement

Let $N \ge 3$, $V \subset \mathbb{Z}_{>0}$ with $|V| = N - 1$, and $q_* \in \{1, \dots, N - 1\} \setminus V$. Suppose $q_* \in Q(V)$ with minimal multiple $v_{q_*} = m q_* \in V$ ($m \in \mathbb{Z}_{\ge 2}$) satisfying
$$q_* \;<\; \left(1 - \frac{1}{m}\right) N \qquad \Longleftrightarrow \qquad (m - 1) N - m q_* \;>\; 0.$$
Set
$$R_{\mathrm{in}} \;:=\; \frac{1}{m N q_*}, \qquad R_{\mathrm{out}} \;:=\; \frac{N - q_*}{N^2 q_*}, \qquad L \;:=\; R_{\mathrm{out}} - R_{\mathrm{in}} \;=\; \frac{(m - 1) N - m q_*}{m N^2 q_*} \;>\; 0,$$
and define the open right-moat union on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$:
$$M_+(q_*) \;:=\; \bigsqcup_{a \in (\mathbb{Z}/q_*\mathbb{Z})^\times} M_+(a/q_*), \qquad M_+(a/q_*) \;:=\; \left(\frac{a}{q_*} + R_{\mathrm{in}},\;\; \frac{a}{q_*} + R_{\mathrm{out}}\right).$$
Then:

1. **($\mathcal{F}_N$-Moat Isolation):** The $\varphi(q_*)$ intervals $M_+(a/q_*)$ are pairwise disjoint (with total Lebesgue measure $\mu(M_+(q_*)) = \varphi(q_*) L$), and for **every** internal speed $v \in V$ with $v \le N$,
   $$\overline{B}(v; 1/N) \cap M_+(q_*) \;=\; \emptyset.$$
   (By $t \mapsto -t$ symmetry, the identical statement holds for the left-moat union $M_-(q_*)$.)

2. **(Exact Entry-Threshold Law):** Let $w \in V$ be any speed such that $\overline{B}(w; 1/N) \cap M_+(q_*) \ne \emptyset$ (so automatically $w > N$ by (1)). Put $d := \gcd(w, q_*)$ and $q' := q_* / d$. Then
   $$w \;>\; \frac{N q_* (N - q')}{q' (N - q_*)} \;=\; N d \cdot \frac{N - q'}{N - q_*} \;\ge\; N d.$$
   In particular, $\gcd(w, q_*) < w / N$; hence if $w \le 2 N$, then $\gcd(w, q_*) = 1$.

3. **(Universal Moat-Capacity Inequalities):** For **every** speed $w \in V$ satisfying $\overline{B}(w; 1/N) \cap M_+(q_*) \ne \emptyset$ (with $d = \gcd(w, q_*)$, $q' = q_*/d$), the fraction of $M_+(q_*)$ covered by $\overline{B}(w; 1/N)$ obeys the **strict** inequality
   $$\frac{\mu\big(\overline{B}(w; 1/N) \cap M_+(q_*)\big)}{\mu\big(M_+(q_*)\big)} \;<\; \frac{q'}{\varphi(q')} \cdot \max\!\left(\frac{4}{N},\;\; \frac{2(N - q_*)}{\big((1 - \frac{1}{m}) N - q_*\big)(N - q')}\right).$$
   Moreover, whenever $2 q_* \le N$, the covered fraction also satisfies the **sharpened** bound
   $$\frac{\mu\big(\overline{B}(w; 1/N) \cap M_+(q_*)\big)}{\mu\big(M_+(q_*)\big)} \;\le\; \max\!\left(\frac{q'}{\varphi(q')} \cdot \frac{4}{N + 2 q'},\;\; \min\!\left(\frac{1}{\varphi(q')},\;\; \frac{q'}{\varphi(q')} \cdot \frac{2(N - q_*)}{\big((1 - \frac{1}{m}) N - q_*\big)(N - q')}\right)\right).$$
   In particular, for every $1 \le q_* < N/2$ (unconditionally over all $m \ge 2$ and all $w \in V$ with $\overline{B}(w; 1/N) \cap M_+(q_*) \ne \emptyset$),
   $$\frac{\mu\big(\overline{B}(w; 1/N) \cap M_+(q_*)\big)}{\mu\big(M_+(q_*)\big)} \;<\; \frac{q_*}{\varphi(q_*)} \cdot \frac{4}{N - 2 q_*}.$$

### Proof

1. **Disjointness and $\mathcal{F}_N$-freeness.** Since $N \ge 3$ and $1 \le q_* \le N - 1$, $R_{\mathrm{out}} = \frac{N - q_*}{N^2 q_*} < \frac{1}{N q_*} < \frac{1}{q_*}$, whereas distinct centers $a_1/q_* \ne a_2/q_*$ have circular separation $\ge \frac{1}{q_*}$; hence the $\varphi(q_*)$ intervals $M_+(a/q_*)$ are pairwise disjoint (and even $M_+(q_*) \cap M_-(q_*) = \emptyset$ since $2 R_{\mathrm{out}} < \frac{2}{N q_*} < \frac{1}{q_*}$).
   Let $v \in V$ with $v \le N$, and consider any component arc $[\frac{j}{v} - \frac{1}{N v}, \frac{j}{v} + \frac{1}{N v}]$ of $\overline{B}(v; 1/N)$. Reduce $\frac{j}{v} = \frac{b}{r}$ with $\gcd(b, r) = 1$ and $r \mid v \le N$.
   - If $\frac{b}{r} = \frac{a}{q_*}$, then $q_* \mid v$, so $v \ge v_{q_*} = m q_*$ by definition of $v_{q_*}$. Thus $\frac{1}{N v} \le R_{\mathrm{in}}$, so $[\frac{a}{q_*} - \frac{1}{N v}, \frac{a}{q_*} + \frac{1}{N v}]$ is disjoint from the open interval $M_+(a/q_*)$.
   - If $\frac{b}{r} \ne \frac{a}{q_*}$, then $|a r - b q_*| \ge 1$. Since $r \le v \le N$,
     $$\left|\frac{a}{q_*} - \frac{b}{r}\right| - \frac{1}{N v} \;=\; \frac{|a r - b q_*|}{q_* r} - \frac{1}{N v} \;\ge\; \frac{1}{q_* r} - \frac{1}{N r} \;=\; \frac{N - q_*}{N q_* r} \;\ge\; \frac{N - q_*}{N^2 q_*} \;=\; R_{\mathrm{out}},$$
     so $[\frac{b}{r} - \frac{1}{N v}, \frac{b}{r} + \frac{1}{N v}]$ is disjoint from $M_+(a/q_*)$.

2. **Entry-Threshold Law.** Let $t = \frac{a}{q_*} + \tau \in M_+(a/q_*) \cap \overline{B}(w; 1/N)$, so $R_{\mathrm{in}} < \tau < R_{\mathrm{out}}$ and $w t = \frac{a w'}{q'} + w \tau \in \mathbb{Z} + [-\frac{1}{N}, \frac{1}{N}]$, where $w' = w / d$ satisfies $\gcd(w', q') = 1$.
   - If $q' = 1$, then $q_* \mid w$. Since $w \in V$, $w \ge v_{q_*}$, whence $w \tau > w R_{\mathrm{in}} = \frac{w}{N v_{q_*}} \ge \frac{1}{N}$. Thus $w \tau$ cannot lie in $[-\frac{1}{N}, \frac{1}{N}]$ and must satisfy $w \tau \ge 1 - \frac{1}{N}$. Therefore $w R_{\mathrm{out}} > 1 - \frac{1}{N} = \frac{N - 1}{N}$.
   - If $q' \ge 2$, let $c \in \{1, \dots, q' - 1\}$ be the unique residue with $c \equiv a w' \pmod{q'}$ (nonzero because $\gcd(a w', q') = 1$). Since $q' \le q_* \le N - 1$ and $w \tau > 0$, we have $\frac{c}{q'} + w \tau > \frac{1}{q'} > \frac{1}{N}$, so $\frac{c}{q'} + w \tau$ cannot lie in $[-\frac{1}{N}, \frac{1}{N}]$ and must reach at least $1 - \frac{1}{N}$. Since $c \le q' - 1$,
     $$w R_{\mathrm{out}} \;>\; w \tau \;\ge\; \left(1 - \frac{1}{N}\right) - \left(1 - \frac{1}{q'}\right) \;=\; \frac{N - q'}{N q'}.$$
   Both cases unify as $w R_{\mathrm{out}} > \frac{N - q'}{N q'}$; dividing by $R_{\mathrm{out}} = \frac{N - q_*}{N^2 q_*}$ gives $w > \frac{N q_*(N - q')}{q'(N - q_*)} = N d \cdot \frac{N - q'}{N - q_*} \ge N d$ (since $q' \le q_*$).

3. **Universal Moat-Capacity Inequalities.** Let $S := \mathbb{Z} + [-\frac{1}{N}, \frac{1}{N}] \subset \mathbb{R}$. Changing variables $x = w \tau$ on each moat $M_+(a/q_*)$ gives
   $$\mu\big(\overline{B}(w; 1/N) \cap M_+(a/q_*)\big) \;=\; \frac{1}{w} \int_{w R_{\mathrm{in}}}^{w R_{\mathrm{out}}} \mathbf{1}_S\!\left(\frac{a w'}{q'} + x\right) dx.$$
   Because the reduction map $(\mathbb{Z}/q_*\mathbb{Z})^\times \to (\mathbb{Z}/q'\mathbb{Z})^\times$ is a surjective homomorphism with kernel of size $\varphi(q_*)/\varphi(q')$ and multiplication by $w'$ permutes $(\mathbb{Z}/q'\mathbb{Z})^\times$, summing over $a \in (\mathbb{Z}/q_*\mathbb{Z})^\times$ yields
   $$\mu\big(\overline{B}(w; 1/N) \cap M_+(q_*)\big) \;=\; \frac{\varphi(q_*)}{\varphi(q')\, w} \int_{w R_{\mathrm{in}}}^{w R_{\mathrm{out}}} \sum_{c \in (\mathbb{Z}/q'\mathbb{Z})^\times} \mathbf{1}_S\!\left(\frac{c}{q'} + x\right) dx.$$
   Set $g(x) := \sum_{c=0}^{q'-1} \mathbf{1}_S(\frac{c}{q'} + x) \ge \sum_{c \in (\mathbb{Z}/q'\mathbb{Z})^\times} \mathbf{1}_S(\frac{c}{q'} + x)$. Then $g \ge 0$ is $\frac{1}{q'}$-periodic with period integral
   $$\int_0^{1/q'} g(x)\, dx \;=\; \sum_{c=0}^{q'-1} \int_{c/q'}^{(c+1)/q'} \mathbf{1}_S(u)\, du \;=\; \int_0^1 \mathbf{1}_S(u)\, du \;=\; \frac{2}{N}.$$
   Let $y := q' w L > 0$. Dividing by $\mu(M_+(q_*)) = \varphi(q_*) L$ gives
   $$\frac{\mu\big(\overline{B}(w; 1/N) \cap M_+(q_*)\big)}{\mu\big(M_+(q_*)\big)} \;\le\; \frac{q'}{\varphi(q')\, y} \int_{w R_{\mathrm{in}}}^{w R_{\mathrm{out}}} g(x)\, dx.$$
   - **Case $0 < y < 1$:** The integration interval has length $w L < \frac{1}{q'}$, fitting inside one period of $g$, so $\int_{w R_{\mathrm{in}}}^{w R_{\mathrm{out}}} g(x)\, dx \le \frac{2}{N}$. Hence the covered fraction is at most $\frac{2}{\varphi(q') N w L}$. Substituting the **strict** Entry-Threshold bound $w > \frac{N q_*(N - q')}{q'(N - q_*)}$ and $N^2 q_* L = (1 - \frac{1}{m}) N - q_*$ gives
     $$\frac{2}{\varphi(q')\, N w L} \;<\; \frac{q'}{\varphi(q')} \cdot \frac{2(N - q_*)}{\big((1 - \frac{1}{m}) N - q_*\big)(N - q')}.$$
     When $2 q_* \le N$, we have $\frac{2}{N} \le \frac{1}{q_*} \le \frac{1}{q'}$, so the translates of $[-\frac{1}{N}, \frac{1}{N}]$ by $\frac{1}{q'}\mathbb{Z}$ have pairwise disjoint interiors and $g(x) \le 1$ a.e.; thus also $\int_{w R_{\mathrm{in}}}^{w R_{\mathrm{out}}} g(x)\, dx \le w L$, yielding the additional cap $\frac{q'}{\varphi(q') y} \cdot w L = \frac{1}{\varphi(q')}$.
   - **Case $y \ge 1$:** Write $y = A + \theta$ with $A = \lfloor y \rfloor \in \mathbb{Z}_{\ge 1}$ and $\theta \in [0, 1)$. Splitting the interval into $A$ full periods of length $\frac{1}{q'}$ and a remainder of length $\frac{\theta}{q'} < \frac{1}{q'}$:
     - If $\theta = 0$, $\frac{1}{y} \int g = \frac{2}{N} < \frac{4}{N}$.
     - If $0 < \theta < 1$, $\frac{1}{y} \int g \le \frac{2}{N} \cdot \frac{A + 1}{A + \theta} < \frac{2}{N} \cdot \frac{A + 1}{A} \le \frac{4}{N}$.
     - When $2 q_* \le N$ ($g \le 1$ a.e.), the remainder integral is at most $\min(\frac{\theta}{q'}, \frac{2}{N})$, so
       $$\frac{1}{y}\int_{w R_{\mathrm{in}}}^{w R_{\mathrm{out}}} g(x)\, dx \;\le\; \frac{\frac{2}{N} A + \min(\frac{\theta}{q'}, \frac{2}{N})}{A + \theta} \;\le\; \frac{\frac{2}{N}(A + 1)}{A + \frac{2 q'}{N}} \;\le\; \frac{4}{N + 2 q'}$$
       (since the numerator/denominator ratio increases on $\theta \in [0, \frac{2 q'}{N}]$, decreases on $\theta \in [\frac{2 q'}{N}, 1)$, and decreases in $A \ge 1$).

   Finally, for $1 \le q_* < N/2$ and any $m \ge 2$, we have $(1 - \frac{1}{m}) N - q_* \ge \frac{N - 2 q_*}{2}$, $\frac{N - q_*}{N - q'} \le 1$, $\frac{q'}{\varphi(q')} \le \frac{q_*}{\varphi(q_*)}$ (as $q' \mid q_*$), and $\frac{4}{N - 2 q_*} > \frac{4}{N}$, giving the final unconditional strict bound $\frac{q_*}{\varphi(q_*)} \cdot \frac{4}{N - 2 q_*}$. $\square$

*(Exactness note: Across 13,895 external tuples checked in [`check_farey_moat_and_bridge_capacity.py`](check_farey_moat_and_bridge_capacity.py), the strict universal bound achieves a maximum tightness ratio of $77/82 \approx 0.9390$ at $(N, q_*, m, w) = (42, 13, 3, 1599)$, and the sharpened weak bound attains exact equality on 899 tuples — including Wills's sporadic tight set $T_1 = \{1, 3, 4, 7\}$ where $(N, q_*, m, w) = (5, 2, 2, 7)$ gives covered fraction $= 1 = 1/\varphi(2)$.)*

---

## 3. Theorem 2 — Linear-Budget Strict LRC and Multi-Entry Goddyn–Wong Acceleration Rigidity

### Statement

Let $N \ge 3$, $V \subset \mathbb{Z}_{>0}$ be **any** set of $N - 1$ distinct speeds (with arbitrary, unbounded $\max V$), and $k := |V_{>N}| = |\{v \in V : v > N\}|$.

1. **(Linear-Budget Strict LRC for Missing Small Speeds):** If there exists **any** $q_* \in \{1, \dots, \lfloor (N - 1)/2 \rfloor\} \setminus V$ such that
   $$k \;\le\; \frac{\varphi(q_*)}{q_*} \cdot \frac{N - 2 q_*}{4},$$
   then **$\mathrm{ML}(V) > \frac{1}{N}$** (the full Lonely Runner Conjecture holds strictly, and $V$ cannot be tight). In particular:
   - Missing $1$: $\mathrm{ML}(V) > \frac{1}{N}$ whenever $1 \notin V$ and $k \le \frac{N - 2}{4}$ (e.g., all $N \ge 6$ when $k = 1$).
   - Missing $2$: $\mathrm{ML}(V) > \frac{1}{N}$ whenever $2 \notin V$ and $k \le \frac{N - 4}{8}$ (all $N \ge 12$ when $k = 1$, all $N \ge 20$ when $k = 2$).
   - Missing any prime $p < N/2$: $\mathrm{ML}(V) > \frac{1}{N}$ whenever $p \notin V$ and $k \le \frac{p - 1}{p} \cdot \frac{N - 2 p}{4}$ (equivalently, $p \le \frac{N}{2} - \frac{2 k p}{p - 1}$).

2. **(Multi-Entry Goddyn–Wong Acceleration Ceiling):** Suppose $\mathrm{ML}(V) \le \frac{1}{N}$. Then for **every** missing speed $q_* \in \{1, \dots, N - 1\} \setminus V$ satisfying $k \le \frac{N}{4} \frac{\varphi(q_*)}{q_*}$ and $q_* < N - 2 k \frac{q_*}{\varphi(q_*)}$, its minimal multiple $v_{q_*} = m q_* \in V$ MUST satisfy
   $$m \;<\; \frac{N}{N - q_* - 2 k \frac{q_*}{\varphi(q_*)}}, \qquad \text{i.e.,} \qquad v_{q_*} \;<\; \frac{N q_*}{N - q_* - 2 k \frac{q_*}{\varphi(q_*)}}.$$
   In particular, for every deleted speed $q_* \in \left(\frac{N}{2},\; \frac{2}{3} N - 2 k \frac{q_*}{\varphi(q_*)}\right]$ (with $k \le \frac{N}{4} \frac{\varphi(q_*)}{q_*}$), **exact doubling $2 q_* \in V_{>N}$ is forced**. Moreover, at $k = 1$ ($N \ge 5$), for every missing $q_* \in (\frac{N}{2}, N - 2]$, $v_{q_*} = m q_*$ satisfies the exact Goddyn–Wong ceiling $m \le \frac{N}{N - q_*}$.

3. **(Distinct-Multiple Forcing Above $N/2$):** Suppose $\mathrm{ML}(V) \le \frac{1}{N}$, and let $\frac{N}{2} < r_1 < r_2 \le N - 1$ be two distinct missing integers ($r_1, r_2 \notin V$) satisfying $k \le \frac{N}{4} \frac{\varphi(r_1)}{r_1}$ and
   $$N - r_2 \;\ge\; 2 k\, \frac{r_2}{\varphi(r_1)}.$$
   Then $r_2 \nmid v_{r_1}$; in particular, $r_1$ and $r_2$ **cannot share the same minimal multiple** in $V_{>N}$.

### Proof

1. If $q_* \notin Q(V)$, then $t = 1/q_*$ satisfies $\|v/q_*\| \ge 1/q_* > 2/N > 1/N$ for all $v \in V$, so $\mathrm{ML}(V) > 1/N$. Otherwise $v_{q_*} = m q_*$ with $m \ge 2$, and $M_+(q_*)$ is nonempty and disjoint from $\bigcup_{v \in V_{\le N}} \overline{B}(v; 1/N)$ by Theorem 1(1). Let $W_+ := \{w \in V_{>N} : \overline{B}(w; 1/N) \cap M_+(q_*) \ne \emptyset\}$, so $|W_+| \le k$.
   - If $W_+ = \emptyset$, then $\mu(\bigcup_{v \in V} \overline{B}(v; 1/N) \cap M_+(q_*)) = 0 < \mu(M_+(q_*))$.
   - If $|W_+| \ge 1$, then by Theorem 1(3) each $w \in W_+$ covers strictly less than $\frac{q_*}{\varphi(q_*)} \cdot \frac{4}{N - 2 q_*}$ of $M_+(q_*)$, so
     $$\frac{\mu\big(\bigcup_{v \in V} \overline{B}(v; 1/N) \cap M_+(q_*)\big)}{\mu\big(M_+(q_*)\big)} \;<\; |W_+| \cdot \frac{q_*}{\varphi(q_*)} \cdot \frac{4}{N - 2 q_*} \;\le\; k \cdot \frac{q_*}{\varphi(q_*)} \cdot \frac{4}{N - 2 q_*} \;\le\; 1.$$
   Since $\bigcup_{v \in V} \overline{B}(v; 1/N)$ is closed and omits positive measure inside the open set $M_+(q_*)$, its complement in $M_+(q_*)$ is a nonempty open set, proving $\mathrm{ML}(V) > \frac{1}{N}$.

2. Since $\mathrm{ML}(V) \le \frac{1}{N} < \frac{1}{q_*}$, we have $q_* \in Q(V)$ and $v_{q_*} = m q_*$ ($m \ge 2$). Suppose for contradiction that $(1 - \frac{1}{m}) N - q_* \ge 2 k \frac{q_*}{\varphi(q_*)} > 0$. Then Theorem 1(3) applies (using $\frac{q'}{\varphi(q')} \le \frac{q_*}{\varphi(q_*)}$ and $\frac{N - q_*}{N - q'} \le 1$) and gives for every $w \in W_+$ a strictly smaller covered fraction than
   $$\frac{q_*}{\varphi(q_*)} \cdot \max\!\left(\frac{4}{N},\;\; \frac{2}{(1 - \frac{1}{m}) N - q_*}\right) \;\le\; \frac{1}{k},$$
   because both $k \le \frac{N}{4} \frac{\varphi(q_*)}{q_*}$ and $(1 - \frac{1}{m}) N - q_* \ge 2 k \frac{q_*}{\varphi(q_*)}$ hold. Summing over $|W_+| \le k$ leaves a nonempty open subset of $M_+(q_*)$ uncovered, contradicting $\mathrm{ML}(V) \le \frac{1}{N}$. Thus $(1 - \frac{1}{m}) N - q_* < 2 k \frac{q_*}{\varphi(q_*)}$, which rearranges to $m < \frac{N}{N - q_* - 2 k q_*/\varphi(q_*)}$. For $q_* \in (\frac{N}{2}, \frac{2}{3} N - 2 k \frac{q_*}{\varphi(q_*)}]$, this gives $m < 3$, forcing $m = 2$, i.e., $2 q_* \in V_{>N}$.
   At $k = 1$ with $N \ge 5$ and $q_* \in (\frac{N}{2}, N - 2]$: we have $V_{>N} = \{v_{q_*}\}$, so $q' = 1$ and $\frac{q'}{\varphi(q')} = 1$. If $m > \frac{N}{N - q_*}$, then $M_+(q_*)$ is nonempty. If $v_{q_*} \le \frac{N(N-1)q_*}{N - q_*}$, Theorem 1(2) forces $v_{q_*}$ to have zero intersection with $M_+(q_*)$, leaving $M_+(q_*)$ completely uncovered. If instead $v_{q_*} > \frac{N(N-1)q_*}{N - q_*}$, then $m > \frac{N(N-1)}{N - q_*} \ge N$, so $(1 - \frac{1}{m}) N - q_* > N - 1 - q_* \ge 1$; Theorem 1(3) with $q' = 1$ bounds the covered fraction strictly below $\max\!\left(\frac{4}{N},\; \frac{2(N - q_*)}{(N - 1 - q_*)(N - 1)}\right) \le \max\!\left(\frac{4}{N},\; \frac{4}{N - 1}\right) \le 1$ (since $q_* \le N - 2$ and $N \ge 5$), again contradicting $\mathrm{ML}(V) \le \frac{1}{N}$.

3. Suppose $r_2 \mid v_{r_1}$. Since $0 < r_2 - r_1$ is divisible by $\gcd(r_1, r_2)$, we have $\gcd(r_1, r_2) \le r_2 - r_1$, whence
   $$v_{r_1} \;\ge\; \mathrm{lcm}(r_1, r_2) \;=\; \frac{r_1 r_2}{\gcd(r_1, r_2)} \;\ge\; \frac{r_1 r_2}{r_2 - r_1}, \qquad m_1 := \frac{v_{r_1}}{r_1} \;\ge\; \frac{r_2}{r_2 - r_1}.$$
   Therefore
   $$\left(1 - \frac{1}{m_1}\right) N - r_1 \;\ge\; \frac{r_1}{r_2} N - r_1 \;=\; \frac{r_1(N - r_2)}{r_2} \;\ge\; 2 k\, \frac{r_1}{\varphi(r_1)},$$
   contradicting Part (2) at $q_* = r_1$. $\square$

---

## 4. Theorem 3 — Exact Boundary-Endpoint Bridge Capacity Through $q_* = \lfloor N/2 \rfloor$

Theorem 2 loses force in the narrow strip $\frac{N}{2} - O(k \frac{q_*}{\varphi(q_*)}) \le q_* \le \lfloor \frac{N}{2} \rfloor$ where the moat width shrinks. The following discrete combinatorial theorem acts directly on the boundary endpoints and holds **all the way through $q_* = \lfloor N/2 \rfloor$ inclusive** (even when $N - 2 q_* = 0$).

### Statement

Let $N \ge 3$, $V \subset \mathbb{Z}_{>0}$ with $|V| = N - 1$, and $q_* \in \{1, \dots, \lfloor N/2 \rfloor\} \setminus V$. Suppose $\mathrm{ML}(V) \le \frac{1}{N}$, so $q_* \in Q(V)$ with $v_{q_*} = m q_* \in V$ ($m \ge 2$). Define the $\varphi(q_*)$ right boundary points
$$T_+(q_*) \;:=\; \left\{t_+(a/q_*) := \frac{a}{q_*} + \frac{1}{N v_{q_*}} \;:\; a \in (\mathbb{Z}/q_*\mathbb{Z})^\times\right\} \subset \mathbb{T}.$$
Say a speed $w \in V$ **bridges** $t_+ \in T_+(q_*)$ if $\overline{B}(w; 1/N)$ contains $[t_+, t_+ + \varepsilon]$ for some $\varepsilon > 0$ (equivalently, $w t_+ \in [-\frac{1}{N}, \frac{1}{N}) \pmod 1$). Then:

1. **(Mandatory External Bridging):** Every $t_+ \in T_+(q_*)$ is bridged by at least one speed $w \in V$, and **no** internal speed $v \le N$ bridges any point of $T_+(q_*)$.
2. **(Exact Speed-Jump & Bridge-Capacity Law):** Every speed $w \in V_{>N}$ bridging at least one point of $T_+(q_*)$ satisfies (with $d := \gcd(w, q_*)$ and $q' := q_* / d$):
   $$w \;\ge\; \left(\frac{N}{q'} - 1\right) v_{q_*} \;=\; m(N d - q_*)$$
   (strictly $>$ if $\mathrm{ML}(V) < \frac{1}{N}$), and $w$ bridges **at most** $\frac{\varphi(q_*)}{\varphi(q')}$ points of $T_+(q_*)$.
3. **(Bridge-Capacity Inequality):** Summing over all external speeds,
   $$\sum_{\substack{w \in V_{>N} \\ w \ge m(N \gcd(w, q_*) - q_*)}} \frac{1}{\varphi\!\left(q_* / \gcd(w, q_*)\right)} \;\ge\; 1.$$

### Proof

1. Since $\mathrm{ML}(V) \le \frac{1}{N}$, the finite union of closed intervals $\bigcup_{v \in V} \overline{B}(v; 1/N)$ covers $\mathbb{T}$. By the pigeonhole principle along $t_+ + \varepsilon_j$ ($\varepsilon_j \downarrow 0$), some single component arc $[\frac{b}{r} - \frac{1}{N w}, \frac{b}{r} + \frac{1}{N w}]$ of some $w \in V$ contains $[t_+, t_+ + \varepsilon_0]$ for some $\varepsilon_0 > 0$. As $t$ increases across $[t_+, t_+ + \varepsilon_0]$, $w t$ increases strictly, forcing $w t_+ \in [-\frac{1}{N}, \frac{1}{N}) \pmod 1$ and $\frac{b}{r} \ne \frac{a}{q_*}$ (since $\frac{b}{r} = \frac{a}{q_*}$ implies $q_* \mid w \implies w \ge v_{q_*} \implies \frac{a}{q_*} + \frac{1}{N w} \le t_+$).
   Suppose $w \le N$; then $r \le w \le N$ and $|a r - b q_*| \ge \gcd(q_*, r)$. Comparing half-widths against $|\frac{a}{q_*} - \frac{b}{r}|$:
   $$q_* r\left(\frac{1}{N v_{q_*}} + \frac{1}{N w}\right) \;\le\; \frac{r}{2 N} + \frac{q_*}{N}.$$
   - If $q_* < N/2$: $\frac{r}{2 N} + \frac{q_*}{N} \le \frac{1}{2} + \frac{N - 1}{2 N} < 1 \le |a r - b q_*|$.
   - If $q_* = N/2$ ($N \ge 4$ even) and $r < N$: $\frac{r}{2 N} + \frac{q_*}{N} \le \frac{N - 1}{2 N} + \frac{1}{2} < 1 \le |a r - b q_*|$.
   - If $q_* = N/2$ ($N \ge 4$ even) and $r = N$: $\gcd(q_*, r) = N/2 \ge 2$, while $\frac{r}{2 N} + \frac{q_*}{N} = 1 < 2 \le |a r - b q_*|$.
   In every case, the closed arcs are strictly disjoint, contradicting $t_+ \in [\frac{b}{r} - \frac{1}{N w}, \frac{b}{r} + \frac{1}{N w}]$. Hence $w > N$.

2. Let $w \in V_{>N}$ bridge $t_+(a/q_*)$, with $d = \gcd(w, q_*)$, $q' = q_*/d$, $w' = w/d$, and $\eta := \frac{w}{N v_{q_*}}$. Then
   $$w t_+(a/q_*) \;=\; \frac{a w'}{q'} + \eta \;\in\; \left[-\frac{1}{N},\; \frac{1}{N}\right) \pmod 1.$$
   - If $q' = 1$ ($q_* \mid w$): since $w \in V$, $w \ge v_{q_*}$, so $\eta \ge \frac{1}{N}$. Because $\frac{a w'}{q'} \in \mathbb{Z}$, $\eta \notin [-\frac{1}{N}, \frac{1}{N})$, forcing $\eta \ge 1 - \frac{1}{N}$, i.e., $w \ge (N - 1) v_{q_*} = m(N d - q_*)$.
   - If $q' \ge 2$: let $c \in \{1, \dots, q' - 1\}$ with $c \equiv a w' \pmod{q'}$. Since $q' \le q_* \le N/2$, $\frac{c}{q'} + \eta > \frac{1}{q'} \ge \frac{2}{N} > \frac{1}{N}$, forcing $\frac{c}{q'} + \eta \ge 1 - \frac{1}{N}$. Since $c \le q' - 1$, $\eta \ge \frac{1}{q'} - \frac{1}{N}$, i.e., $w \ge (\frac{N}{q'} - 1) v_{q_*} = m(N d - q_*)$. (If $\mathrm{ML}(V) < \frac{1}{N}$, open arcs give $w t_+ \in (-\frac{1}{N}, \frac{1}{N}) \pmod 1$, making both inequalities strict.)

   For the capacity bound: $w$ bridges $t_+(a/q_*)$ iff $c \equiv a w' \pmod{q'}$ satisfies $\frac{c}{q'} \in [-\eta - \frac{1}{N},\; -\eta + \frac{1}{N}) \pmod 1$. Because $N \ge 3$ and $q' \le q_* \le \frac{N}{2}$, distinct points $\frac{c_1}{q'} \ne \frac{c_2}{q'}$ on $\mathbb{R}/\mathbb{Z}$ have circular distance $\ge \frac{1}{q'} \ge \frac{2}{N}$, while the target arc is half-open of length $\frac{2}{N} \le \frac{2}{3} < 1$. Hence **at most one** residue $c \in (\mathbb{Z}/q'\mathbb{Z})^\times$ lies in the target arc. Since $a \mapsto a w' \bmod q'$ is $\frac{\varphi(q_*)}{\varphi(q')}$-to-one on $(\mathbb{Z}/q_*\mathbb{Z})^\times$, $w$ bridges at most $\frac{\varphi(q_*)}{\varphi(q')}$ points of $T_+(q_*)$.

3. Every one of the $\varphi(q_*)$ points of $T_+(q_*)$ is bridged by at least one eligible $w \in V_{>N}$; summing the capacity upper bounds and dividing by $\varphi(q_*)$ gives (3). $\square$

*(Exact saturation check: On all three sporadic Wills tight sets — $T_1 = \{1,3,4,7\}$ at $q_* = 2$, $T_2 = \{1,3,4,5,9\}$ at $q_* = 2$, and $\{1,4,5,6,7,11,13\}$ at $q_* \in \{2, 3\}$ — the bridge-capacity sum in Theorem 3(3) equals **exact $1$**.)*

---

## 5. Theorem 4 — Complete Half-Interval Rigidity for Bounded Speeds ($\max V \le 3 N - 1$)

Locking Theorem 2(1) (small $q_*$) and Theorem 3 (large $q_* \le \lfloor N/2 \rfloor$) together eliminates the gap near $N/2$ completely for every speed set with $\max V \le 3 N - 1$.

### Statement

Let $N \ge 3$, $V \subset \mathbb{Z}_{>0}$ with $|V| = N - 1$, $M := \max V$, and $k := |V_{>N}|$. Suppose $\mathrm{ML}(V) \le \frac{1}{N}$.

1. **(Coprime Tail-Packing Law for $M \le 3 N - 1$):** If $M \le 3 N - 1$, then for **every** missing integer $q_* \in \{1, \dots, \lfloor N/2 \rfloor\} \setminus V$, every speed bridging $T_+(q_*)$ is coprime to $q_*$, lies in $[\max(N + 1,\; 2(N - q_*)),\; M]$, and bridges at most one point of $T_+(q_*)$. Consequently:
   $$k \;\ge\; \big|\big\{w \in V \;:\; \max\!\big(N + 1,\; 2(N - q_*)\big) \le w \le M,\;\; \gcd(w, q_*) = 1\big\}\big| \;\ge\; \varphi(q_*).$$
   In particular:
   - If $M < 2 N$, then **every** integer in $\{1, \dots, \min(\lfloor N/2 \rfloor,\; N - \lfloor M/2 \rfloor - 1)\}$ lies in $V$.
   - If $M \le \frac{3}{2} N - 3$ ($N \ge 6$), then **every prime** $p \le \lfloor N/2 \rfloor$ lies in $V$ (valid for all $N \ge 6$ with no asymptotic threshold).

2. **(Complete Half-Interval Rigidity):** If $M \le 3 N - 1$, then for **every** missing $q_* \in \{1, \dots, \lfloor N/2 \rfloor\} \setminus V$,
   $$k \;>\; \frac{N}{6} \cdot \frac{\varphi(q_*)}{q_*}.$$
   Consequently, whenever $M \le 3 N - 1$ and
   $$k \;\le\; \frac{N}{6} \cdot \min_{1 \le q \le \lfloor N/2 \rfloor} \frac{\varphi(q)}{q}$$
   (in particular, $k \le \lfloor \frac{N}{6} \min_{q \le \lfloor N/2 \rfloor} \frac{\varphi(q)}{q} \rfloor = \Omega(\frac{N}{\ln\ln N})$), **not a single integer in $\{1, 2, \dots, \lfloor N/2 \rfloor\}$ can be missing from $V$** — i.e., if $\{1, \dots, \lfloor N/2 \rfloor\} \not\subseteq V$, then $\mathrm{ML}(V) > \frac{1}{N}$.

### Proof

1. Let $q_* \in \{1, \dots, \lfloor N/2 \rfloor\} \setminus V$, and let $w \in V_{>N}$ bridge a point of $T_+(q_*)$ with $d = \gcd(w, q_*)$. By Theorem 3(2), $w \ge m(N d - q_*) \ge 2(N d - q_*)$. If $d \ge 2$, then since $q_* \le N/2$,
   $$w \;\ge\; 2(2 N - q_*) \;=\; 4 N - 2 q_* \;\ge\; 3 N \;>\; M,$$
   impossible. Therefore $d = 1$ ($\gcd(w, q_*) = 1$), $q' = q_*$, $w \ge \max(N + 1,\; 2(N - q_*))$, and by Theorem 3(2) each such $w$ bridges at most $\varphi(q_*)/\varphi(q_*) = 1$ point of $T_+(q_*)$. Covering all $\varphi(q_*)$ points of $T_+(q_*)$ forces at least $\varphi(q_*)$ such speeds in $V$, all of which belong to $V_{>N}$, giving the tail-packing inequality.
   - If $M < 2(N - q_*)$, i.e., $q_* \le N - \lfloor M/2 \rfloor - 1$, the interval $[2(N - q_*), M]$ is empty while $\varphi(q_*) \ge 1$, contradiction.
   - If $M \le \frac{3}{2} N - 3$ ($N \ge 6$) and $q_* = p \le \lfloor N/2 \rfloor$ is prime, the interval $[\max(N + 1, 2(N - p)), M]$ contains at most $M - 2(N - p) + 1 \le 2 p - \frac{N}{2} - 2 \le p - 2 < p - 1 = \varphi(p)$ integers, contradiction.

2. Let $q_* \in \{1, \dots, \lfloor N/2 \rfloor\} \setminus V$.
   - If $q_* \le N/6$ (so $2 q_* < N$): Theorem 2(1) gives $k > \frac{\varphi(q_*)}{q_*} \cdot \frac{N - 2 q_*}{4} \ge \frac{N}{6} \cdot \frac{\varphi(q_*)}{q_*}$ (strictly $>$ by Theorem 2(1)).
   - If $q_* > N/6$ (including $q_* = N/2$): Part (1) gives $k \ge \varphi(q_*) = q_* \cdot \frac{\varphi(q_*)}{q_*} > \frac{N}{6} \cdot \frac{\varphi(q_*)}{q_*}$.
   Thus $k > \frac{N}{6} \cdot \frac{\varphi(q_*)}{q_*} \ge \frac{N}{6} \min_{1 \le q \le \lfloor N/2 \rfloor} \frac{\varphi(q)}{q}$ in every case. $\square$

---

## 6. Exact Verification Summary (`REPRODUCED` / `OBSERVED`)

Running `python3 -W error research/dec13-farey-moat-bridge-capacity/check_farey_moat_and_bridge_capacity.py` certifies in $< 6$ seconds (100% exact integer / `Fraction` arithmetic):

| Check | Exact Scope Certified | Result |
|---|---|---|
| Check 1 (Thm 1) | 928 internal ($v \le N$) exact-zero moat checks; 13,895 external ($w > N$) tuples (8,863 nonzero) | All exact-zero / entry-threshold / strict & sharpened bounds pass; max strict ratio $77/82 \approx 0.9390$; 899 sharp equalities |
| Check 2 (Thm 2) | 8 tight benchmarks (Wills $T_1, T_2$, 2-swap $N=8$; Goddyn–Wong $N=8, 14, 32$ ($m=2,3$) & 2-entry $N=74$); 220 sets at $(N=6, 1 \notin V, k=1)$; 68 sets at $(N=12, 2 \notin V, k=1)$; $N=32, r=30, m=17$; 25 distinct-multiple sets at $N=20$ | All 8 tight benchmarks confirmed tight & consistent; all $220 + 68 + 1 + 25 = 314$ Theorem 2 predictions strictly $> 1/N$ |
| Check 3 (Thm 3) | 6,712 boundary-bridge tuples ($N \le 30$, including $q_* = \lfloor N/2 \rfloor$) + Wills $T_1, T_2$, 2-swap | Zero hits for $w \le N$ or $w < m(Nd - q_*)$; hits $\le \varphi(q_*)/\varphi(q')$; exact saturation ($= 1$) on all 3 Wills tight sets |
| Check 4 (Thm 4) | Half-interval budgets $N \in \{10, 20, 50, 100, 200, 500, 1000\}$ + exhaustive $N = 10, \max V \le 12$ (all 136 subsets missing $2, 3,$ or $5$) | $N = 100$: $k \le 4$ (closed-form), $k \le 5$ (pointwise); $N = 1000$: $k \le 38$ (closed-form), $k \le 46$ (pointwise); all 136 sets at $N = 10$ strictly $> 1/10$ |

---

## 7. Scope and Open Frontier

- **What this settles (as `HYPOTHESIS` proof candidates):** Completely elementary, effective-for-all-$N$ structural rigidity for missing speeds $q_* < N/2$ (unbounded speeds, linear external budget $k = \Omega(N/\ln\ln N)$), forced small multiples above $N/2$ (multi-entry Goddyn–Wong rigidity for arbitrary $k$), and complete half-interval rigidity $\{1, \dots, \lfloor N/2 \rfloor\} \subseteq V$ for $\max V \le 3 N - 1$ and $k \le \frac{N}{6} \min_{q \le \lfloor N/2 \rfloor} \frac{\varphi(q)}{q}$.
- **What remains open:**
  1. Speed sets with **large external budget** $k = \Theta(N)$ (e.g., $k \approx N/2$ or $k = N - 1$ where all speeds exceed $N$) — here $M_+(q_*)$ can in principle be covered by $\Omega(N)$ external speeds, and one must combine moat capacities across *multiple* missing $q_*$ simultaneously or couple with deduplicated density $S(V)$ and spillover bounds.
  2. Speed sets with $\{1, \dots, \lfloor N/2 \rfloor\} \subseteq V$ and missing speeds exclusively in $(\frac{N}{2}, N - 1]$ (where genuine Goddyn–Wong tight multi-accelerations live, such as $N = 74, \{70, 72\} \mapsto \{140, 144\}$).
  3. Independent human mathematical review of Theorems 1–4 before promoting their claim status from `HYPOTHESIS`.
