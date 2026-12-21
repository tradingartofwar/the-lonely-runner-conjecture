# Canonical Theorems Index (Consolidation Draft)

**Date:** 2026-12-21  
**Base commit:** `c8a287f52ef0066d2ba6247094bdeba023825081` (`main`)  
**Status:** `OBSERVED` (index of open PR proof candidates and cross-model review verdicts) · All analytic proofs below remain `HYPOTHESIS` / proof candidates pending independent human mathematical review per [CLAIM_STATUS.md](../CLAIM_STATUS.md).

## Why this index exists

Between December 12 and December 19, 2026, ~110 open research PRs (`#14–#124`) accumulated ahead of `main`. Following Claude's independent cross-model review ([PR #125](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/125), `research/visiting-notes/2026-12-20-neon-pr-review.md`), this file surfaces **at most 10 canonical theorem candidates** with exact family scope, explicit non-subsumption notes against known literature, and preserved refutations—so an outside mathematician or new contributor can inspect the strongest results in minutes rather than wading through ~124 unmerged PRs.

> **Consolidation posture:** Pause broad new research PRs until the vetted entries below are cleaned up (family-accurate titles, self-contained proofs) and merged into `main`, with superseded or purely exploratory PRs closed with pointers back to this index.

---

## Tier 1 — Primary Candidates for External Mathematical Review

These four entries have undergone cross-model inspection beyond internal self-audits. Novelty remains `OPEN` on every entry until checked by domain specialists.

