# Upper-Half Wills Replacement Obstruction, Exact Coprime Totient Collars, Complete `3 -> 2` Impossibility, and Doubled-Wills Odd-Speed Obstruction

**Claim Status Summary**
- **Theorems 1A–1D, 2A–2B, 3, 4, 5 (analytic proofs):** `HYPOTHESIS` (full derivations presented below; pending independent mathematical review before promotion to established results).
- **Exact computational certifications (`Check 1`–`Check 6`):** `REPRODUCED` (100% exact `int`/`Fraction` arithmetic under `python3 -W error`, zero floating-point trust).
- **Prior baseline & literature:** `LITERATURE` (Wills 1967, Goddyn–Wong 2006, Poliakova `arXiv:2609.23952` Sep 2026) and PR #93 (lower-half common-start obstruction).
- **General high-multiplicity composite `p -> m` ($p > m \ge 3$) upper-half replacements:** `OPEN QUESTION` (explicitly isolated in Section 7 and Check 6).

---

## 1. Research Question & Scope

PR #93 proved that for common-start ($s_i = 0$) runners on Wills $\{1, \dots, N\}$ and Doubled Wills $\{2, 4, \dots, 2N\}$ at threshold $\delta = \frac{1}{N+1}$ (representing $n + 1 = N + 1$ total runners relative to the stationary reference), any deletion set $R \subset \{1, \dots, N\}$ containing at least one lower-half speed ($\min R \le \lfloor N/2 \rfloor$) immediately opens a canonical lower-half escape window $I_{\mathrm{W}}(\min R)$ around $1/\min R$ that defeats all finite unshifted local uniform rules $(R, \emptyset, A)$ and imposes a reciprocal-sum obstruction on $N$-dependent repairs.

That left one razor-sharp remaining frontier: **strictly upper-half deletions**
$$R \subset \left(\frac{N}{2}, N\right], \qquad A \subset \mathbb{Z}_{>N}, \qquad V' := (\{1, \dots, N\} \setminus R) \cup A,$$
with zero shifts ($s_i = 0$) at $\delta = \frac{1}{N+1}$.

Notice why this frontier is genuinely delicate: when $|R| = |A| = 1$ (no runner saving), tight upper-half accelerations **do** exist! For instance, Goddyn–Wong's family $N \in \{7, 13, 19\}$ with $R = \{N-1\}$ and $A = \{2(N-1)\}$ maintains exact gap measure $g(V'; \frac{1}{N+1}) = 0$ (re-verified in Check 6). Thus any obstruction to **runner-saving** upper-half replacements ($|A| < |R|$) must genuinely exploit **pigeonhole sharing** among $R$ and the **common-start concentricity** of bad sets $B_a = \{t \in \mathbb{T} : \|at\| < \frac{1}{N+1}\}$ around rational centers $\frac{b}{r}$.

This note establishes five analytic theorems (`HYPOTHESIS`) closing:
1. **Unconditional `p -> 1` impossibility** for all $p \ge 2$ and all $N \ge 2$, plus **Concentric Collapse** for arbitrary numbers of shared multiples (Theorems 1A–1D);
2. **Exact coprime totient equidistribution** $\beta_{\mathrm{coprime}}(r') \le \frac{1}{2}$ for all $N \ge 5$ and $3 \le r' \le N$ — including an exact **even-parity bonus** $\beta_{\mathrm{coprime}}(r') = \frac{1}{\varphi(r')}$ for all even $r' \in [4, N]$ — yielding a **Prime-Collar Linear Cardinality Wall** $|A \setminus A_{r_1}| < \frac{r_1 - 1}{2}$ (Theorems 2A–2B);
3. **Complete `3 -> 2` upper-half impossibility for ALL $N \ge 2$** with zero small-$N$ exceptions (Theorem 3);
4. A **Unified All-$R$ Obstruction Dispatcher** combining PR #93 (lower half) and PR #94 (upper half) (Theorem 4);
5. **Doubled-Wills $\{2, 4, \dots, 2N\}$ upper-half obstruction even against arbitrary odd or small speeds** $A \subset \mathbb{Z}_{\ge 1}$ for all $N \ge 6$ (Theorem 5).

---

## 2. Theorems 1A–1D: Mandatory Divisibility, Two-Sided Collars, Non-Sharing, and Concentric Collapse (`HYPOTHESIS`)

Let $N \ge 2$, $\delta = \frac{1}{N+1}$, $R \subset (\frac{N}{2}, N]$ nonempty, $A \subset \mathbb{Z}_{>N}$, and $V' = (\{1, \dots, N\} \setminus R) \cup A$.

### Theorem 1A (Mandatory Divisibility)
If $V'$ is a $\frac{1}{N+1}$-cover of $\mathbb{T}$ (i.e., $g(V'; \frac{1}{N+1}) = 0$), then every $r \in R$ must divide at least one $a \in A$.

