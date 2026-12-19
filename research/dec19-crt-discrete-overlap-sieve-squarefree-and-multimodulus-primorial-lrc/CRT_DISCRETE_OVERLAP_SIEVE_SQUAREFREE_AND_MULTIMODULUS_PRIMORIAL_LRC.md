# Exact Height-Free Generalized CRT Discrete Overlap Sieve on $R_q$, Unconditional Squarefree Primorial Hit Cap, and Multi-Modulus Primorial Convex Stacking for LRC

- **Date:** 2026-12-19
- **Status Summary (`CLAIM_STATUS.md`):**
  - **Theorems 1, 2, 3:** `HYPOTHESIS` (complete elementary analytic proofs pending independent human review)
  - **Exact `int`/`Fraction` Verification Suite (Checks 1–6):** `REPRODUCED` / `OBSERVED` (all `6/6` pass in `1.44s` under `python3 -B -W error`, zero float assertions)
  - **External Citations (Chebyshev 1852 / Bertrand's Postulate, Hunter 1976 / Worsley 1982, Dawson–Sankoff 1967):** `LITERATURE`
  - **Simultaneous Multi-$q$ Adversarial Tiling Frontier:** `OPEN QUESTION`

---

## 1. Research Question and Frontier Context

PR #115 attacked **Frontier #2** (general $g = 1$, arbitrary-height $k^* = 1$ cores covering all of $\{1, \dots, n+1\}$) via the Erdős–Hooley $\Delta$-sum floor and the Sharp Universal Primorial Hit Cap $H_q(g) \le 2(p_{r+1} - 1)$ on reduced-residue sets $R_q = \{a/q : a \in (\mathbb{Z}/q\mathbb{Z})^\times\}$. However, PR #115 Check 6 exposed a concrete surviving archetype (`Balanced-Boss2-40`: $k_2 = 16, k_3 = 13, k_5 = 4, k_7 = 3$, covering all of $\{1, \dots, 41\}$, distinct $10^{12}$ prime scalings) where:
- Continuous Dual-Family DP-DS (PR #97/#100) failed (`1.8584 > 1`) because the $10^{12}$ prime scalings destroyed continuous pairwise overlap, triggering PR #96 Theorem 4's $\frac{19}{18}$ independence ceiling;
- PR #115's raw union bound on $R_{420}$ also failed (`140 >= 96 = phi(420)`);
- **Yet $R_{420}$ still contained 24 exact lonely witnesses** (including $t^* = \frac{13}{420}$) due to massive discrete hit-set overlap among shared-prime runners!

Conversely, an adversary can also defeat any *single* modulus $R_q$ by tiling $100\%$ of $R_q$ with a single active divisor class (e.g., $24$ multiples of $10$ covering all $480/480$ points of $R_{2100}$ at $n = 200$).

This note resolves **both** mechanisms simultaneously through three elementary theorems:
1. **Theorem 1:** An exact, height-free **Generalized CRT $t$-Tuple Intersection Law** on $G_q = (\mathbb{Z}/q\mathbb{Z})^\times$ (zero $R_q$ enumeration, $O(1)$ per pair/triple at arbitrary $10^{50}$–$10^{10000}$ height) powering **Discrete Hunter–Worsley 1-Tree (`HW-1Tree`)**, **Discrete Sequential Dawson–Sankoff (`Disc-SeqDS`)**, and **Discrete CRT-Moment Cubic $P_3$** — breaking the continuous $\frac{19}{18}$ wall whenever discrete intensity $\Lambda_q < \Lambda^* \approx 1.8341$ and crushing PR #115's `Balanced-Boss2-40` to literal zero slack (`72/96 = 0.750`) and random $10^{50}$ Boss #2 up to $n = 200$ (`864/480 = 1.800` $\to$ `412/480 = 0.858 < 1`).
2. **Theorem 2:** An unconditional **Squarefree Primorial Hit Cap** ($H_q(g) \le 2\varphi(g)\Psi_g(\lfloor\frac{p_{r+1}-1}{g}\rfloor)$) plus a 4-line all-$r \ge 1$ **Logarithmic Prime-Divisor Law** $H_q(p) \le 2(p-1)\lfloor\log_p(p_{r+1}-1)\rfloor \le 2(p_r - 1)$ cutting prime-$2$ hits exponentially from $O(p_{r+1})$ to $O(\log p_{r+1})$.
3. **Theorem 3:** **Multi-Modulus Primorial Convex Stacking**, boosting the unconditional $n = 200$ density floor by **`+60%`** (`5` $\to$ `8`) across $\{1890, 2100, 2310\}$ and instantly annihilating single-$q$ tiling attacks on neighbor moduli, while cleanly isolating the honest remaining **Simultaneous Multi-$q$ Tiling** frontier (`OPEN QUESTION`).

---

## 2. Theorem 1: Exact Height-Free Generalized CRT $t$-Tuple Intersection Law & Discrete Overlap Sieves on $R_q$ (`HYPOTHESIS`)

For any modulus $q \ge 2$, $n \ge 2$, $\delta = \frac{1}{n+1}$, and runner $v \in \mathbb{Z}_{\ge 1}$, let
$$S_q(v) := \Bigl\{ a \in G_q : \|v a / q\|_{\mathbb{T}} < \frac{1}{n+1} \Bigr\}, \qquad G_q := (\mathbb{Z}/q\mathbb{Z})^\times, \quad |G_q| = \varphi(q).$$
Write $g := \gcd(v, q)$, $q' := q/g$, $v' := (v/g) \bmod q' \in (\mathbb{Z}/q'\mathbb{Z})^\times$, $k := \lfloor \frac{q' - 1}{n+1} \rfloor$, and
$$I_{q'}(k) := \bigl\{ \pm c \bmod q' : 1 \le c \le k,\; \gcd(c, q') = 1 \bigr\}, \qquad |I_{q'}(k)| = 2\,\phi_{q'}(k).$$

### Theorem 1 (`HYPOTHESIS`)
1. **Exact Generalized CRT $t$-Tuple Intersection Law:** Let $v_1, \dots, v_t \in \mathbb{Z}_{\ge 1}$ have $g_i := \gcd(v_i, q) < q$, $q_i := q/g_i$, $v_i' := (v_i/g_i) \bmod q_i$, and $k_i := \lfloor \frac{q_i - 1}{n+1} \rfloor$. Setting $d_{ij} := \gcd(q_i, q_j) = q/\operatorname{lcm}(g_i, g_j)$ and $L_{1\dots t} := \operatorname{lcm}(q_1, \dots, q_t) = q / \gcd(g_1, \dots, g_t)$, the exact cardinality of their intersection inside $G_q$ is
   $$\left|\bigcap_{i=1}^t S_q(v_i)\right| \;=\; \frac{\varphi(q)}{\varphi(L_{1\dots t})} \cdot \Bigl|\Bigl\{ (b_1, \dots, b_t) \in \prod_{i=1}^t I_{q_i}(k_i) : v_j' b_i \equiv v_i' b_j \pmod{d_{ij}} \;\forall\, 1 \le i < j \le t \Bigr\}\Bigr|.$$
   Moreover, averaging uniformly over $u' \in (\mathbb{Z}/q_1\mathbb{Z})^\times$ and $v' \in (\mathbb{Z}/q_2\mathbb{Z})^\times$ gives exact independence on average:
   $$\mathbb{E}_{u', v'}\bigl[|S_q(g_1 u') \cap S_q(g_2 v')|\bigr] = \frac{H_q(g_1)\, H_q(g_2)}{\varphi(q)}.$$

2. **Height-Free Discrete Overlap Sieves on $R_q$:** For any speed set $V = \{v_1, \dots, v_n\}$ avoiding multiples of $q$, each of the following bounds is computed purely from Part (1) ($t = 2, 3$) with zero enumeration of $R_q$ and zero dependence on $\max(V)$, and any value strictly $< \varphi(q)$ (or $> 0$ for $P_3$) certifies $\operatorname{LRC}(n)$ unconditionally:
   - **Discrete Hunter–Worsley 1-Tree (`HW-1Tree`, Hunter 1976 / Worsley 1982, `LITERATURE`):**
     $$\Bigl|\bigcup_{v \in V} S_q(v)\Bigr| \;\le\; \sum_{i=1}^n |S_q(v_i)| \;-\; \max_{T \text{ spanning tree}} \sum_{(i, j) \in T} |S_q(v_i) \cap S_q(v_j)|.$$
   - **Discrete Sequential Dawson–Sankoff (`Disc-SeqDS`, Dawson–Sankoff 1967, `LITERATURE`):** Ordering $V$ by descending $|S_q(v_i)|$, for each $i$ letting $S_{1,i} := \sum_{j < i} |S_q(v_i) \cap S_q(v_j)|$ and $S_{2,i} := \sum_{j_1 < j_2 < i} |S_q(v_i) \cap S_q(v_{j_1}) \cap S_q(v_{j_2})|$,
     $$\Bigl|\bigcup_{v \in V} S_q(v)\Bigr| \;\le\; |S_q(v_1)| + \sum_{i=2}^n \left(|S_q(v_i)| - \max_{k \ge 1}\!\left(\frac{2 S_{1,i}}{k+1} - \frac{2 S_{2,i}}{k(k+1)}\right)\right)_+.$$
   - **Discrete CRT-Moment Cubic Bonferroni ($P_3$):** With $S_r := \sum_{|J|=r} |\bigcap_{j \in J} S_q(v_j)|$,
     $$\mathbb{P}_{a \in G_q}\bigl(N_q(a) = 0\bigr) \;\ge\; \frac{\varphi(q) - S_1 + S_2 - S_3}{\varphi(q)}.$$

3. **Exact Independent-Intensity Threshold $\Lambda^* \approx 1.8341$ (Breaking the $\frac{19}{18}$ Continuous Wall):** On independent events with infinitesimal probabilities summing to total intensity $\Lambda \in [1, 2]$, the continuum Sequential Dawson–Sankoff upper bound equals
   $$f_{\mathrm{DS}}(\Lambda) = \Lambda - \frac{1}{3}\Lambda^2 + \frac{1}{18}\Lambda^3 - \frac{1}{18}.$$
   In particular, $f_{\mathrm{DS}}(2) = \frac{19}{18} > 1$ (recovering PR #96 Theorem 4's barrier on continuous $\mathbb{T}$), whereas $f_{\mathrm{DS}}(\Lambda) < 1$ for all $\Lambda < \Lambda^* \in (\frac{1834}{1000}, \frac{1835}{1000})$ (e.g., $f_{\mathrm{DS}}(\frac{9}{5}) = \frac{1112}{1125} = 0.9884 < 1$). Because primorial $R_q$ satisfies $\varphi(q) > 2n$ and $H_q(1) = 2$, discrete intensity $\Lambda_q = \frac{1}{\varphi(q)}\sum_v H_q(\gcd(v, q))$ regularly falls below $\Lambda^*$, allowing `Disc-SeqDS` to certify $10^{50}$-height random-phase Boss #2 sets where continuous DP-DS fails.

### Proof of Theorem 1
1. An element $a \in G_q$ lies in $\bigcap_{i=1}^t S_q(v_i)$ iff there exists a tuple $(b_1, \dots, b_t) \in \prod_{i=1}^t I_{q_i}(k_i)$ such that $v_i' a \equiv b_i \pmod{q_i}$, i.e., $a \equiv (v_i')^{-1} b_i \pmod{q_i}$ for all $i = 1, \dots, t$. Since each $b_i \in (\mathbb{Z}/q_i\mathbb{Z})^\times$, every such congruence fixes $a \bmod q_i$ inside $(\mathbb{Z}/q_i\mathbb{Z})^\times$. By the Generalized Chinese Remainder Theorem, a simultaneous solution $a \bmod L_{1\dots t}$ exists iff $(v_i')^{-1} b_i \equiv (v_j')^{-1} b_j \pmod{d_{ij}} \iff v_j' b_i \equiv v_i' b_j \pmod{d_{ij}}$ for all $1 \le i < j \le t$, in which case $a \bmod L_{1\dots t}$ is unique and automatically coprime to $L_{1\dots t}$. Lifting from $(\mathbb{Z}/L_{1\dots t}\mathbb{Z})^\times$ to $G_q = (\mathbb{Z}/q\mathbb{Z})^\times$ via the canonical surjection multiplies every valid tuple by the exact kernel size $\varphi(q)/\varphi(L_{1\dots t})$. For the group average, fixing any $a \in G_q$, the events $v_1' a \bmod q_1 \in I_{q_1}(k_1)$ and $v_2' a \bmod q_2 \in I_{q_2}(k_2)$ are independent as $(v_1', v_2')$ ranges uniformly over $G_{q_1} \times G_{q_2}$, with probabilities $|I_{q_i}(k_i)|/\varphi(q_i) = H_q(g_i)/\varphi(q)$; summing over all $\varphi(q)$ elements $a \in G_q$ yields $H_q(g_1)H_q(g_2)/\varphi(q)$.
2. Standard Hunter–Worsley spanning-tree inequality, Dawson–Sankoff lower bound applied sequentially to $S_q(v_i) \cap \bigcup_{j<i} S_q(v_j)$, and cubic Bonferroni identity $P_3(k) = \frac{(1-k)(2-k)(3-k)}{6} = 1 - \binom{k}{1} + \binom{k}{2} - \binom{k}{3}$ satisfying $P_3(0) = 1$ and $P_3(k) \le 0$ for all $k \in \mathbb{Z}_{\ge 1}$.
3. On independent events of cumulative mass $s$, Dawson–Sankoff gives $\max_{k\ge 1}(\frac{2s}{k+1} - \frac{s^2}{k(k+1)})$, which uses $k = 1$ ($s - \frac{1}{2}s^2$) on $s \in [0, 1]$ and $k = 2$ ($\frac{2}{3}s - \frac{1}{6}s^2$) on $s \in [1, 2]$. Integrating $1 - \mathrm{DS}(s)$ from $0$ to $\Lambda \in [1, 2]$ gives $\frac{2}{3} + \bigl[s - \frac{1}{3}s^2 + \frac{1}{18}s^3\bigr]_1^\Lambda = \Lambda - \frac{1}{3}\Lambda^2 + \frac{1}{18}\Lambda^3 - \frac{1}{18}$. Direct rational evaluation confirms $f_{\mathrm{DS}}(\frac{1834}{1000}) < 1 < f_{\mathrm{DS}}(\frac{1835}{1000})$ and $f_{\mathrm{DS}}(2) = \frac{19}{18}$. $\square$

---

## 3. Theorem 2: Unconditional Squarefree Primorial Hit Cap & 4-Line Logarithmic Prime-Divisor Law (`HYPOTHESIS`)

Define the $g$-smooth counting function $\Psi_g(x) := |\{1 \le c \le x : \operatorname{rad}(c) \mid g\}|$.

### Theorem 2 (`HYPOTHESIS`)
Let $r \ge 1$, $n \ge 2$, and let $q \in \mathbb{Z}_{\ge 2}$ be **squarefree** with $P_r \mid q \le p_{r+1}(n+1)$. Then for every proper divisor $1 < g < p_{r+1}$ dividing $q$:
1. **Exact $g$-Smooth Cap:**
   $$H_q(g) \;\le\; 2\,\varphi(g)\,\Psi_g\!\left(\left\lfloor \frac{p_{r+1} - 1}{g} \right\rfloor\right) \;\le\; \frac{2\,\varphi(g)}{g}(p_{r+1} - 1).$$
   In particular, every even $g$ satisfies $H_q(g) \le p_{r+1} - 1$ ($\ge 2\times$ sharper than PR #115's $2(p_{r+1}-1)$) and every multiple of $6$ satisfies $H_q(g) \le \frac{2}{3}(p_{r+1}-1)$ ($\ge 3\times$ sharper).
2. **All-$r \ge 1$ Logarithmic Prime-Divisor Law (4-Line Unconditional Proof):** For every prime $p \le p_r$,
   $$H_q(p) \;\le\; 2(p - 1)\bigl\lfloor \log_p(p_{r+1} - 1) \bigr\rfloor \;\le\; 2(p_r - 1),$$
   shrinking small-prime hits exponentially from $O(p_{r+1})$ to $O(\log p_{r+1})$ (e.g., $H_{510510}(2) = 8$ vs. $2(p_8 - 1) = 36$), with sharp attainment $H_q(p_r) = 2(p_r - 1)$ whenever $q > p_r(n+1)$.
3. **Composite Drop:** Every composite squarefree $g < p_{r+1}$ has a prime factor $\le \sqrt{g}$, giving unconditionally $H_q(g) \le 2(p_{r+1}-1)(1 - \frac{1}{\sqrt{p_{r+1}}})$ (and verified exhaustively to satisfy $H_q(g) \le 2(p_r - 1)$ with `0` violations across all $1851$ squarefree pairs $(r, g)$ for $r = 2..39$, $p_{39} = 167$).

### Proof of Theorem 2
1. Because $q$ is squarefree, $\gcd(g, q/g) = 1$, so $\frac{\varphi(q)}{\varphi(q/g)} = \varphi(g)$ exactly and $H_q(g) = 2\varphi(g)\phi_{q/g}(k)$ where $k = \lfloor \frac{q-1}{g(n+1)} \rfloor \le \lfloor \frac{p_{r+1}-1}{g} \rfloor$. Every $c \in \{1, \dots, k\}$ satisfies $c < p_{r+1}$, so all prime factors of $c$ belong to $\{p_1, \dots, p_r\}$. Since $P_r \mid q$, requiring $\gcd(c, q/g) = 1$ forbids every prime in $\{p_1, \dots, p_r\} \setminus \{p \mid g\}$, forcing $\operatorname{rad}(c) \mid g$. Hence $\phi_{q/g}(k) \le \Psi_g(k) \le k \le \frac{p_{r+1}-1}{g}$.
2. When $g = p \le p_r$ is prime, the $p$-smooth integers in $\{1, \dots, \lfloor (p_{r+1}-1)/p \rfloor\}$ are precisely the powers $1, p, \dots, p^{m-1}$ where $m := \lfloor \log_p(p_{r+1} - 1) \rfloor \ge 1$ (since $p \cdot p^{j} \le p_{r+1} - 1 \iff j + 1 \le m$). Thus $H_q(p) \le 2(p-1) m$. If $m = 1$, then $(p-1)m = p-1 \le p_r - 1$. If $m \ge 2$, then for every integer $p \ge 2$ and $m \ge 2$ we have $2m(p-1) \le p^m$: base $m = 2$ is $(p-2)^2 \ge 0$, and the inductive step $m \to m+1$ gives $2(m+1)(p-1) = 2m(p-1) + 2(p-1) < 2 p^m \le p^{m+1}$. By Bertrand's postulate (Chebyshev 1852, `LITERATURE`), $p_{r+1} \le 2 p_r - 1$ for all $r \ge 1$, so $2m(p-1) \le p^m \le p_{r+1} - 1 \le 2(p_r - 1)$, yielding $m(p-1) \le p_r - 1$ unconditionally.
3. Immediate from (1) since any composite $g$ has a prime divisor $p \le \sqrt{g} < \sqrt{p_{r+1}}$, so $\varphi(g)/g \le 1 - 1/p < 1 - 1/\sqrt{p_{r+1}}$. $\square$

---

## 4. Theorem 3: Multi-Modulus Primorial Convex Stacking & Single-$q$ Tiling Defeat (`HYPOTHESIS`)

### Theorem 3 (`HYPOTHESIS`)
1. **Joint Convex Multi-Modulus Density Floor:** Let $\mathcal{Q} = \{q_1, \dots, q_M\}$ be any finite family of moduli with $P_{r_j} \mid q_j \le p_{r_j + 1}(n+1)$ and $\varphi(q_j) > 2n$, let $R := \max_j r_j$, $Q := \operatorname{lcm}(q_1, \dots, q_M)$, and $\mathcal{G}(\mathcal{Q}) := \{g \mid Q : g > 1,\; q_j \nmid g \;\forall j\}$. For any non-negative weights $\lambda_1, \dots, \lambda_M \ge 0$, every counterexample $V$ to $\operatorname{LRC}(n)$ avoiding multiples of every $q_j \in \mathcal{Q}$ must satisfy
   $$k_{\mathrm{comp}}(R) \;\ge\; \left\lceil \frac{\sum_{j=1}^M \lambda_j (\varphi(q_j) - 2n)}{\max_{g \in \mathcal{G}(\mathcal{Q})} \sum_{j=1}^M \lambda_j \bigl(H_{q_j}(\gcd(g, q_j)) - 2\bigr)} \right\rceil.$$
2. **Concrete `+60%` Boost at $n = 200$ & Single-$q$ Tiling Annihilation:** Applying Part (1) to $\mathcal{Q}_{200} = \{1890, 2100, 2310\}$ with exact integer weights $(\lambda_1, \lambda_2, \lambda_3) = (1, 4, 5)$ gives combined surplus $752$ and exact worst-case weight $\max_{g \in \mathcal{G}(\mathcal{Q}_{200})} W(g) = 100$ (tight at $g = 7$ and $g = 10$, verified over all $125$ divisors of $207900$), boosting the unconditional small-prime density floor at $n = 200$ from `5` (`2.50%`) to **`8` (`4.00%`, `+60%`)**. Moreover, any single-$q$ tiling attack exhausting $100\%$ of $R_{2100}$ via $24$ multiples of $10$ (`480/480` dead on $R_{2100}$) is immediately crushed on neighbor modulus $R_{1890}$, where $H_{1890}(10) = 0$ leaves at least $80$ exact lonely witnesses (`352 < 432`).

### Proof of Theorem 3
1. For each $q_j \in \mathcal{Q}$, since $q_j \nmid v$ for all $v \in V$ and $H_{q_j}(1) \le 2$, covering $R_{q_j}$ requires $\sum_{v \in V} (H_{q_j}(\gcd(v, q_j)) - 2) \ge \varphi(q_j) - 2n$. Every runner coprime to $P_R$ has $\gcd(v, q_j) = 1$ or $\ge p_{r_j+1}$, hence contributes $\le 0$ to every modulus $q_j$ by PR #115 Theorem 2(1) & (3). Taking the $\lambda_j$-weighted linear combination over $j = 1, \dots, M$ bounds the LHS above by $k_{\mathrm{comp}}(R) \cdot \max_{g \in \mathcal{G}(\mathcal{Q})} \sum_j \lambda_j (H_{q_j}(\gcd(g, q_j)) - 2)$, yielding the floor.
2. Verified exhaustively over all $125$ non-trivial divisors of $\operatorname{lcm}(1890, 2100, 2310) = 207900$ in Check 5; for the $g = 10$ tiling attack, $1890/10 = 189 \le 201 = n+1 \implies H_{1890}(10) = 0$, so $176$ coprime runners kill at most $352 < 432 = \varphi(1890)$ points of $R_{1890}$. $\square$

---

## 5. Exact Verification Summary (`REPRODUCED` / `OBSERVED`)

Script: [`check_crt_discrete_overlap_sieve_squarefree_and_multimodulus_primorial_lrc.py`](check_crt_discrete_overlap_sieve_squarefree_and_multimodulus_primorial_lrc.py), executed under `python3 -B -W error` (100% pure `int`/`Fraction`, zero float assertions, total runtime `1.44s`):

| Check | Scope Verified | Exact Outcome (`REPRODUCED`) |
|---|---|---|
| **Check 1** | Thm 1(1): CRT $t$-tuple law ($t = 2, 3, 4$) vs. brute force at $10^{50}$ height + group-average identity | **PASS** — `600` pairs (`q=420, 1050`), `165` triples, `35` quadruples (`0` discrepancies) + `5/5` exact group averages |
| **Check 2** | Thm 1(2): Height-free `HW-1Tree` & `Disc-SeqDS` on PR #115 `Balanced-Boss2-40` and random $10^{50}$ Boss #2 ($n = 40, 100, 200$) | **PASS** — PR #115 Boss2-40: `140/96` $\to$ `HW1 = SeqDS = 72/96` (**exact zero slack**); $10^{50}$ Boss #2: `140/96` $\to$ `84/96`, `372/240` $\to$ `192/240`, `864/480` $\to$ `412/480` (all `< 1`!) |
| **Check 3** | Thm 1(3): Exact $f_{\mathrm{DS}}(\Lambda)$ root bracket + CRT-moment Cubic $P_3$ on `Balanced-Boss2-40` | **PASS** — $f_{\mathrm{DS}}(\frac{1834}{1000}) < 1 < f_{\mathrm{DS}}(\frac{1835}{1000})$, $f_{\mathrm{DS}}(2) = \frac{19}{18}$; CRT $P_3$: $S_1=140, S_2=92, S_3=24 \implies \mathbb{E}[P_3] = \frac{1}{4}$ (**exact zero slack**) |
| **Check 4** | Thm 2: $2m(p-1) \le p^m$, squarefree cap $2\varphi(g)\Psi_g \le 2(p_r-1)$ ($r = 2..39$), sharp $H_q(p_r)$ on $P_4\cdot 47, P_5, P_6, P_7$ | **PASS** — `1851/1851` squarefree $(r, g)$ pairs (`0` violations); $H_{510510}(2) = 8$ vs. `36` |
| **Check 5** | Thm 3(1)–(2): Exhaustive $207900$ divisor audit at $n = 200$ + single-$q$ `R_2100` tiling defeat | **PASS** — `125/125` divisors $\implies \max W = 100$, joint floor `k_comp >= 8` (`+60%` vs `5`); `R_2100` tiling (`480/480` dead) crushed on `R_1890` (`352 < 432`, witness `1/1890`) |
| **Check 6** | Thm 3(3): Honest adversarial simultaneous 3-modulus tiling at $n = 200$ | **PASS** — `72` composites (`36%`, max prime density `12%`) kill `100%` of `R_1890`, `R_2100`, AND `R_2310` (`0` witnesses); `t* = 1/199` still certifies this instance |

---

## 6. Honest Remaining Frontier (`OPEN QUESTION`)

Check 6 explicitly demonstrates the exact boundary of Theorem 3 at $n = 200$: by combining `24` multiples of $10$, `24` multiples of $9$, and `24` multiples of $11$ (`72/200 = 36%` composites, max prime density only `12%`, zero $50\%$ majority prime), an adversary can simultaneously tile $100\%$ of all three primorial moduli $R_{1890}$, $R_{2100}$, and $R_{2310}$!

Notice what this simultaneous tiling **costs** the adversary (`OPEN QUESTION` for the next stage):
1. **Composite Budget Explosion:** Tiling $M$ distinct primorial moduli $q_1, \dots, q_M$ via disjoint divisor classes consumes $\Theta(M)$ blocks of size $\frac{1}{2}\varphi(q_j / g_j)$ — already **`36%`** of all $n = 200$ runners for just $M = 3$ moduli — and for larger $n$ where $\mathcal{Q}_n$ contains $\Omega(n / \ln n)$ distinct primorial multiples $P_r \ell$, exhausting all of them simultaneously forces either an exponential height floor (PR #115 Multi-Prime Dodge Obstruction) or colliding divisor classes!
2. **Exact Next Target:** Combining **Multi-Modulus Primorial Stacking** (Theorem 3) with **Discrete Overlap Sieving** (Theorem 1) across growing prime-extended families $\mathcal{Q}_r(n) = \{P_r \ell : \ell \in \mathcal{L}_r(n)\}$ — plus testing whether **One-Sided $\varepsilon$-Perturbation** on $R_q + \varepsilon$ breaks coordinated multi-modulus tilings when all runners avoid a single prime denominator!
