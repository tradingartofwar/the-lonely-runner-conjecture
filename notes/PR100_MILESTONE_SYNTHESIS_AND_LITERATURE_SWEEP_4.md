# 100-PR Milestone Synthesis & Literature Sweep #4 (2026-12-18)

**Date:** 2026-12-18  
**Claim status:** Mixed — classical theorems (`KNOWN`), recent 2025–2026 preprints (`OPEN` literature snapshots with statements inspected on 2026-12-18; source proofs not yet independently audited here), PR #1–#100 summary metrics (`OBSERVED` / `REPRODUCED` as reported in each cited PR; analytic proofs remain `HYPOTHESIS` pending independent human review), and proposed cross-PR / Subspace-Flatness bridges (`HYPOTHESIS` / `OPEN`).  
**AI-assistance disclosure:** AI-assisted 100-PR synthesis, prior-art audit, and literature snapshot prepared on 2026-12-18 for research continuity. Not an independent proof certificate; all cited open PRs and recent preprints require independent human mathematical review before promotion to `KNOWN`.

---

## 1. Snapshot of PRs #99–#100 (Completing the 100-PR Milestone)

All research PRs #3–#100 target `research/nov28-missing-representation` and remain `OPEN` as of `2026-12-18`:

- **[PR #99](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/99) (Product-Window Even B-Spline Fourier Dual):** Elementary 4-line peak bound (`HYPOTHESIS`, exact pure-`int`/`Fraction` checks `REPRODUCED` in `0.27s`) proving full **Shifted LRC** whenever the shortest nonzero integer relation satisfies $R_\infty(\mathbf{v}) \ge M^*(n) \sim \frac{e}{2\pi} n \ln n \approx 0.4326\,n\ln n$, yielding explicit deterministic zero-scale-gap families $> 10^{125}\times$ beyond PR #91's exponential coprime ceiling. *(See Section 3.1 below for critical prior-art comparison with Beck–Everett `arXiv:2609.06259v3` and the Dec 16–18, 2026 flatness breakthroughs.)*
- **[PR #100](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/100) (Audit #2 & Dual-Family Full-GCD `DP-DS` Upgrade for PRs #91–#99):** Independent adversarial edge-case audit across `3,000+` pure-`int`/`Fraction` checks (`REPRODUCED`, `5.71s`) finding **zero core formula errors**, documenting four clean hypothesis/statement corrections (scale-disjointness $\frac{\max(P_i, P_j)}{\gcd(P_i, P_j)} > m$ in PR #98 Thms 4A–4B; $N \ge 4$ / odd-prime qualifier in PR #94 Cor 2A; exact `pr91_coprime_ceiling` alignment in PR #99), and establishing two-way non-monotonicity between `Proper-Divisor` and `Full-GCD` `DP-DS`: on prime-free composite benchmarks (`Comp-18`, `Comp-28`), `Full-GCD` drops the bound by `-0.1246` to `-0.1800` (hitting exact zero slack `0.919273` where `PropDiv` failed at `1.0439`), so height-free `min(PropDiv, FullGCD)` strictly dominates both.

---

## 2. Three Unwired Cross-PR Bridges Across the 100-PR Corpus

Reviewing PRs #1–#100 end-to-end highlights three high-leverage connections between earlier PRs (#17, #54–#58, #65, #70) and the latest stack (#94–#100):

### 2.1 PR #55 + PR #58 + PR #65 Directly Attack PR #99's Exact Open Bottleneck (`HYPOTHESIS` / `OPEN`)
- **The bottleneck shared by PRs #96–#99:** High-height consecutive primes `[1009..1171]` defeat *both* recent engines:
  - `DP-DS` / `Seq-GK` (PRs #96–#98) hit the provable independent-event ceiling $\frac{19}{18} \approx 1.0556$ / $\ln 3 \approx 1.0986$ (`1.0485` / `1.0458 > 1`).
  - PR #99's single-relation Fourier dual breaks because `[1009..1171]` contains a single additive quadruplet (`1019 - 1013 - 1039 + 1033 = 0`, giving $R_\infty = 1 < M^*(n)$).
- **Existing unwired countermeasure inside PRs #54–#65:** **[PR #55](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/55)** (*Matroid-Rank Stratified Syzygy-Tolerant Degree-5 Dispersion*, consolidated in **[PR #56](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/56)** and extended in **[PR #58](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/58)** and **[PR #65](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/65)**) is unaffected by isolated $R_\infty = 1$ relations:
  - PR #55 tolerates **100% disjoint 4-quadruplets** (all $n \ge 4$) and **100% 3-APs** ($n \ge 55$; lowered to $n \ge 12$ in PR #58) unconditionally, and PR #65 certified `Primes (25)` under $\sin^5 + P_5^{(6)}$.
  - PR #55 fails *only* under **matroid rank collapse** ($\mathcal{L}_{\mathrm{rank}}(V; H_n) > \frac{1}{30}$)—dense coherent low-rank additive structure, which is precisely where PR #52/#53 (Latent-Torus GAP unwrapping), PR #87 (Equal-Leverage $k$-D GAPs), and PR #97–#100 (`Dual-Family DP-DS` + $\|\mathbf{b}_1\|_2$) operate best.
- **Architectural consequence:** Wiring relation forcing (PR #99 / Beck–Everett) -> matroid-rank stratified dispersion (PR #55) -> `Dual-Family DP-DS` / GAP unwrapping replaces a single-relation fragility with a quantitative rank-collapse threshold.

### 2.2 Discrete–Continuous Möbius Duality: PR #70 + PR #96–#100 (`OBSERVED` -> `HYPOTHESIS`)
- **[PR #70](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/70)** uses discrete Ramanujan-totient measures $\nu_q^*$ (exact Ramanujan sums $c_q(v) = \mu(q/g)\frac{\varphi(q)}{\varphi(q/g)}$) to certify zero-measure tight sets (Wills up to $n=1000$, `Almost-Wills` for all $n \ge 2$) where every continuous density $d\mu \ll dt$ must yield `0`.
- **[PR #96](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/96) Theorem 3A** independently recovers exact integer Möbius weights ($w_1^{(v)} = 1 - \varphi(v) - \mu(v)$, $w_d^{(v)} = -\mu(v/d)$) yielding literal zero slack on Wills $\{1..N\}$ in continuous Lebesgue `Seq-GK`.
- Both reflect the same Möbius orthogonality on the divisibility poset; pairing PR #70 (discrete) with PR #96–#100 (continuous `Dual-Family DP-DS`) covers both tight zero-measure sets and $10^{50}$ multi-scale sets.

### 2.3 Shared Orthogonal-Lattice Backbone: PR #17 + PR #98 + PR #99 (`OBSERVED` -> `OPEN`)
- **[PR #17](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/17)** (Gaussian–Banaszczyk $\ell_2$ leave-one-out) controls the covolume $\det(\Lambda(\mathbf{v})) = \|\mathbf{v}\|_2$ of $\Lambda(\mathbf{v}) = \mathbf{v}^\perp \cap \mathbb{Z}^n$.
- **PR #99** bounds its first successive minimum $\lambda_1^{(\infty)}(\Lambda(\mathbf{v}))$.
- **PR #98** exploits the Gauss-reduced 2D basis $\mathbf{b}_1$ of every 3-runner sublattice $\Lambda(u, v, w)$.
- Treating $\Lambda(\mathbf{v})$ and its higher-dimensional lattice quotients as a single geometric object connects directly to the Dec 2026 Subspace Flatness results in Section 3.1.

---

## 3. Literature Sweep #4: Critical Prior-Art Checks & New Late-2026 Results

*Note: All 2025–2026 preprints below are recorded as `OPEN` literature snapshots inspected on `2026-12-18` (abstracts/HTML inspected; full proofs not independently audited here) unless marked `KNOWN`.*

### 3.1 Critical Prior-Art Catch for PR #99/#100 + Dec 16–18, 2026 Flatness & Subspace Flatness Breakthroughs

1. **Prior-art catch — Beck & Everett, `arXiv:2609.06259v3` (2026-11-24, *Lonely Runner Relations*):**
   - **Section 2 (Theorem 2)** *already proves* the common-start parity-filtered product-window theorem listed as open in PR #100! Using the cosine-bump autocorrelation window $W_h(x) = \sum_{r\in\mathbb{Z}} (-1)^r a_r e^{2\pi i r x}$ ($a_r = |\widehat{\psi}_h(r)|^2 \ge 0$), Beck & Everett prove that every common-start LRC counterexample or tight instance admits a **harmful (odd-sum: $\sum_{j=1}^n m_j$ odd)** integer relation $\mathbf{m}\cdot\mathbf{v} = 0$ with
     $$\|\mathbf{m}\|_2 \le \frac{2(n+1)}{\sqrt{n-1}} \qquad \text{and} \qquad \|\mathbf{m}\|_1 \le 2n + 3.$$
   - This is strictly stronger than PR #99's $\|\mathbf{m}\|_\infty < 0.4326\,n\ln n$ for common-start LRC (linear in $\ell_1$, not $n\ln n$ in $\ell_\infty$). PR #99's even B-spline proof remains a clean elementary proof for **Shifted** LRC, and should explicitly cite Beck–Everett Theorems 2 & 5 to maintain novelty discipline.
   - **Section 3 (Theorem 5)** proves geometrically (for **both** shifted and unshifted LRC, with arbitrary threshold $\lambda \in (0, 1/2)$) that if the centrally symmetric Lonely Runner zonotope $\mathsf{Z}_{\lambda, \gamma}(\mathbf{v}, \mathbf{s}) = \mathbf{s} + [\lambda, 1-\lambda]^n + [0, \gamma]\mathbf{v}$ is hollow, then there exists a nonzero integer relation $\mathbf{m}\cdot\mathbf{v} = 0$ with
     $$0 < \|\mathbf{m}\|_1 \le \frac{\operatorname{flt}(n)}{1 - 2\lambda},$$
     explicitly noting that $\operatorname{flt}(n)$ may be replaced by the flatness constant for centrally symmetric polytopes or zonotopes.

2. **Dec 16–18, 2026 Resolution of the Flatness & Subspace Flatness Conjectures (`OPEN` preprints pending peer review):**
   - **Jun Wang & Fei Xue, `arXiv:2612.28987v1`** (*The flatness and subspace flatness conjectures*, posted `2026-12-17` / `2026-12-18`): announces proofs of
     $$\operatorname{Flt}(n) \le \frac{2n}{(n+1)^{1/n}} \sim 2n, \qquad \operatorname{Flt}_{\mathrm{sym}}(n) = n \;\text{(sharp for centrally symmetric hollow bodies)},$$
     and the Kannan–Lovász Subspace Flatness Conjecture: for every hollow convex body $K \subset \mathbb{R}^n$ and full-rank lattice $\Lambda$, there exists a $d$-dimensional lattice projection $\pi_d$ ($1 \le d \le n$) with
     $$\left(\frac{\operatorname{vol}_d(\pi_d K)}{\det(\pi_d \Lambda)}\right)^{1/d} \le C_{\mathrm{KL}}(n) \le e\log n + O(1).$$
   - **Song & Zhang (Microsoft Research), `arXiv:2612.24261v1`** (*Resolving the Subspace Flatness Conjecture*, posted `2026-12-16`): independently announces $\mu(\Lambda, K)/R(\Lambda, K) \le 4.78\log(1 + 0.19n)$ and optimal classical flatness constant $2$.

3. **Immediate Conditional Consequences for LRC (`HYPOTHESIS` conditional on peer review of Wang–Xue):**
   - **Factor-of-2 sharpening (Shifted & Unshifted LRC):** Because $\mathsf{Z}_{\lambda, \gamma}(\mathbf{v}, \mathbf{s})$ is centrally symmetric, substituting $\operatorname{Flt}_{\mathrm{sym}}(n) = n$ into Beck–Everett Theorem 5 at $\lambda = \frac{1}{n+1}$ yields
     $$0 < \|\mathbf{m}\|_1 \le \left\lfloor \frac{n(n+1)}{n-1} \right\rfloor = n + 2 \qquad (\text{for all } n \ge 4),$$
     cutting Beck–Everett's $2n + 3$ bound in half and holding even in the **shifted** setting!
   - **Subspace Flatness -> Multi-Relation Sublattice Forcing (`OPEN`):** Applying Wang–Xue's Subspace Flatness bound ($C_{\mathrm{KL}}(n) \le e\log n + O(1)$) to $\mathsf{Z}_{\lambda, \gamma}(\mathbf{v}, \mathbf{s})$ with $\gamma \to \infty$ forces $\mathbf{v} \in \ker \pi_d$, so $\operatorname{im}(\pi_d^\top) \subset \Lambda(\mathbf{v}) = \mathbf{v}^\perp \cap \mathbb{Z}^n$ yields **$d$ linearly independent integer relations** $M = [\mathbf{m}_1, \dots, \mathbf{m}_d]$ satisfying a projected $d$-volume bound
     $$\left(\frac{(1 - 2\delta)^d \sum_{|I|=d} |\det M_I|}{\det(\pi_d \mathbb{Z}^n)}\right)^{1/d} \le e\log n + O(1).$$
     Unlike 1D flatness (one relation), this directly probes **multi-relation / rank-collapse structure** (bridging PR #99 toward PR #55 and PR #98's $\|\mathbf{b}_1\|_2$).

### 3.2 Prior-Art Check & Mixed-Threshold Reduction for PRs #97–#98: Alathea Jensen (`arXiv:2605.27941v1`, 2026-05-27)
- *Title:* **Mixed thresholds in the Lonely Runner Conjecture.**
- **Prior-art check for PR #97 Theorem 1:** Derives *"an exact two-function integral formula for unequal thresholds"* via Fourier series for distance-threshold indicators; PR #97 Theorem 1 should be compared directly against Jensen's formula for proper attribution and notation comparison.
- **New tool (Lemma 3.1 — AP Threshold-Transformation Reduction):** Proves an exact summation identity showing that summing a fixed distance threshold over an arithmetic progression of times produces a new runner with a transformed mixed threshold (`safe(lcm(s, m), ||m_hat * delta||, t)`), generalizing Barajas–Serra's Prime Filtering Lemma into mixed-threshold case reductions—a natural companion to PR #97–#98's multi-radius oracles.

### 3.3 Arithmetic Structure of Lonely Runner Spectra: Tanupat Trakulthongchai (`arXiv:2611.38398v1`, 2026-11-28)
- Generalizes Jain–Kravitz to arbitrary codimension-1 subtori (`Theorem 1.3`) and proves (`Theorem 1.5`) that the full classical Lonely Runner spectrum $\mathcal{S}_k(\mathbb{T}^n)\setminus\{0\}$ is a union of reciprocals of arithmetic progressions $1/\operatorname{Prog}(\alpha, \beta)$ arising from $(k+1)$-dimensional subtori $U$ with $D(U) = 0$.
- **Connection to Beck–Everett + PR #99:** Explicitly notes (Section 1.2) that Beck–Everett's finite hyperplane list reduces LRC to proving $\max \mathcal{S}_1(H_\lambda) \le \frac{1}{2} - \frac{1}{n+1}$ on finitely many codimension-1 subtori $H_\lambda$, where Lemma 2.1 proves minima on $H_\lambda$ are always attained on **1D rational lines** $C_j \cap H_\lambda$.

### 3.4 Sharper Shifted-LRC Local Replacements: Chengyi Fang (`hexagon:2611.01188v1`, 2026-11-27)
- *Title:* **Compatible local replacements for shifted lonely runners** (AI-assisted; Lean 4.35 verification of explicit cover and counting lemmas; cites Blanco–Criado–Santos `arXiv:2603.24784v4`, Poliakova `arXiv:2609.23952v1`, Zhang `arXiv:2608.13599v3`).
- Combines three of Poliakova's rules with compatible phase selection to sharpen the shifted-LRC failure rate from $E_n \ge \lfloor n/287 \rfloor$ to **$E_n \ge \lfloor n/125 \rfloor$** (explicit Lean-verified `476`-runner cover at radius $\le 1/481$), plus a finite decision procedure for odd-speed local affine replacements. Provides a stronger shifted-LRC adversarial testbed for PRs #93–#94.

### 3.5 Quantitative Integer BSG/Freiman & Pairwise-Independence Union Ceilings
- **Quantitative integer BSG/Freiman (`arXiv:2611.04644`, 2026-11-04; hypergraph BSG `arXiv:2501.06131v2`, 2025-03-27):** Improves Shkredov's quantitative integer BSG/Freiman bounds—directly relevant to PR #55/#56 Open Bridge B (converting matroid rank collapse $\mathcal{L}_{\mathrm{rank}} > 1/30$ into GAP structure).
- **Tight Pairwise-Independence Union Bounds (`arXiv:2006.00516v6`, *SIAM J. Optim.*, `KNOWN`; Bukszár–Prékopa multitrees, `KNOWN`):** Proves that *any* union bound using only marginal and pairwise probabilities suffers a sharp `4/3` correlation gap on pairwise-independent events—explaining theoretically why PR #96's 1-tree failed and why higher-order bounds (Prékopa's degree-3 binomial-moment LP using PR #98's exact triple oracle, or PR #55/PR #65's degree-5 sieves) are structurally necessary past the independence ceiling.

---

## 4. Top Four Falsifiable Next Checks for PR #101+

1. **Subspace Flatness Diagnostic on the Lonely Runner Zonotope $\mathsf{Z}_{\lambda, \gamma}(\mathbf{v}, \mathbf{s})$ (`HYPOTHESIS` / `OPEN`):**  
   Derive explicitly what Wang–Xue's $C_{\mathrm{KL}}(n) \le e\log n + O(1)$ forces on $d$-dimensional relation sublattices ($d = 1, 2, 3, \dots$) of $\Lambda(\mathbf{v}) = \mathbf{v}^\perp \cap \mathbb{Z}^n$, and check whether small-$d$ low-volume projections force either small $\|\mathbf{b}_1\|_2$ (PR #98) or matroid rank collapse (PR #55).
2. **PR #55 Matroid-Rank Dispersion on PR #99's `[1009..1171]` Consecutive-Prime Benchmark (`HYPOTHESIS`):**  
   Run exact pure-`Fraction` PR #55 (`Q_5` + $\mathcal{L}_{\mathrm{rank}}$) on `[1009..1171]` (where both PR #96–#98 `DP-DS` and PR #99 fail) to test whether wiring PR #55 + Beck–Everett (`\|\mathbf{m}\|_1 \le 2n+3` / Wang–Xue $n+2$) cleanly closes the low-GCD short-quadruplet regime.
3. **Prior-Art Citation & Formula Comparison Audit on PR #97 and PR #99 (`OPEN`):**  
   - Compare PR #97 Theorem 1 directly against Jensen (`arXiv:2605.27941v1`) and test whether Jensen's Lemma 3.1 AP mixed-threshold reduction pairs with PR #97–#98's multi-radius engine.
   - Cite Beck–Everett (`arXiv:2609.06259v3`, Thms 2 & 5) and Wang–Xue (`arXiv:2612.28987v1`) in PR #99 so common-start parity-filtered forcing builds on—rather than duplicates—Beck–Everett's $\|\mathbf{m}\|_1 \le 2n+3$ bound.
4. **Common-Start Shattering Check on Fang's `476`-Runner ($n/125$) Shifted Cover (`hexagon:2611.01188v1`) (`HYPOTHESIS`):**  
   Extend PR #93–#94's common-start obstruction verifier to Fang's sharper compatible-phase local replacement rules to verify whether zero shift ($s_i = 0$) shatters them with the same rigidity seen on Poliakova's `9 -> 8` and `19 -> 17` rules.
