# Farey-Moat Isolation and Bridge-Capacity Theory

**Date:** December 13, 2026  
**Status:** Proof candidates (`HYPOTHESIS`) awaiting independent review, paired with 100% exact integer / `Fraction` finite verifications (`REPRODUCED` / `OBSERVED`).

## Contents

- [`FAREY_MOAT_AND_BRIDGE_CAPACITY.md`](FAREY_MOAT_AND_BRIDGE_CAPACITY.md) — Proofs of Theorems 1–4:
  - **Theorem 1:** Universal $\mathcal{F}_N$-Moat Isolation, Exact Entry-Threshold Law ($w > N \gcd(w, q_*) \frac{N - q'}{N - q_*}$), and Universal Moat-Capacity Inequalities (strict & sharpened).
  - **Theorem 2:** Linear-Budget Strict LRC ($\mathrm{ML}(V) > \frac{1}{N}$ for arbitrary unbounded speed sets missing any $q_* < N/2$ with $k = |V_{>N}| \le \frac{\varphi(q_*)}{q_*} \frac{N - 2 q_*}{4}$), Multi-Entry Goddyn–Wong Acceleration Ceiling above $N/2$, and Distinct-Multiple Forcing.
  - **Theorem 3:** Exact Boundary-Endpoint Bridge Capacity through $q_* = \lfloor N/2 \rfloor$ inclusive.
  - **Theorem 4:** Coprime Tail-Packing Law and Complete Half-Interval Rigidity ($\{1, \dots, \lfloor N/2 \rfloor\} \subseteq V$) for $\max V \le 3 N - 1$ and $k \le \frac{N}{6} \min_{1 \le q \le \lfloor N/2 \rfloor} \frac{\varphi(q)}{q}$.
- [`check_farey_moat_and_bridge_capacity.py`](check_farey_moat_and_bridge_capacity.py) — Reproducible standard-library exact verifier (`Fraction` / integer arithmetic, cross-checked against `lonely_runner.checker.feasible_intervals`).

## Reproduce

```bash
python3 -W error research/dec13-farey-moat-bridge-capacity/check_farey_moat_and_bridge_capacity.py
```
