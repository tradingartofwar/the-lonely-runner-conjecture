# The 4-Line GCD-Farey Stripped-Multiplicity Theorem & Higher-Order Stripped Dilation ($\mathcal{D}_{2d+2}'^{\,\mathrm{strip}}$)

This directory contains the proof candidate note and 6-check pure-`Fraction` verifier establishing the 4-line GCD-Farey interior-denominator ceiling for the stripped multiplicity $M_\delta(t)$, proving all-$n$ exactness of $\mathcal{D}_2'^{\,\mathrm{strip}}$ on `Wills` / disjoint-layer boxes and $\mathcal{D}_4'^{\,\mathrm{strip}}$ on all Almost-Wills sets at full LRC $\delta_0 = \frac{1}{n+1}$, and conquering PR #41's divisor-set and slow–fast walls at full LRC.

## Contents

- `FAREY_STRIPPED_MULTIPLICITY_AND_HIGHER_ORDER_DILATION_LRC.md`: Full mathematical statements, elementary proofs (`HYPOTHESIS`, awaiting independent review), literature snapshot (`2026-12-15`), and honest scope boundary.
- `check_farey_stripped_multiplicity_and_higher_order_dilation_lrc.py`: Self-contained pure-`Fraction` verifier (6 checks, zero floating-point trust, provably collision-free exact rational right-derivatives).

## Reproducible Verification

```bash
python3 -W error research/dec15-farey-stripped-multiplicity-and-higher-order-dilation-lrc/check_farey_stripped_multiplicity_and_higher_order_dilation_lrc.py
```

## Key Results (Claim Status: `HYPOTHESIS` analytic theorems, `REPRODUCED` exact checks)

1. **4-Line GCD-Farey Stripped-Multiplicity Theorem (Theorem 1):** Any $k+1$ surviving stripped intervals covering $t \in \mathbb{T}$ force every interior center's denominator $q_j$ to satisfy $\frac{q_j}{\min(\gcd(q_1, q_j), \gcd(q_j, q_{k+1}))} \ge \frac{1}{\delta}$, yielding $M_\delta(t) \le 2 + \#\{c = a/q \ni t : q \ge \frac{1}{\delta}\}$.
2. **All-$n$ Bounded-Max-Speed & Disjoint-Layer Exactness (Theorem 2):** Proves in 5 lines that $\mathcal{D}_2'^{\,\mathrm{strip}}$ is 100% exact on `Wills {1..n}` and disjoint-layer boxes $A \cup p A$, and $\mathcal{D}_4'^{\,\mathrm{strip}}$ is 100% exact on ALL $n$-subsets of $\{1, \dots, n+1\}$ (all Almost-Wills sets) at full LRC $\delta_0 = \frac{1}{n+1}$ (`204/204` exact on $\binom{9}{6}\cup\binom{10}{7}$).
3. **Divisor-Set Collapse & Slow–Fast Wall Conquests at Full LRC (Theorem 3):** Collapses `Div(60..1260)` (`n = 12..36`) from `max N = 36` down to `max M <= 3` (`7/7` exact at $\mathcal{D}_4'^{\,\mathrm{strip}}$); conquers `{1..6}U{101..106}`, `{1..7}U{101..107}`, `{1..8}U{101..108}`, primes, shifted sets, and `60/60` exact random+slow-fast trials at full LRC.
4. **Honest Scope Boundary (Theorem 4):** Imbalanced fast cluster `{1..5}U{101..115}` (`n = 20`, `max M = 12`) breaks $\mathcal{D}_4'^{\,\mathrm{strip}}, \mathcal{D}_6'^{\,\mathrm{strip}}, \mathcal{D}_8'^{\,\mathrm{strip}}$ at full LRC $\delta_0 = \frac{1}{21}$, recovering cleanly at $\alpha = 1.50$ and $\alpha = 1.20$.