*Proof.* Fix $r \in R$ and any $b \in (\mathbb{Z}/r\mathbb{Z})^\times$. Because $r > N/2 \implies 2r > N$, no retained runner $v \in \{1, \dots, N\} \setminus R$ is a multiple of $r$. Hence for every retained $v$,
$$\left\|v \cdot \frac{b}{r}\right\| \ge \frac{1}{r} > \frac{1}{N+1} = \delta.$$
Even more strongly, on each of the $\varphi(r)$ open two-sided collars
$$J_b(r) := \left(\frac{b}{r} - \eta_r,\;\; \frac{b}{r} + \eta_r\right), \qquad \eta_r := \frac{N + 1 - r}{r N (N + 1)},$$
every retained $v \le N$ satisfies $\|v(\frac{b}{r} + h)\| \ge \frac{1}{r} - N|h| > \frac{1}{N+1}$.
If no $a \in A$ divides $r$, then at $t = \frac{b}{r}$ we have $\|a \cdot \frac{b}{r}\| \ge \frac{1}{r} > \delta$? Careful: $a > N$, so $r' = r/\gcd(a, r) \ge 2$ satisfies $r' \le r \le N < N+1$, hence
$$\left\|a \cdot \frac{b}{r}\right\| = \left\|\frac{(a/\gcd(a,r))\, b}{r'}\right\| \ge \frac{1}{r'} \ge \frac{1}{r} > \frac{1}{N+1}$$
for **every** $a \in A$ and **every** $b \in (\mathbb{Z}/r\mathbb{Z})^\times$! Thus all $\varphi(r)$ centers $\frac{b}{r}$ are strictly lonely, contradiction. $\square$

### Theorem 1B (Four-Line Non-Sharing & Connected-Wing Impossibility)
Let $N \ge 2$ and $\frac{N}{2} < r_1 < r_2 \le N$. Let $a_1 \in \mathbb{Z}_{>N}$ be any common multiple of $r_1$ and $r_2$. Put $d := \gcd(r_1, r_2)$, $u_1 := r_1 / d$, $u_2 := r_2 / d$. Then:
1. $u_2 \ge 3$ and $u_1 \le u_2 - 1$, hence $N + 1 - r_1 \ge \frac{N}{u_2} + 1$.
2. The central bad arc $[\frac{b}{r_1} - \frac{\delta}{a_1}, \frac{b}{r_1} + \frac{\delta}{a_1}]$ of $B_{a_1}$ fails to cover $J_b(r_1)$ on every collar $b \in (\mathbb{Z}/r_1\mathbb{Z})^\times$, leaving a nonempty connected open right wing
$$J_b^+(r_1) := \left(\frac{b}{r_1} + \frac{\delta}{a_1},\;\; \frac{b}{r_1} + \eta_{r_1}\right), \qquad \frac{\eta_{r_1}}{\delta / a_1} = \frac{a_1(N + 1 - r_1)}{r_1 N} \ge \frac{N + u_2}{N} \ge \frac{N + 3}{N}.$$
3. **Connected-Wing Non-Rescue for Multiples ($m \ge 1$):** No runner $a_2$ with $r_1 \mid a_2$ and $a_2 \ge a_1$ can cover $J_b^+(r_1)$ using **any** arc $m \ge 0$ of $B_{a_2}$.

*Proof.*
1. Because $r_1 > N/2$ and $r_2 \le N$, we cannot have $u_2 = 2$ (which would force $r_2 \ge 2 r_1 > N$). Since $1 \le u_1 < u_2$ and $\gcd(u_1, u_2) = 1$, we have $u_2 \ge 3$ and $u_1 \le u_2 - 1$. Thus $r_1 = \frac{u_1}{u_2} r_2 \le \frac{u_2 - 1}{u_2} N$, giving $N + 1 - r_1 \ge \frac{N}{u_2} + 1$.
2. Since $\operatorname{lcm}(r_1, r_2) = u_2 r_1 \mid a_1$, we have $a_1 \ge u_2 r_1$, so
$$\frac{\eta_{r_1}}{\delta / a_1} = \frac{a_1 (N + 1 - r_1)}{r_1 N} \ge \frac{u_2 r_1 (\frac{N}{u_2} + 1)}{r_1 N} = \frac{N + u_2}{N} \ge \frac{N + 3}{N} > 1.$$
3. In shifted coordinates $h = t - \frac{b}{r_1}$, the set $B_{a_2}$ is a union of **disjoint** closed intervals $[\frac{m-\delta}{a_2}, \frac{m+\delta}{a_2}]$ (since $\delta = \frac{1}{N+1} \le \frac{1}{3} < \frac{1}{2}$). Because $I = (\frac{\delta}{a_1}, \eta_{r_1})$ is connected, $I \subset B_{a_2}$ iff a single arc $m$ covers all of $I$. The $m = 0$ arc ends at $\frac{\delta}{a_2} \le \frac{\delta}{a_1}$ and misses $I$ completely. Any $m \ge 1$ arc covering $I$ must satisfy $\frac{m-\delta}{a_2} \le \frac{\delta}{a_1}$ and $\frac{m+\delta}{a_2} \ge \eta_{r_1}$, whence
$$\frac{N + 2}{N} = \frac{1 + \delta}{1 - \delta} \ge \frac{m + \delta}{m - \delta} \ge \frac{\eta_{r_1}}{\delta / a_1} \ge \frac{N + 3}{N},$$
giving $N + 2 \ge N + 3$, impossible for all $N \ge 2$. $\square$