| ID | Source PR | Exact statement & speed family | Verification status | Why not obviously implied by known work / key caveats |
| --- | --- | --- | --- | --- |
| **CT-01** | [PR #16](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/16) (Thm 5) | **Dolph–Chebyshev telescoping finite-checking bound:** For $N \ge 7$ total runners ($k = N-1$ moving), primitive tight/counterexample speed sets satisfy $\max d_i \le N^{(3/2)N + o(N \log N)}$. | `HYPOTHESIS`; proof read step-by-step and bound independently recomputed by Claude (`REPRODUCED` in PR #125); exact big-integer table in PR #16. | Beats Malikiosis–Santos–Schymura's $N^{2N}$ exponent for all $N \ge 7$ using elementary Fourier analysis (no geometry of numbers). **Caveat:** Asymptotic gain only—trails Allikvere (`arXiv:2609.02604`) Rem. 3.9 for $N < 1859$ and Thm 3.8 for $N \le 26$. Novelty `OPEN`. |
| **CT-02** | [PR #33](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/33) (Thm 1) | **Constructive LRC for proper 2D non-negative GAPs:** Every proper 2D non-negative generalized arithmetic progression $V = \{a_1\alpha_1 + a_2\alpha_2 : 0 \le a_j \le L_j\} \setminus \{0\}$ ($n = (L_1+1)(L_2+1)-1$) satisfies $\mathrm{ML}(V) \ge \frac{1}{n+1}$, with strict inequality iff $V$ is not a scaled Wills set $g\cdot\{1,\dots,n\}$. | `HYPOTHESIS`; 5-line Bézout-slicing proof read line-by-line by Claude (`REPRODUCED` in PR #125); exact `Fraction` checks in PR #33. | Proper 2D GAPs contain $\Theta(n^2)$ Schur triples (violating Beck–Everett Thm 2's short-relation exclusion), are non-lacunary (evading Barajas–Serra / Dubickas / Perarnau–Serra), and allow arbitrary height (evading bounded-height theorems). Novelty `OPEN`. |
| **CT-03** | [PR #81](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/81) (Thm 1 & Cor. 1) | **Elementary zero-$n_0$ prime-ceiling bounded-height LRC:** For $n \ge 5$ and prime $p = 2n+1-2g \le 2n+1$ with $4g+1 < n$, every $n$-element $V \subset \{1,\dots,p-1\}$ satisfies LRC at an explicit closed-form rational witness; yields effective all-$n$ constants starting at $\max V \le \lfloor \frac{22}{13}n \rfloor$ for all $n \ge 1$ and $2n - O(n/\ln^2 n)$ via Nagura/Dusart. | `HYPOTHESIS`; non-triviality of Hole-to-Double pairing confirmed by Claude (PR #125); 15-line proof checked line-by-line during Dec 21 consolidation; exact rational checks in PR #81. | Unlike asymptotic bounded-height results (Tao 2018, Bohman–Peng 2022) that carry ineffective or large $n_0$, this gives a 15-line zero-compactness explicit witness for every $n \ge 1$ including composite $2n+1$. **Prior-art check required (`OPEN`):** compare directly against survey `arXiv:2409.20160` §8 ("speeds linear in $n$") and Dec 2026 preprints (`arXiv:2612.20846v1`, Dumitru–Nacu `2612.01658v1`). |
| **CT-04** | [PR #54](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/54) (**Thm 2B only** — rescoped) | **Windowed 5-body dispersion behind an arbitrary slow core:** For $V = V_{\mathrm{slow}} \cup V_{\mathrm{fast}}$ where $V_{\mathrm{slow}}$ leaves a safe gap $J$ of width $|J| > 0$ and every nonzero 5-body height-$\le H_n$ combination of $V_{\mathrm{fast}}$ satisfies $|\sum h_a v_{i_a}| \ge 21 k^{5/4}/|J|$, cubic $B$-spline windowing on $J$ gives $\mathrm{ML}(V) > \frac{1}{n+1}$. | `HYPOTHESIS`; rescoped per Claude's PR #125 review; exact `Fraction` checks in PR #54. | **Rescoped:** PR #54's headline flat-ratio family (Cor. 2.1, $V=\{M+b_i\}$) is **already implied by Beck–Everett Thm 2** (see Refutations below). Thm 2B is not subsumed by Beck–Everett Thm 2 because $V_{\mathrm{slow}}$ may contain arbitrary short odd-sum relations (e.g., Wills cores), while the zero-wing window $W_J$ isolates $V_{\mathrm{fast}}$ inside $J$. Novelty `OPEN`. |

---

## Tier 2 — Active-Spine Candidates Pending Full Cross-Model Proof & Prior-Art Audit

These two results represent the cleanest structural tools from the post-PR #100 stack (`#102–#124`), kept separate from Tier 1 until their transfer/proof steps receive a line-by-line cross-model and prior-art audit.

| ID | Source PR | Exact statement & speed family | Verification status | Why not obviously implied by known work / open audit boundary |
| --- | --- | --- | --- | --- |
| **CT-05** | [PR #105](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/105) (Thm 1) | **Matroid-rank-density $k$-torus lower bound:** For nonzero integer vectors $c_1,\dots,c_n \in \mathbb{Z}^k$ and arbitrary shifts $\beta_i$, $\sup_{x \in \mathbb{T}^k} \min_i \|c_i \cdot x - \beta_i\| \ge \frac{1}{2\rho_{\mathrm{mat}}(C)}$. | `HYPOTHESIS`; no counterexample found in Claude's numerical grid/Monte Carlo check (`OBSERVED` in PR #125). | Generalizes the 1D $1/(2n)$ union bound to $\mathbb{T}^k$ without full-spark assumptions. **Open audit boundary:** Applying Thm 1 back to 1D integer speeds depends on the GAP latent-torus transfer (`#52`, `#103`, `#104`), which has not yet had a line-by-line cross-model check. |
| **CT-06** | [PR #114](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/114) (Thm 1) | **Sharp $g$-orbit union coupling & exact $g=2$ half-shift doubling identity:** For any $S \subset g\mathbb{Z}$ and arbitrary tail $T$, $g_{S\cup T}(\delta) \ge \frac{1}{g}(g_S(\delta) + \mu(\mathcal{U}_g(T;\delta)) - 1)_+$; for odd $T$, $\mu(\mathcal{U}_2(T;\delta)) = 2 g_T(\delta) - g_T(2\delta)$ strictly dominates $L^2$ Cauchy–Schwarz everywhere. | `HYPOTHESIS`; internal exact checks in PR #114; cross-model line-by-line proof & prior-art audit `OPEN`. | Height-free, zero-$w_A$, zero-induction coupling between a common-divisor block and an arbitrary coprime tail (no lacunary, bounded-height, or Beck–Everett assumptions). Needs independent cross-model verification before promotion to Tier 1. |

---

## Preserved Refutations and Prior-Art Subsumptions

Per [AGENTS.md](../AGENTS.md), refuted claims and prior-art catches are preserved explicitly rather than silently dropped:

- **PR #54 Corollary 2.1 (`KNOWN` / subsumed — caught by Claude in PR #125, re-verified 2026-12-21):** For $V = \{M + b_i\}$ with $M > (2n+3)b_{\max}$, any integer vector $m$ with odd $\sum m_i$ and $\|m\|_1 \le 2n+3$ satisfies $|\sum m_i| M \ge M > (2n+3)b_{\max} \ge |\sum m_i b_i|$, so no such relation vanishes; Beck–Everett (`arXiv:2609.06259`) Thm 2 already establishes LRC for this family. Rescope PR #54 to Theorem 2B.
- **PR #99 common-start product-window bound (`KNOWN` / subsumed — logged in PR #101):** Strictly weaker in the common-start case than Beck–Everett (`arXiv:2609.06259v3`) Thm 2 ($\|m\|_1 \le 2n+3$, odd $\sum m_j$).
- **PR #45 (`DISPROVEN` — refuted and recovered in PR #46):** Preserved as an explicit self-refutation record.
- **PR #121 Thm 3 & PR #123 Thm 2A(2)/2B (`DISPROVEN`):** Explicit negative counterexamples preserved in their respective PRs.

---

## Scope & Hygiene Rules Adopted from Cross-Model Review

1. **Name the exact speed family in PR titles.** Reserve *"full LRC"*, *"universal"*, or *"unconditional"* strictly for statements covering all speed sets; otherwise write *"LRC for [specific family]"*.
2. **Label small-$n$ exhaustive sweeps accurately.** Because Allikvere (`arXiv:2609.02604`) proved LRC through $N \le 15$ total runners (14 moving), exhaustive sweeps for $n \le 13$ moving runners are **sieve/certificate failure diagnostics and regression tests**, never evidence for all-$n$ LRC.
3. **Require a prior-art non-subsumption check before opening new research PRs.** Every candidate theorem must explicitly state why it is not already implied by Beck–Everett Thm 2, Allikvere, Malikiosis–Santos–Schymura, Tao, Wills, or lacunary bounds.

---

## Prioritized Next Research Directions (Post-Consolidation)

Once the Tier 1 entries are cleaned up and merged to `main`, three concrete directions from Claude's review have the clearest mathematical leverage:

1. **PR #16 × Allikvere hybrid (highest leverage):** Feed PR #16's Dolph–Chebyshev short relations (logarithmic box size) into Allikvere's Korkine–Zolotarev / Gram–Schmidt bookkeeping, replacing the loose $\ell_\infty$-box + Hadamard determinant step. This is the one direction that could reduce the finite-checking bound in the active frontier range ($N = 16$).
2. **Tightening the Hadamard factor in PR #16:** Investigate lattice-adapted relations to replace the $(N-2)^{(N-2)/2}$ factor and push the asymptotic exponent toward $N^{N + o(N)}$.
3. **PR #33 in dimension 3:** Explore when the 1D line $(u_1 t, u_2 t, u_3 t) \bmod \mathbb{Z}^3$ meets the lonely simplex $\Delta_+(1/(n+1))$ using exact `fractions.Fraction` arithmetic on small 3D GAPs.
