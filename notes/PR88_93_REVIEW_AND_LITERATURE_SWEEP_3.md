# Review of PRs #88–#93 & Literature Sweep #3 (2026-12-18)

**Date:** 2026-12-18  
**Claim status:** Mixed — literature snapshots (`KNOWN` where classical / statement-inspected `OPEN` where recent preprints have not yet had proofs independently verified here), PR review observations (`OBSERVED` / `REPRODUCED` as reported in the cited PRs), proposed bridges and next checks (`HYPOTHESIS` / `OPEN`).  
**AI-assistance disclosure:** AI-assisted PR synthesis and literature search snapshot prepared for research continuity. Not an independent proof certificate; all cited PRs (#88–#93) remain `OPEN` pending independent human review, and all recent literature statements should be verified directly against source proofs before promotion to `KNOWN`.

---

## 1. Structural Review of PRs #88–#93

All six PRs below target `research/nov28-missing-representation` and remain `OPEN` as of `2026-12-18`:

- **[PR #88](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/88) (High-GCD Pincer):** Proposes an exact pairwise covariance law for bad-set indicators,
  $$\operatorname{Cov}(B_u, B_v) = \frac{s(a\delta)\,s(b\delta)}{ab}\bigl(2\min(\|a\delta\|, \|b\delta\|) - 4\|a\delta\|\|b\delta\|\bigr),$$
  (`264` tested pairs: `pos=191`, `neg=57`, `zero=16`) and a **Universal GCD Arc-Swallowing** theorem (`HYPOTHESIS`, exact arithmetic checks `OBSERVED`) closing all-$n$ smooth/divisor-rich families whenever $\bar{\rho}_{\gcd} < 1/2$, including arbitrary unbounded adversarial outliers up to $10^{100}+23$.
- **[PR #89](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/89) & [PR #91](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/91) (Low-GCD & Scale-Gap Pincer):** Closes the opposite regime (`HYPOTHESIS`, exact checks `OBSERVED`): single-conflict primes, pairwise-coprime speeds up to exponential height $C_n \sim e^{n/2}$ (upgraded by $\frac{n+1}{2}\times$ in PR #91 via the **Universal $r$-Conflict Modular Boundary** for all $q \in \{2, \dots, \lfloor (n+1)/2 \rfloor\}$), an all-$n \ge 6$ `+1/9` Poisson survival margin for $P_5^{\mathrm{skip}}$ with a single $C^1$ origin notch, **Origin-Window Scale-Jump** $I_0(m)$, and **Two-Sided Modular Collar Peeling** resilient to simultaneous giant multiples and non-multiples up to $3\times 10^{50}$.
- **[PR #90](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/90) (Audit & Corrections Record for PRs #81–#89):** Adversarial self-audit catching and preserving exact counterexamples:
  1. `DISPROVEN`: PR #85 Thm 3's $\lceil M_j/c \rceil + 1$ subharmonic cap (broken by sparse $m \equiv 0 \pmod c$ clusters, `25/25` hits at $c=2,3$), replaced by a distribution-free bound $\mathcal{E}_{\mathrm{sub}}(n) < 2/\sqrt{n}$.
  2. `DISPROVEN` for $n \in \{3,4\}$: PR #89 Thm 2 Part 2 via prime-power counterexamples `{3,4,5}` and `{3,4,5,11}`, restoring $n \ge 5$.
  3. Constructed a scale-spread $n=20$ Case-2 stress test (`ratio = 470.8`), subsequently closed in PR #91.
- **[PR #92](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/92) (Exact Left-Right Arc-Clipping & `Partial1`):** Establishes the monotone measure hierarchy (`HYPOTHESIS`, exact checks `OBSERVED`)
  $$\mu\!\left(\bigcup B_v\right) = \Sigma_{\mathrm{LR}}(V) \le \Sigma_{\mathrm{Part1}}(V) \le \Sigma_{\mathrm{Near}}(V) \le \Sigma_{\gcd}(V) \le 2\delta n,$$
  along with pointwise GCD-pruned inclusion-exclusion and an all-forcing core + 30 unbounded giants up to $10^{50}+23$.
- **[PR #93](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/93) (Common-Start Obstruction to Poliakova Rules):** Reproduces Poliakova's `9 -> 8` ($n=95$) and `19 -> 17` ($n=118$) shifted $\delta$-covers exactly (`g == 0`, `REPRODUCED`), proves immediate `1.500×` shattering at zero shift ($s_i = 0$) across all 5 Poliakova Table-1 rules plus the Dec 2026 `6 -> 5` rule, shows **knife-edge shift rigidity** (`64` open escape intervals survive even at `99%` of Poliakova's shifts), and proves exact open escape windows $I_{\mathrm{W}}(r), I_{\mathrm{DW}}(r)$ for lower-half deletions $r \le N/2$ on $\{1, \dots, N\}$.

---

## 2. Three Key Structural Insights Across PRs #88–#93

1. **PR #92's `Partial1` narrows the hard-core gap to a single height-free bound (`OBSERVED` -> `OPEN`).**  
   In PR #91, an $n=40$ all-forcing, zero-jump, intermediate-GCD survivor ($\max = 99 > 80$) defeated all 6 analytic walls, though exact PR #86 BBMST certified it ($E = 0.8195 < 1$). In PR #92, clipping each bad arc against **just one prior runner** (`Partial1`) already closes PR #91's $n=40$ survivor ($1.3385 \to 0.9545 < 1$), a harder $n=80$ zero-jump boss ($1.3161 \to 0.9592 < 1$), and `First 25 Primes` ($1.8229 \to 0.9158 < 1$). It exceeds `1` only on `Wills minus 1 prime` ($\{1..41\}\setminus\{37\}$, $1.0492 > 1$), which two-sided `ExactLR` still closes ($0.9884 < 1$).  
   *Implication:* Full inclusion-exclusion is unnecessary for the hard core. The remaining obstacle is that direct evaluation of $\Sigma_{\mathrm{Part1}}$ costs $O(n \sum v_i)$ (height-dependent); turning this into an all-$n$ theorem requires a **height-free analytic upper bound on $\Sigma_{\mathrm{Part1}}(V)$ / $\Sigma_{\mathrm{LR}}(V)$** or on common-start PR #86 BBMST covariance.

2. **PR #93 confirms shifted counterexamples are knife-edge traps in shift space—and pins down the Wills boundary (`OBSERVED` -> `OPEN`).**  
   Surviving with `64` open intervals at $\lambda = 0.99$ of Poliakova's shift vector demonstrates that the shifted obstruction is fragile near $s = 0$, confirming that common start provides genuine structural leverage invisible to shift-invariant methods. Near $\{1, \dots, N\}$, the exact remaining open question in PR #93 is ruling out **high-index ($r > N/2$) $N$-dependent unshifted runner-saving replacements** ($|A(N)| < |R(N)|$).

3. **Unified surviving hard core across PRs #88–#93 (`OPEN`):**  
   An **all-forcing, zero-scale-jump, intermediate-GCD ($\bar{\rho}_{\gcd} \in [0.5, 0.9]$), unbounded-height speed set** (not near Wills), where both PR #86 BBMST and PR #92 `Partial1` succeed empirically, but no height-free analytic theorem currently applies.

---

## 3. Five New Publications & Untapped Tools (Literature Sweep #3)

The items below are **new** relative to earlier sweeps (which covered Hu–Jing `arXiv:2610.23790v1`, Bedert `arXiv:2511.16636v1`, Peng `arXiv:2612.20846v1`, Dumitru–Nacu `arXiv:2612.01658v1`, Xiyu Hu `arXiv:2608.18818v3`, Beck–Everett `arXiv:2609.06259v3`, Malikiosis–Santos–Schymura, Allikvere `arXiv:2609.02604v2`, Alon–Bucić–Davies `arXiv:2609.36220v1`, Poliakova `arXiv:2609.23952`, BBMST *Annals* 2022, Korsky `2611.01001v1`, and `arXiv:2601.15173`).

### 3.1 Koukoulopoulos–Maynard–Yang GCD-Graph Quality Iteration & Prime-Anatomy Kernel
- **Status:** `KNOWN` (classical Duffin–Schaeffer / Koukoulopoulos–Maynard framework) / `OPEN` (statement-inspected for Dec 2026 preprint; adaptation to `< 1` LRC threshold is `HYPOTHESIS`).
- **Sources:** Koukoulopoulos–Maynard–Yang, *Duke Math. J.* (Jul 2025); quantitative higher-dimensional extension `arXiv:2602.20056v2` (updated 2026-12-11); Erdős integer dilation overlaps `arXiv:2502.09539v1` (Feb 2025).
- **Mechanism:** Bounds pairwise rational-interval overlaps *independently of $\max V$* via the **prime-anatomy kernel**
  $$L_t(q, r) := \sum_{\substack{p \mid \frac{qr}{\gcd(q,r)^2} \\ p > t}} \frac{1}{p},$$
  paired with **GCD-graph quality iteration**.
- **Target wall (PR #88 + #89 + #92):** Directly splits the intermediate-GCD zone ($\bar{\rho}_{\gcd} \in [0.5, 0.9]$) height-free:
  - *Branch A (rigid GCD subgraph):* Quality iteration extracts a dense prime-power-concentrated GCD subgraph -> feeds into **PR #88's Universal GCD Arc-Swallowing** or **PR #91's $r$-conflict modular boundary**.
  - *Branch B (no rigid subgraph):* Bilinear overlap sums obey **asymptotic independence on average** -> feeds into **PR #89's `+1/9` Poisson $P_5^{\mathrm{skip}}$** or height-free BBMST / second-moment bounds.
- **Caveat / uncertainty:** Asymptotic Duffin–Schaeffer proofs carry implicit constants; obtaining a sharp `< 1` Lonely Runner certificate requires explicit constants at $t = O(n)$.

### 3.2 `PALOMAR-2026-12-08-000046` (Lean 4) & Sungkawichai–Trakulthongchai Polynomial Method
- **Status:** `OPEN` (literature statements inspected 2026-12-18; full source proofs not yet independently audited here).
- **Sources:** `PALOMAR-2026-12-08-000046` (2026-12-08, Lean-4 formalized registry entry); Sungkawichai–Trakulthongchai, `arXiv:2604.23906v3` (updated 2026-11-28).
- **Target wall #1 (PR #93's open $r > N/2$ question):** `PALOMAR-2026-12-08-000046` records an **exact upper-half deletion formula**,
  $$\mathrm{ML}([n] \setminus \{r\}) = \frac{1}{r} \quad \text{for all } \frac{n}{2} < r \le n,$$
  along with an affirmative resolution of **Zhang's Question 8.4** ($\mathrm{ML}([n] \setminus \{r\}) > 1/n$ for all $n \ge 3$ and $1 \le r \le n-1$). Comparing this directly against PR #93's lower-half ($r \le N/2$) escape windows $I_{\mathrm{W}}(r), I_{\mathrm{DW}}(r)$ bears directly on PR #93's open high-index unshifted replacement problem.
- **Target wall #2 (untapped finite-field polynomial method):** `arXiv:2604.23906v3` uses a piecewise-constant residue map $\mathbf{r}_k(x) = (\lfloor (k+1)\{ix\} \rfloor)$ and the polynomial method to analytically eliminate the tight orbit $(1, 2, \dots, k) \pmod p$ for all primes $p > k^2 + k$ (tightened in Palomar's `tight_of_succ_prime` to $Q \ge k^2 + 1$). None of PRs #1–#93 have used this finite-field / mod-$p$ polynomial-lifting route yet.

### 3.3 Hunter–Worsley 1-Trees & Tomescu / Bukh 2-Tree Hypertrees (Height-Free Relaxation of PR #92's `Partial1`)
- **Status:** Underlying union inequalities `KNOWN` (Hunter 1976; Worsley 1982; Tomescu 1986; Bukh hypertree generalizations); LRC `< 1` effectiveness is `HYPOTHESIS`.
- **Mechanism:** For any spanning tree $T$ on $V$, Hunter–Worsley yields a completely height-free closed-form upper bound using **PR #88 Theorem 1's exact pairwise intersection**:
  $$\mu\!\left(\bigcup_{v \in V} B_v\right) \le \sum_{v \in V} \mu(B_v) - \sum_{(u,v) \in T} \mu(B_u \cap B_v).$$
- **Honest sharpness limit:** A 1-tree subtracts only $n - 1$ edges against $\sum \mu(B_v) = \frac{2n}{n+1} \approx 2$, so beating `1` requires average edge overlap $> \delta = \frac{1}{n+1}$ (typically achieved only by doubling-rich sets). This explains why arc-level `Partial1` (which chooses a different prior runner per arc) can drop `< 1` on PR #91's $n=40$ survivor even if a 1-tree remains $> 1$.
- **Upgraded candidate (2-trees / triangle hypertrees):** Tomescu / Bukh chordal 2-trees subtract $2n - 3$ pair overlaps and add back $n - 2$ triple overlaps:
  $$\mu\!\left(\bigcup B_v\right) \le \sum_v \mu(B_v) - \sum_{(u,v) \in E} \mu(B_u \cap B_v) + \sum_{(u,v,w) \in \Delta} \mu(B_u \cap B_v \cap B_w).$$
  Extending PR #88 Thm 1 by one dimension to an exact height-free closed form for $\mu(B_u \cap B_v \cap B_w)$ would make a greedy maximum-savings 2-tree completely height-free (zero $O(n \sum v_i)$ arc enumeration).
- **Caveat on Lopsided LLL / Positive Association:** PR #88 Check 1's positive-covariance dominance (`191` pos vs. `57` neg) helps survival pairwise, *but* Erdős–Spencer Lopsided LLL requires multi-set conditioning $\mathbb{P}(B_u \mid \bigcap_{w \in S} B_w^c) \le p$, not just pairwise covariance—confirming why PR #86's sequential BBMST filtration is the stronger constructive replacement here.

### 3.4 Arithmetic Circle Coverings & Dvoretzky–Shepp Percolation
- **Status:** `OPEN` (statement-inspected 2026-12-18; LRC applicability `HYPOTHESIS`).
- **Source:** `arXiv:2604.02005v1` (2026-04-02).
- **Mechanism & connection:** Compares deterministic arithmetic circle coverings $\{q_k x\}$ against Dvoretzky–Shepp random covering thresholds and separates **homogeneous** ($\|q_k \alpha\|$) vs. **inhomogeneous** ($\|q_k \alpha - \gamma\|$) covering behavior—including **Schmidt winning games** proving Hausdorff-dimension-1 uncovered sets for lacunary sequences. Offers a metric-covering parallel to PR #93's common-start vs. shifted asymmetry and a candidate non-measure escape method when union bounds hover near `1`.

### 3.5 Product-Window Fourier Dual ($H(t) = \prod_{j=1}^n W(v_j t)$)
- **Status:** Identity `KNOWN` (Bochner / Fourier analysis; also related to Beck–Everett product formulations); effectiveness past PR #89's exponential ceiling is `HYPOTHESIS`.
- **Mechanism:** For any smooth nonnegative window $W$ vanishing on $(-\delta, \delta)$ with $\widehat{W}(0) = 1 - 2\delta$ (optionally incorporating PR #85/#89's $C^1$ local origin notch),
  $$\int_{\mathbb{T}} \prod_{j=1}^n W(v_j t)\,dt = (1 - 2\delta)^n + \sum_{\substack{\mathbf{m} \neq \mathbf{0} \\ \mathbf{m}\cdot\mathbf{v} = 0}} \prod_{j=1}^n \widehat{W}(m_j).$$
- **Target wall (PR #89 Case-2 coprime tail above $e^{n/2}$):** High-height pairwise-coprime speeds lack short linear relations $\mathbf{m}\cdot\mathbf{v} = 0$, forcing every nonzero relation to have large $\|\mathbf{m}\|_1$ or large $\max |m_j|$, where $\prod |\widehat{W}(m_j)|$ decays rapidly—giving a height-free dual route beyond Check 6's exponential cap.

---

## 4. Recommended Next Three Falsifiable Checks

1. **Height-Free 1-Tree vs. 2-Tree Benchmark on PR #91 ($n=40$) & PR #92 ($n=80$) Hard-Core Survivors (`HYPOTHESIS`):**  
   Compute exact maximum-weight Hunter–Worsley 1-tree and greedy Tomescu 2-tree bounds in exact `Fraction` arithmetic.
   - *Pass criterion:* 2-tree drops `< 1` on both bosses, motivating an exact height-free 3-runner closed form extending PR #88 Thm 1.
   - *Failure / diagnostic criterion:* If 2-tree stays $\ge 1$, record the exact margin gap against arc-level `Partial1` to determine whether 3-trees or arc-level structure is essential.

2. **Prime-Anatomy Kernel $L_t(q,r)$ Diagnostic on Intermediate-GCD Cores (`HYPOTHESIS`):**  
   Compute $L_t(u, v)$ against exact PR #88 pairwise covariance across PR #91's $n=40$ survivor, PR #92's $n=80$ boss, Wills sets, and primes to test whether an explicit $L_t$ threshold cleanly separates the intermediate-GCD zone into rigid GCD subgraphs (PR #88) vs. near-independent averages (PR #89 / PR #86 BBMST).

3. **Cross-Check `PALOMAR-2026-12-08-000046` Against PR #93's $r > N/2$ Open Boundary (`OPEN`):**  
   Verify directly against the Lean-4 source how $\mathrm{ML}([n] \setminus \{r\}) = 1/r$ ($n/2 < r \le n$) interacts with PR #93's unshifted replacement problem ($|A(N)| < |R(N)|$), and assess whether the mod-$p$ polynomial tight-orbit elimination ($Q \ge k^2 + 1$) adds a new analytic wall near Wills.