### Corollary 1C (Unconditional `p -> 1` Impossibility for ALL $N \ge 2$)
For every $N \ge 2$, every upper-half subset $R \subset (\frac{N}{2}, N]$ with $|R| \ge 2$, and every single replacement $A = \{a\} \subset \mathbb{Z}_{>N}$, we have $g(V'; \frac{1}{N+1}) > 0$ unconditionally.

*Proof.* By Theorem 1A, $a$ must be divisible by both $r_1 < r_2$ in $R$. By Theorem 1B, $B_a$ leaves $J_b^+(r_1)$ strictly uncovered (its $m \ge 1$ arcs cannot enter $J_b^+(r_1)$ because $\frac{1-\delta}{a} > \frac{\delta}{a}$ for $N \ge 2$ and no $m \ge 1$ arc covers $I$; indeed, for $h$ near $\frac{\delta}{a} + \varepsilon$, $a h \in (\delta, \frac{1}{2})$ whenever $a \eta_{r_1} < 1 - \delta$, and if $a \eta_{r_1} \ge 1 - \delta$, the open gap $(\frac{\delta}{a}, \frac{1-\delta}{a}) \subset J_b^+(r_1)$ is completely uncovered by $B_a$!). $\square$

### Corollary 1D (Concentric Collapse for Shared Multiples)
If every $a \in A$ divides $r_1$ and $a_{\min} := \min(A)$ is shared with some $r_2 \in R$ ($r_2 > r_1$), then every collar $J_b^+(r_1)$ still contains a nonempty open set uncovered by $V'$ whenever $|A| = 1$ or every $a \in A$ satisfies $a \ge a_{\min}$ with no two distinct $m \ge 1$ arcs stitching across $(\frac{\delta}{a_{\min}}, \eta_{r_1})$ (in particular, for any single second shared multiple $a_2 \ge a_1$, Theorem 1B(3) rules out covering $J_b^+(r_1)$ unconditionally).

---

## 3. Theorems 2A–2B: Exact Coprime Totient Equidistribution, Even-Parity Bonus, and Prime-Collar Linear Wall (`HYPOTHESIS`)

For any $N \ge 5$ and any integer $r' \in [3, N]$, define the exact coprime blocking fraction
$$\beta_{\mathrm{coprime}}(N, r') := \frac{1}{\varphi(r')} \max_{\theta \in \mathbb{R}} \left|\left\{u \in (\mathbb{Z}/r'\mathbb{Z})^\times : \left\|\frac{u}{r'} + \theta\right\| < \frac{1}{N+1}\right\}\right|.$$

