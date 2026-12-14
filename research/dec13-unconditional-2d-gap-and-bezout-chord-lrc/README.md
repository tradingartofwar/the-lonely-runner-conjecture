# Unconditional 2D Non-Negative GAP LRC, Signed 2D GAPs, and Zero-Basis-Height Bézout Chord Tilting

- **Date:** December 13, 2026
- **Status:** Theorems 1–4 are `HYPOTHESIS` (unreviewed proof candidates); exact rational computations in [`check_unconditional_2d_gap_and_bezout_chord_lrc.py`](check_unconditional_2d_gap_and_bezout_chord_lrc.py) are `REPRODUCED` / `OBSERVED`.

## Contents

- [`UNCONDITIONAL_2D_GAP_AND_BEZOUT_CHORD_LRC.md`](UNCONDITIONAL_2D_GAP_AND_BEZOUT_CHORD_LRC.md): Self-contained proofs of Theorems 1–4:
  1. **Theorem 1 (`HYPOTHESIS`):** 5-line **unconditional constructive proof** of full LRC ($\mathrm{ML}(V) \ge \frac{1}{n + 1}$, strict $>$ iff $V$ is not a scaled Wills progression $g \cdot \{1, \dots, n\}$) for **every** proper 2D non-negative GAP $\{a_1 \alpha_1 + a_2 \alpha_2 : 0 \le a_j \le L_j\} \setminus \{0\}$ with zero hypothesis on $(\alpha_1, \alpha_2)$, plus explicit super-LRC bound $\frac{\max(V/g) - L_1 L_2}{(L_1 + L_2 + 1)\max(V/g)}$.
  2. **Theorem 2 (`HYPOTHESIS`):** Signed 2D GAPs $\{a_1 u_1 + a_2 u_2 : 1 \le a_1 \le L_1,\; |a_2| \le L_2\} \subset \mathbb{Z}_{>0}$ via 1-line vertical-diagonal Bézout pullback — unconditional for all $L_1 \in \{1, 2\}$ (except Wills) and all $L_1 \ge 3$ with $4 L_1 u_1 > (L_1 + 1)(n + 1)$.
  3. **Theorem 3 (`HYPOTHESIS`):** Fourier-free Bézout slicing for two arbitrary progressions ($u_2 \frac{m_2}{m_1} + u_1 \frac{m_1}{m_2} > n + 1$; $u_1 + u_2 > n + 1$ for equal sizes) and two arbitrary LRC-satisfying blocks (unconditional for $|A_j| \le 7$ via Rosenfeld 2025).
  4. **Theorem 4 (`HYPOTHESIS`):** Zero-basis-height hybrid full LRC via 1D Fejér tilting on the widest Bézout simplex chord ($E_{\mathrm{vol}} = 0$ identically), certified analytically and via exact 1D integration on tiny-basis 2D GAPs + tight Wills AP tails.
- [`check_unconditional_2d_gap_and_bezout_chord_lrc.py`](check_unconditional_2d_gap_and_bezout_chord_lrc.py): 100% pure `fractions.Fraction` and integer verifier covering Checks 1–4 (11,600+ constructive verifications).

## Reproduce

```bash
python3 -W error research/dec13-unconditional-2d-gap-and-bezout-chord-lrc/check_unconditional_2d_gap_and_bezout_chord_lrc.py
```
