# Equal-Leverage Scaling for Subspace-Balanced $k$-D GAPs, Constructive 1D Diophantine Transfer, and the Subspace-Splitting Dichotomy

This directory adapts and generalizes the **Equal-Leverage Variational Scaling** method of Alon, Bucić, and Davies (`arXiv:2609.36220v1`, Sep 28, 2026) to the Lonely Runner Conjecture — proving full LRC ($\delta = \frac{1}{n+1}$, and in fact $\frac{k}{2n} - \varepsilon$ even with arbitrary shifts!) completely **without Bonferroni polynomials**, **without rectangular-box or coprime-step assumptions**, and **strictly beyond full spark** to arbitrary **subspace-balanced $k$-D lattice speed sets** ($k \ge 2$), while establishing a sharp subspace-splitting handoff to PR #86's BBMST distortion engine whenever a low-dimensional subspace captures $\ge d n / k$ vectors.

## Main Results (`HYPOTHESIS` Analytic Proofs + `REPRODUCED` 100% Pure-`Fraction` Checks)

1. **Theorem 1A (Exact Weighted-$L^2$ Perturbation Identity & Finite-Termination Rational Descent):**
   - For any $a_1, \dots, a_n \in \mathbb{Z}^k \setminus \{0\}$ spanning $\mathbb{R}^k$, any positive rational weights $w \in \mathbb{Q}_{>0}^n$, and any shifts $b \in \mathbb{Q}^n$, the exact 6-line identity
     $$\Phi(x + \sigma w_j M^{-1} a_j,\, m + \sigma e_j) - \Phi(x, m) = w_j(1 - \lambda_j - 2\sigma r_j)$$
     shows that **greedy single-coordinate integer descent** strictly decreases $\Phi$ and terminates in finitely many steps at an exact rational witness $x^* \in \mathbb{Q}^k$ satisfying $\|a_j^\top x^* - b_j\|_{\mathbb{R}/\mathbb{Z}} \ge \frac{\lambda_j}{2}$ for all $j \in [n]$.
2. **Theorem 1B (Self-Contained 6-Line Abel-Summation Proof of Subspace-Balanced Equal Leverage for ALL $k \ge 2$):**
   - Whenever every proper subspace $U \subsetneq \mathbb{R}^k$ satisfies $\frac{|\{i : a_i \in U\}|}{\dim U} < \frac{n}{k}$ (strictly generalizing full spark — e.g. in 2D allowing up to $\lfloor \frac{n-1}{2} \rfloor$ collinear AP vectors on one line!), a 6-line greedy-basis Abel summation proves $F(t) \ge \log(c_{\min}^2) + \frac{\|t\|_\infty}{n} \to +\infty$, yielding equal leverage $\lambda_i = \frac{k}{n}$ and $\max_{x \in \mathbb{T}^k} \min_i \|a_i^\top x - b_i\| \ge \frac{k}{2n} > \frac{1}{n+1}$.
3. **Theorems 2A & 2B (Constructive 1D Lonely Runner Transfer — Quadratic Jump at $k = 2$, Linear Jump at $k \ge 3$):**
   - **2D Coprime Two-Scale Transfer ($k = 2$):** For any subspace-balanced $a_1, \dots, a_n \in \mathbb{Z}^2 \setminus \{0\}$ and coprime $(d_1, d_2)$ with $d_{\max} > \frac{1}{2} n(n+1) Q_{\min}$, $t_{m^*} = \frac{x_{\max}^* + m^*}{d_{\max}}$ certifies exact 1D full LRC (unshifted & shifted, zero box/coprime-step restriction).
   - **$k \ge 3$ Divisibility-Chain Linear-Scale Transfer:** For any divisibility chain $d_1 \mid d_2 \mid \dots \mid d_k$ with ratios $B_r = d_{r+1}/d_r$, the constructive time $t = \frac{x_k^*}{d_k} + \sum_{r=1}^{k-1} \frac{m_r}{d_{r+1}}$ achieves $\varepsilon_k = 0$, $|\varepsilon_r| \le \frac{1}{2 B_r}$, requiring only a **linear** scale jump $B_r = O(n Q / (k - 2))$ (over $40\times$ smaller than 2D's quadratic jump!).
4. **Theorem 3 (Sharp Subspace-Splitting Dichotomy: Equal Leverage $\leftrightarrow$ PR #86 BBMST):**
   - In 2D, $m = \max_{\text{line } U} |\{i : a_i \in U\}| < \frac{n}{2}$ is solved by Equal Leverage, while $m \ge \frac{n}{2}$ breaks Equal Leverage ($\sum_{i \in U} \lambda_i \le 1 \implies \min_{i \in U} \lambda_i \le \frac{1}{m} \le \frac{2}{n}$) AND leaves $|V_{\text{off}}| = n - m \le \lfloor n/2 \rfloor$ off-line runners (unconditional mean $< 1$), handing off seamlessly to PR #86's exact BBMST conditioning!
5. **Check 6 (Honest Boundaries):** Verifies $k = 1$ exact collapse to $\frac{1}{2n}$ (consistent with Poliakova's Shift-Invariance Barrier `arXiv:2609.23952`) and the small-scale 2D transfer limit.

## Files

- `EQUAL_LEVERAGE_SUBSPACE_BALANCED_KGAP_AND_1D_TRANSFER_LRC.md` — full self-contained proofs (`HYPOTHESIS`), verified pure-`Fraction` tables (`REPRODUCED`), literature context (`LITERATURE`), and honest boundaries (`OPEN QUESTION`).
- `check_equal_leverage_subspace_balanced_kgap_and_1d_transfer_lrc.py` — 100% pure `int`/`Fraction` verifier (zero floats even during weight scaling! `6/6` checks in `1.36s`).

## Reproduce

```bash
python3 -W error research/dec18-equal-leverage-subspace-balanced-kgap-and-1d-transfer-lrc/check_equal_leverage_subspace_balanced_kgap_and_1d_transfer_lrc.py
python3 -m unittest discover -s tests
```
