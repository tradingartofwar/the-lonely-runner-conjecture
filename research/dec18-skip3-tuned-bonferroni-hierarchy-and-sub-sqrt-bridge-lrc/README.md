# The Universal Skip-3 Tuned-Root Bonferroni Family $P_{2d+1}^{\mathrm{skip}}$ and Closure of the Sub-$\sqrt{2n}$ Quadratic-Height Bridge

This directory directly attacks the exact sub-$\sqrt{2n}$ medium-spike gap ($K \in [10, \lfloor \sqrt{2n} \rfloor]$) isolated in PR #83 by introducing the infinite **Skip-3 Tuned-Root Bonferroni family** $P_{2d+1}^{\mathrm{skip}}$ ($d \ge 3$) and proving uniform $O(1/d)$ interior defect decay.

## Main Results (`HYPOTHESIS` Analytic Proofs + `REPRODUCED` Pure-`int`/`Fraction` Checks)

1. **Theorem 1A & 1B (Universal Skip-3 Tuned-Root Bonferroni Family $P_{2d+1}^{\mathrm{skip}}$):** For every integer $d \ge 3$, placing adjacent root pairs $(3j + 5, 3j + 6)$ after $\{1, 3, 4, 5, 6\}$ gives an odd-degree $(2d + 1)$ polynomial with $P_{2d+1}^{\mathrm{skip}}(m) \le \mathbf{1}_{m=0}$ everywhere, **$50\%$ wider threshold** $K_{\mathrm{crit}}(d) = 3d + 1$ (vs. $2d + 2$ for standard Bonferroni), an exact factorial-quotient formula for every interior defect, and uniform $O(1/d)$ analytic caps:
   $$R_{2d+1}^{\mathrm{skip}}(2) < \frac{1}{6d}, \qquad R_{2d+1}^{\mathrm{skip}}(3d - 2) < \frac{2}{27d}, \qquad \sum_{m=1}^{3d} R_{2d+1}^{\mathrm{skip}}(m) < \frac{55}{162 d} < \frac{1}{2d}.$$
2. **Theorem 2 (Closure of PR #83's Sub-$\sqrt{2n}$ Bridge):** Choosing $d(n) = \lfloor \frac{\sqrt{2n}}{3} \rfloor + 1$ pushes $K_{\mathrm{crit}} = 3d + 1 > \sqrt{2n}$ for every $n \ge 10$: every sub-$\sqrt{2n}$ collision spike incurs negligible defect ($< \frac{1}{6d}$, or $0$ on two-thirds of integers) with **zero Bohr lifting**, while every exploding Zone-2 Bohr spike ($M \ge K_{\mathrm{crit}}$) is automatically capped by PR #83's Corrádi–Johnson design bound for all $H < \frac{1}{2}(n+2)^2$ (and choosing $d_{\mathrm{bal}} = \lceil \frac{2\sqrt{n}}{3} \rceil$ caps exploding spikes at $\le \lfloor \sqrt{n} \rfloor$).
3. **Theorems 3A & 3B (12-Barrier Sub-$\sqrt{2n}$ Medium-Bohr Swarm & Continuous Proof):**
   - On an $n = 200$ 4-prime sub-$\sqrt{2n}$ Medium-Bohr Swarm (`11/211`, `11/223`, `12/227`, `12/229`, $M \in \{20, 21\}$, $|R_q| = 0$), base `W_12^top` + `P_7` crashes to `-76..-120`, while base `W_12^top` + `P_15^{skip}` flips all 4 grids positive with **zero Bohr lifting**.
   - On an $n = 100$ Hybrid 12-Barrier Boss (3 unlifted sub-$\sqrt{2n}$ medium Bohr spikes + 1 giant Bohr spike at `37/103`), `P_11^{skip}` + **only 1 Bohr lift** `Z_{+-37/103}` proves a true continuous Lebesgue integral $\int_0^1 W P_{11}^{\mathrm{skip}}(M_V)\,dt > 0 \implies g(V; \frac{1}{101}) > 0$ in pure `int`/`Fraction` arithmetic.

## Files

- `SKIP3_TUNED_BONFERRONI_HIERARCHY_AND_SUB_SQRT_BRIDGE_LRC.md` — full statements, analytic proofs (`HYPOTHESIS`), literature context (`LITERATURE`), and exterior-growth trade-off (`OPEN QUESTION`).
- `check_skip3_tuned_bonferroni_hierarchy_and_sub_sqrt_bridge_lrc.py` — 100% pure `int`/`Fraction` verifier (`6/6` checks, zero float trust in math).

## Reproduce

```bash
python3 -W error research/dec18-skip3-tuned-bonferroni-hierarchy-and-sub-sqrt-bridge-lrc/check_skip3_tuned_bonferroni_hierarchy_and_sub_sqrt_bridge_lrc.py
python3 -m unittest discover -s tests
```