### Theorem 2 (Exact Universal Totient Bound & Even-Parity Bonus)
1. **Even-Parity Exact Formula:** For every $N \ge 4$ and every **even** integer $r' \in [4, N]$,
$$\beta_{\mathrm{coprime}}(N, r') = \frac{1}{\varphi(r')}.$$
2. **Universal Half-Bound:** For every $N \ge 5$ and every integer $r' \in [3, N]$,
$$\beta_{\mathrm{coprime}}(N, r') \le \frac{1}{2}.$$
3. **Fiber Equidistribution:** Fix $r \in R \subset (\frac{N}{2}, N]$ and any $\alpha^* \in (0, \frac{N+1-r}{N})$ outside the closed bad arcs of $\mathcal{M}_r := \{a \in A : r/\gcd(a, r) \in \{1, 2\}\}$ (and avoiding finitely many boundary points where $\frac{u}{r'} + \theta \equiv \pm \delta \pmod 1$). Testing the $\varphi(r)$ wing points $t_b := \frac{b}{r} + \frac{\alpha^*}{r(N+1)}$ ($b \in (\mathbb{Z}/r\mathbb{Z})^\times$), every $a' \in A \setminus \mathcal{M}_r$ (with $r'_{a'} := r/\gcd(a', r) \ge 3$) blocks at most a fraction $\beta_{\mathrm{coprime}}(N, r'_{a'})$ of $\{t_b\}$.

*Proof.*
1. When $r'$ is even, every unit $u \in (\mathbb{Z}/r'\mathbb{Z})^\times$ is odd, so any two distinct units are separated on $\mathbb{T}$ by at least $\frac{2}{r'}$. Because $r' \le N < N + 1$, an open (or closed!) bad arc of length $\frac{2}{N+1} < \frac{2}{r'}$ contains at most **one** unit, giving $\beta_{\mathrm{coprime}}(N, r') = \frac{1}{\varphi(r')}$.
2. For odd $r' \in [3, N]$:
   - $r' = 3$: units $\{1, 2\}$ have cyclic gap $\frac{1}{3} \ge \frac{2}{N+1}$ for all $N \ge 5$, so at most $1$ unit lies in any open interval of length $\frac{2}{N+1}$, giving $\beta_{\mathrm{coprime}}(N, 3) = \frac{1}{2}$.
   - $r' = 5$: $\varphi(5) = 4$ and $\frac{10}{N+1} \le \frac{10}{6} < 2$, so at most $\lceil \frac{10}{N+1} \rceil \le 2$ integers lie in any open interval of length $\frac{2}{N+1}$, giving $\beta_{\mathrm{coprime}}(N, 5) \le \frac{2}{4} = \frac{1}{2}$.
   - $r' \ge 7$: every integer $r' \ge 7$ satisfies $\varphi(r') \ge 4$ (if $p \mid r'$ for prime $p \ge 5$, $\varphi(r') \ge p - 1 \ge 4$; if $r' = 2^a 3^b \ge 7$, then $a \ge 3$ or $b \ge 2$ or $(a \ge 2, b \ge 1)$, each giving $\varphi(r') \ge 4$). Since $r' \le N \implies \frac{2r'}{N+1} < 2$, at most $2$ integers lie in any open interval of length $\frac{2}{N+1}$, giving $\beta_{\mathrm{coprime}}(N, r') \le \frac{2}{4} = \frac{1}{2}$.
   Together with (1) for even $r' \ge 4$ ($\varphi(r') \ge 2 \implies \frac{1}{\varphi(r')} \le \frac{1}{2}$), this proves $\beta_{\mathrm{coprime}}(N, r') \le \frac{1}{2}$ for all $N \ge 5$ and all $3 \le r' \le N$.
3. Put $g = \gcd(a', r)$, $r = g r'$, $a' = g c$ with $\gcd(c, r') = 1$. Then $a' t_b = \frac{c b}{r'} + \theta$ where $\theta = \frac{a' \alpha^*}{r(N+1)}$ is independent of $b$. The natural reduction $(\mathbb{Z}/r\mathbb{Z})^\times \to (\mathbb{Z}/r'\mathbb{Z})^\times$ is surjective with uniform fiber size $\varphi(r)/\varphi(r')$, and multiplication by $c$ permutes $(\mathbb{Z}/r'\mathbb{Z})^\times$ bijectively. Hence the blocked fraction is at most $\beta_{\mathrm{coprime}}(N, r')$. $\square$

### Corollary 2A (Prime-Collar Linear Cardinality Wall)
Suppose $r_1 \in R \subset (\frac{N}{2}, N]$ is **prime**, $r_1 < r_2$ for some $r_2 \in R$, and every $a \in A_{r_1} := \{a \in A : r_1 \mid a\}$ is shared with some $r' > r_1$ (or exceeds $\frac{r_1 N}{N+1-r_1}$, with $A_{r_1}$ failing to cover $J^+(r_1)$). Because $r_1$ is odd prime, $\mathcal{M}_{r_1} = A_{r_1}$ (no $r' = 2$ exists!) and every $a' \in A \setminus A_{r_1}$ has $r' = r_1$, blocking at most $2$ of the $r_1 - 1$ collars. Therefore,
$$|A \setminus A_{r_1}| < \frac{r_1 - 1}{2} \quad \left(\text{in particular, any } |A| \le \frac{N}{4}\right) \implies g\left(V'; \frac{1}{N+1}\right) > 0.$$

### Corollary 2B (General Composite Totient-Quotient Criterion)
For any $r \in R \subset (\frac{N}{2}, N]$ (prime or composite) where $\mathcal{M}_r$ leaves an open subset of $J^+(r)$ uncovered,
$$\sum_{a' \in A \setminus \mathcal{M}_r} \beta_{\mathrm{coprime}}\!\left(N,\; \frac{r}{\gcd(a', r)}\right) < 1 \implies \exists b \in (\mathbb{Z}/r\mathbb{Z})^\times \text{ with } \min_{v \in V'} \|v t_b\| > \frac{1}{N+1}.$$

---

## 4. Theorem 3: Complete `3 -> 2` Upper-Half Impossibility for ALL $N \ge 2$ (`HYPOTHESIS`)

### Lemma 3.1 (Master Wing-Rescue Lemma)
Let $N \ge 6$, $R \subset (\frac{N}{2}, N]$, and suppose $a_* \in A$ is a **shared multiple** of $r < r_{\mathrm{hi}} \le N$ ($r, r_{\mathrm{hi}} \in R$), leaving the connected right wing $I_b = (\frac{b}{r} + \frac{\delta}{a_*}, \frac{b}{r} + \eta_r)$ uncovered. If a **single** other runner $a' \in A \setminus \{a_*\}$ covers $I_b$ across ALL $\varphi(r)$ collars $b \in (\mathbb{Z}/r\mathbb{Z})^\times$, then $r' := r/\gcd(a', r)$ must satisfy:
1. $r' = 2$ (so $r$ is even and $a' = \frac{r}{2} \cdot \text{odd}$);
2. $a' \ge \frac{N - 1}{2} a_* \ge \frac{3}{4}(N^2 - 1)$ (via the unique $m = 0$ arc of $B_{a'}$);
3. **$r_{\mathrm{hi}} = N$** (impossible whenever $r_{\mathrm{hi}} \le N - 1$).

*Proof.*
- $r' \ge 3$ is impossible by Theorem 2, since $\beta_{\mathrm{coprime}}(N, r') \le \frac{1}{2} < 1$ for all $N \ge 5$, leaving at least half of the $\varphi(r)$ collars uncovered at any $\alpha^* \in (\frac{r}{a_*}, \frac{N+1-r}{N})$.
- $r' = 1$ (with $a' \ge a_*$) is impossible by Theorem 1B(3) ($N + 2 < N + 3$).
- Thus $r' = 2$, so at every $b \in (\mathbb{Z}/r\mathbb{Z})^\times$ ($b$ odd), $a' t = \frac{1}{2} + a' h \pmod 1$ and $B_{a'}$ consists of disjoint closed intervals $[\frac{m + 1/2 - \delta}{a'}, \frac{m + 1/2 + \delta}{a'}]$. Since $I_b$ is connected, a single arc $m \ge 0$ must cover $I_b$:
  - For $m \ge 1$: $\frac{m + 1/2 + \delta}{m + 1/2 - \delta} < \frac{1 + \delta}{1 - \delta} = \frac{N+2}{N} < \frac{N+3}{N} \le \frac{\eta_r}{\delta/a_*}$, impossible.
  - For $m = 0$: covering $I_b$ requires $\frac{1/2 - \delta}{a'} \le \frac{\delta}{a_*}$ and $\frac{1/2 + \delta}{a'} \ge \eta_r$. The first gives $a' \ge \frac{1/2 - \delta}{\delta} a_* = \frac{N-1}{2} a_* \ge \frac{N-1}{2} \cdot 3 \cdot \frac{N+1}{2} = \frac{3}{4}(N^2 - 1)$. Combining both gives
  $$\frac{N + 3}{N - 1} = \frac{1/2 + \delta}{1/2 - \delta} \ge \frac{\eta_r}{\delta / a_*} = \frac{a_*(N + 1 - r)}{r N}.$$
  Now suppose $r_{\mathrm{hi}} \le N - 1$. Writing $r = u_1 d$, $r_{\mathrm{hi}} = u_2 d \le N - 1$ ($u_2 \ge 3$, $u_1 \le u_2 - 1$), we have $r \le \frac{u_2 - 1}{u_2}(N - 1)$, so $N + 1 - r \ge \frac{N + 2 u_2 - 1}{u_2}$, hence $\frac{a_*(N + 1 - r)}{r N} \ge \frac{N + 2 u_2 - 1}{N}$. Thus
  $$\frac{N + 3}{N - 1} \ge \frac{N + 2 u_2 - 1}{N} \iff (2 u_2 - 5) N \le 2 u_2 - 1.$$
  At $u_2 = 3$, this requires $N \le 5$; at $u_2 \ge 4$, this requires $N \le \frac{2u_2 - 1}{2u_2 - 5} \le \frac{7}{3} < 3$. Both contradict $N \ge 6$! Hence $r_{\mathrm{hi}} = N$. $\square$

### Theorem 3 (Complete `3 -> 2` Upper-Half Impossibility for ALL $N \ge 2$)
For **every** integer $N \ge 2$, every $3$-element upper-half subset $R = \{r_1 < r_2 < r_3\} \subset (\frac{N}{2}, N]$, and every $2$-element replacement $A = \{a_1, a_2\} \subset \mathbb{Z}_{>N}$, we have
$$g\left((\{1, \dots, N\} \setminus R) \cup A;\; \frac{1}{N+1}\right) > 0.$$

*Proof.* For $N \le 5$, $|(\frac{N}{2}, N]| \le 2$, so the statement holds vacuously. Assume $N \ge 6$ and suppose for contradiction that $g(V'; \frac{1}{N+1}) = 0$. Let $D_j := \{r \in R : r \mid a_j\}$ ($j = 1, 2$). By Theorem 1A, $D_1 \cup D_2 = R$, so by pigeonhole (WLOG) $|D_1| \ge 2$. Say "$a_j$ covers $J(r)$ centrally" if $r \mid a_j$ and $a_j \le \frac{r N}{N + 1 - r}$.

- **Case 1: $\{r_1, r_2\} \subset D_1$.** Note $r_2 < r_3 \le N \implies r_2 \le N - 1$.
  - *Subcase 1a: $a_2$ does not cover $J(r_1)$ centrally.*
    - If $r_1 \notin D_2$: $a_1$ is a shared multiple of $r_1 < r_2 \le N - 1$, so by Lemma 3.1(3), $a_2$ cannot rescue $J^+(r_1)$, contradiction.
    - If $r_1 \in D_2$ and $a_2 \ge a_1$: by Theorem 1B(3), $a_2$ cannot rescue $J^+(r_1)$, contradiction.
    - If $r_1 \in D_2$ and $a_2 < a_1$: if $a_2$ also divides $r_2$ or $r_3$, then $a_* = a_2$ is itself a shared multiple of $r_1$, so Theorem 1B(3) prevents $a_1 > a_2$ from rescuing $J^+(r_1)$. Otherwise $D_2 = \{r_1\}$, forcing $r_2, r_3 \in D_1$ and $r_2 \notin D_2$. Then at $r_2 < r_3$, $a_1$ is a shared multiple of $r_2$ and $r_2 \nmid a_2$, so Lemma 3.1(2) forces $a_2 \ge \frac{N-1}{2} a_1 > a_1$, contradicting $a_2 < a_1$.
  - *Subcase 1b: $a_2$ covers $J(r_1)$ centrally* (so $r_1 \mid a_2$ and $a_2 \le \frac{r_1 N}{N + 1 - r_1} \le \frac{(N-2)N}{3}$, since $r_1 \le N - 2$). By Theorem 1B, a shared multiple of $r_1$ cannot cover $J(r_1)$ centrally, so $D_2 = \{r_1\}$ and hence $r_2, r_3 \in D_1$ with $r_2 \notin D_2$. Applying Lemma 3.1(2) at $r_2 < r_3$ forces $a_2 \ge \frac{3}{4}(N^2 - 1) > \frac{(N-2)N}{3} \ge a_2$ (since $5N^2 + 8N - 9 > 0$ for all $N \ge 1$), contradiction.

- **Case 2: $\{r_1, r_2\} \not\subset D_1$.** Since $|D_1| \ge 2$, we have $D_1 = \{r_a, r_3\}$ for a unique $r_a \in \{r_1, r_2\}$; let $r_c$ be the other element of $\{r_1, r_2\}$. Then $r_c \notin D_1 \implies r_c \in D_2$ and $r_c \le N - 1$.
  - *Subcase 2a: $r_a \in D_2$.* Then $\{r_1, r_2\} = \{r_a, r_c\} \subset D_2$; swapping $a_1 \leftrightarrow a_2$ reduces directly to Case 1.
  - *Subcase 2b: $r_a \notin D_2$.* At $r_a < r_3$, $a_1$ is a shared multiple of $r_a$ and $r_a \nmid a_2$, so Lemma 3.1(2) forces
    $$a_2 \ge \frac{N - 1}{2} a_1 \ge \frac{3}{4}(N^2 - 1).$$
    Now focus on $r_c \le N - 1$ (where $r_c \in D_2 \setminus D_1$). Because $a_2 \ge \frac{3}{4}(N^2 - 1) > \frac{N(N-1)}{2} \ge \frac{r_c N}{N + 1 - r_c}$ (since $N^2 + 2N - 3 > 0$ for all $N \ge 2$), $a_2$ fails to cover $J(r_c)$ centrally, leaving a nonempty connected right wing $J_b^+(r_c) = (\frac{b}{r_c} + \frac{\delta}{a_2}, \frac{b}{r_c} + \eta_{r_c})$. Since $r_c \notin D_1$, $a_1$ must rescue all $\varphi(r_c)$ wings $J_b^+(r_c)$:
    - $r_c/\gcd(a_1, r_c) \ge 3$ is impossible by Theorem 2 ($\beta_{\mathrm{coprime}} \le \frac{1}{2} < 1$);
    - $r_c/\gcd(a_1, r_c) = 2$ requires some arc $m \ge 0$ of $B_{a_1}$ to cover $J_b^+(r_c)$, forcing $\frac{1/2 - \delta}{a_1} \le \frac{m + 1/2 - \delta}{a_1} \le \frac{\delta}{a_2}$, i.e. $a_1 \ge \frac{N-1}{2} a_2$.
    Combining $a_2 \ge \frac{N-1}{2} a_1$ and $a_1 \ge \frac{N-1}{2} a_2$ yields $a_2 \ge (\frac{N-1}{2})^2 a_2 > a_2$ (for all $N \ge 4$), contradiction! $\square$

---

## 5. Theorem 4: Unified Lower-Half + Upper-Half Obstruction (`HYPOTHESIS`)

Combining PR #93 (lower half $\min R \le \lfloor N/2 \rfloor$) and PR #94 (upper half $R \subset (\frac{N}{2}, N]$) yields a single partition covering **all** nonempty subsets $R \subset \{1, \dots, N\}$:
- **Branch L ($\min R \le \lfloor N/2 \rfloor$):** PR #93's lower-half open escape window $I_{\mathrm{W}}(\min R) = (\frac{1}{r_{\min}} + \frac{1}{2 r_{\min}(N+1)}, \frac{1}{r_{\min}} + \frac{N+1-r_{\min}}{r_{\min} N (N+1)})$ defeats all finite unshifted uniform rules $(R, \emptyset, A)$ and constrains $N$-dependent repairs via reciprocal sums.
- **Branch U ($R \subset (\frac{N}{2}, N]$):** PR #94 unconditionally defeats every `p -> 1` ($p \ge 2$, Theorem 1C), every `3 -> 2` (Theorem 3, all $N \ge 2$), every prime-containing shared deletion with $|A \setminus A_{r_1}| < \frac{r_1 - 1}{2}$ (Corollary 2A), and every composite deletion with $\sum_{a' \in A \setminus \mathcal{M}_r} \beta_{\mathrm{coprime}}(N, r'_{a'}) < 1$ (Corollary 2B).

---

## 6. Theorem 5: Doubled-Wills $\{2, 4, \dots, 2N\}$ Upper-Half Odd-or-Even Obstruction (`HYPOTHESIS`)

In Poliakova's shifted framework on Doubled Wills $\{2, 4, \dots, 2N\}$, replacement sets $A \subset \mathbb{Z}_{\ge 1}$ are permitted to use **odd** speeds (including small odd speeds $< 2N$). Under common start $s_i = 0$:

### Theorem 5 (Doubled-Wills Center-Point Odd-or-Even Bound)
Let $N \ge 6$, $R \subset (N, 2N]$ be a nonempty set of even speeds, and $A \subset \mathbb{Z}_{\ge 1} \setminus \{2, 4, \dots, 2N\}$ be **arbitrary** (odd or even, small or large). Fix any $r = 2\tilde{r} \in R$ ($\tilde{r} \in (\frac{N}{2}, N]$) and test the $\varphi(r) \ge 4$ center points $t_b = \frac{b}{r}$ ($b \in (\mathbb{Z}/r\mathbb{Z})^\times$). Then:
1. Every retained even runner $2v \in \{2, \dots, 2N\} \setminus R$ satisfies $\|2v \cdot \frac{b}{2\tilde{r}}\| = \|\frac{vb}{\tilde{r}}\| \ge \frac{1}{\tilde{r}} > \frac{1}{N+1}$.
2. Every non-multiple $a \in A$ ($r \nmid a$) blocks:
   - **`0`** of the $\varphi(r)$ points $\{t_b\}$ if $\gcd(a, r) \ge 2$;
   - **at most `2`** of the $\varphi(r)$ points $\{t_b\}$ if $\gcd(a, r) = 1$ (namely $ab \equiv \pm 1 \pmod r$).
3. Consequently:
   - If some $r \in R$ has no multiple in $A$ (in particular, if $A$ is **purely odd**!) and $|\{a \in A : \gcd(a, r) = 1\}| < \frac{\varphi(r)}{2}$, then $g(V_{\mathrm{DW}}'; \frac{1}{N+1}) > 0$.
   - If $|A| = 1$ and $|R| \ge 2$ (unconditional **`p -> 1` on Doubled Wills with arbitrary odd or even $a$**), then since $\varphi(r) \ge 4 > 2$ for all $N \ge 6$, $a$ must be divisible by every $r \in R$ (hence $a$ must be **even** and $> 2N$), reducing immediately to Corollary 1C and giving $g(V_{\mathrm{DW}}'; \frac{1}{N+1}) > 0$ unconditionally!

*Proof.* Since $r = 2\tilde{r}$ is even, every $b \in (\mathbb{Z}/r\mathbb{Z})^\times$ is odd.
- If $\gcd(a, r) \ge 2$, then $r' = r/\gcd(a, r) \le \tilde{r} \le N < N + 1$, so $\|a b / r\| \ge \frac{1}{r'} \ge \frac{1}{N} > \frac{1}{N+1}$ for all $b$.
- If $\gcd(a, r) = 1$, then $x = a b \bmod r$ permutes $(\mathbb{Z}/r\mathbb{Z})^\times$ (all odd). Since $\frac{r}{N+1} = \frac{2\tilde{r}}{N+1} < 2 < 3$, the only odd residues satisfying $\|x/r\| \le \frac{1}{N+1}$ are $x \equiv \pm 1 \pmod r$ (at most $2$ values). For all $\tilde{r} \ge 4$ (which holds for every $\tilde{r} > N/2$ when $N \ge 6$), $\varphi(2\tilde{r}) \ge 4 > 2$. $\square$

---

## 7. Honest Boundaries & Open Frontier (`OPEN QUESTION`)

1. **Tight `1 -> 1` Upper-Half Accelerations (`REPRODUCED`):** Goddyn–Wong's $R = \{N-1\} \to A = \{2(N-1)\}$ at $N \in \{7, 13, 19\}$ achieves exact $g = 0$, confirming that pigeonhole sharing ($|A| < |R|$) is mathematically necessary.
2. **Naive vs. Exact Coprime $\beta$ (`REPRODUCED`):** The naive bound $\lceil 2r'/(N+1)\rceil / \varphi(r')$ hits $1$ at $6$ small-$(N, r')$ pairs ($N \in \{6..10\}$, $r' \in \{4, 6\}$); refining to exact coprime units $\beta_{\mathrm{coprime}}(N, r')$ eliminates every exception down to $N = 5$.
3. **General High-Multiplicity Composite `p -> m` ($p > m \ge 3$) Upper-Half Frontier (`OPEN QUESTION`):** When $R \subset (\frac{N}{2}, N]$ is purely composite with $|R| \ge 4$ and $|A| \ge 3$ contains $r' = 2$ non-multiples or reaches $\sum \beta_{\mathrm{coprime}} \ge 1$ on individual collars, single-collar totient counting does not by itself close the replacement. Check 6 documents a concrete `4 -> 3` composite stress case ($N = 24$, $R = \{16, 18, 20, 24\}$, $A = \{48, 60, 72\}$) where $r = 16$ sees $r' \in \{4, 2\}$, yet direct exact computation still gives $g = \frac{228727753}{9561123000} \approx 0.023923 > 0$ (and $r = 18$ yields an explicit collar witness $t = \frac{1213}{21600}$). Proving unconditional `p -> m` impossibility for all $p > m \ge 3$ on arbitrary composite upper-half $R$ remains an open research bridge (natural next target: multi-collar Hall matching / graph-theoretic bipartite obstruction across all $r \in R$).

---

## 8. Reproducible Verification Log (`REPRODUCED`)

Command:
```bash
python3 -W error research/dec18-upper-half-wills-replacement-obstruction-and-totient-collars-lrc/check_upper_half_wills_replacement_obstruction_and_totient_collars_lrc.py
```

Verified highlights (100% exact `int`/`Fraction` arithmetic, `3.79s`):
- **Check 1:** Verified Theorem 1B non-sharing & $m \ge 1$ connected-wing inequality across **all `8,555` upper-half pairs** ($N = 2..59$, minimum margin above $(N+2)/N$: `1/57 > 0`); certified `p -> 1` at $N = 12, 20, 50$ (`4/4`, `4/4`, `8/8` collars lonely) and Concentric Collapse at $N = 30$, $R = \{20, 25, 28\}$, $A = \{100, 140, 700\}$ (`8/8` collars lonely, $t = \frac{16757}{37200}$).
- **Check 2:** Verified exact $\beta_{\mathrm{coprime}}(N, r') \le \frac{1}{2}$ across **all `7,018` pairs** ($N = 5..120$, $3 \le r' \le N$) and exact even-parity bonus $\beta_{\mathrm{coprime}}(N, r') = \frac{1}{\varphi(r')}$ across **all `3,480` even $r'$**; certified Prime-Collar Linear Wall at $N = 50$ (`13` adversaries up to $10^{50}+7$, `24/28` collars lonely) and $N = 100$ (`25` adversaries up to $10^{50}+19$, `46/52` collars lonely); certified composite $N = 40$, $R = \{24, 32\}$, $A = \{96, 51, 50, 55\}$ (`beta_sum = 5/8 < 1`, `7/8` collars lonely, $t = \frac{3307}{78720}$).
- **Check 3:** Verified $\mathrm{lo}_{a_2} > \mathrm{hi}_{a_2}$ (zero $r' = 2$ rescue when $r_2 \le N - 1$) across **all `19,759` pairs** ($N = 6..80$) and **`0` cooperative $r' = 2$ hits with $r_c = N$** across $N = 6..120$; certified `6` adversarial `3 -> 2` cases spanning $N = 6, 12, 18, 24, 30, 60$, including the knife-edge $N = 12$ trap ($R = \{8, 11, 12\}, A = \{24, 132\}$) where $a_2 = 132$ genuinely covers $J^+(8)$ (`[0.003205, 0.004371] >= [0.003205, 0.004006]`) yet fails $J(11)$ on **`9/10` collars** ($\ge 8$ guaranteed, $t = \frac{417}{1144}$).
- **Check 4:** Certified unified PR #93 + PR #94 dispatcher across `6` lower-half, mixed, and upper-half instances at $N = 30, 60, 100$ (including speeds up to $10^{50}+31$).
- **Check 5:** Verified Doubled-Wills center-point bound across **all `16,755` triples** ($N = 6..40$); certified `p -> 1` with small odd $a = 1$, odd $a = 17$, shared even $a = 80$ ($N = 12$), and purely-odd `3 -> 8` ($N = 30, R = \{38, 46, 58\}$, $|A| = 8 < \varphi(38)/2 = 9$, center witness $t = \frac{5}{38}$).
- **Check 6:** Certified exact `g = 0` on Goddyn–Wong `1 -> 1` ($N = 7, 13, 19$), documented `6` naive vs. coprime small-$N$ sharpenings ($N = 6..10$), and verified composite `4 -> 3` frontier ($N = 24, R = \{16, 18, 20, 24\}, A = \{48, 60, 72\}$, exact $g = \frac{228727753}{9561123000} > 0$, witness $t = \frac{1213}{21600}$).
