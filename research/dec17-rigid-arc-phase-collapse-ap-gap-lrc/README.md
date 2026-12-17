# Rigid-Arc & Phase-Collapse AP / 2D-GAP Block Annihilation Inside Safe Core Intervals

This research package closes PR #77's ratio-1 dense-block gap with four elementary, zero-probability, closed-form theorems for **consecutive blocks, arbitrary arithmetic progressions, and coprime 2D-GAPs** sitting above an arbitrary dense core — certifying up to **`95%` dense blocks** with zero lacunarity and peeling additional chaotic tails down to a **`1.46x` scale gap**.

## Key Results

- **Theorem 1 (`HYPOTHESIS` / `REPRODUCED`) — 5-Line Rigid-Arc Consecutive-Block Theorem:** For $V = V_{\mathrm{slow}} \sqcup \{a, a+1, \dots, a+k-1\}$, the explicit closed-form rational $t_* = \frac{\lceil a t_{\mathrm{lo}} - \delta \rceil + \delta}{a}$ certifies full LRC unconditionally for all $n$ (verified on PR #77's `4B` at `65%` via $t_* = \frac{203}{15150}$, up to **`90%` and `95%` consecutive blocks at $n = 1000$**, and shifted core $v_{\min} = 17$ at `1.25x` gap).
- **Theorem 2 (`HYPOTHESIS` / `REPRODUCED`) — Exact Phase-Collapse AP-Block Theorem:** For $V_{\mathrm{AP}} = \{a + jd : 0 \le j < k\}$ ($d \nmid a$), any $t_* = \frac{r}{d} \in J$ with $\left\|\frac{r a'}{d'}\right\| \ge \delta$ collapses all $k$ AP runners onto a single lonely point — unconditionally guaranteed whenever $N_d \ge \lceil 2\delta / \|a'/d'\| \rceil + 1$ (verified on a **zero-gap `90%` AP block at $n = 1000$** starting at $a = 101$ right after core $\{1..100\}$!).
- **Theorem 3 (`HYPOTHESIS` / `REPRODUCED`) — Core + Huge AP/Consecutive Block + Sub-$1.5\times$ Chaotic Tail:** Expanding around $t_0 = \frac{r}{d}$ yields a full two-sided safe sub-interval $I_{\mathrm{AP}}$ (width $\frac{1 - 2\delta}{M_{\mathrm{AP}}}$), certifying `15%` core + `50%` AP + `35%` chaotic/exponential tail (`<= 10^20`) at a **`1.46x` gap** (`ExactHann = 0.912 < 1`), and `20%` core + `40%` consecutive + `40%` chaotic tail (`ExactHann = 0.817 < 1`).
- **Theorem 4 (`HYPOTHESIS` / `REPRODUCED`) — Nested Coprime 2D-GAP Collapse:** Certifies `20%` core + `80%` coprime 2D-GAP (`16x5`, $d_1 = 37, d_2 = 593$) directly at $t_* = \frac{1}{37}$, and `15%` core + `50%` coprime 2D-GAP + `35%` chaotic tail at a **`1.71x` gap** (`ExactHann = 0.786 < 1`).

## Files

- [`RIGID_ARC_PHASE_COLLAPSE_AP_GAP_LRC.md`](RIGID_ARC_PHASE_COLLAPSE_AP_GAP_LRC.md) — Complete analytic proofs, tables, and honest boundary analysis.
- [`check_rigid_arc_phase_collapse_ap_gap_lrc.py`](check_rigid_arc_phase_collapse_ap_gap_lrc.py) — 100% pure-`Fraction` / pure-integer verification suite (`6/6` checks, zero floats in math).

## Run Verification

```bash
python3 -W error research/dec17-rigid-arc-phase-collapse-ap-gap-lrc/check_rigid_arc_phase_collapse_ap_gap_lrc.py
python3 -m unittest discover -s tests
```
