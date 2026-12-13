# The Farey-Bridge Representation & Full LRC for Smooth and Divisor Families

- **Proof document:** [FAREY_BRIDGE_AND_SMOOTH_LRC.md](FAREY_BRIDGE_AND_SMOOTH_LRC.md)
- **Exact rational / pure-integer verifier:** [check_farey_bridge_and_smooth_lrc.py](check_farey_bridge_and_smooth_lrc.py)

## Quick verification

Run from repository root:

```bash
python3 -W error research/dec13-farey-bridge-and-smooth-lrc/check_farey_bridge_and_smooth_lrc.py
```

## Summary of claim statuses

- **Theorems 1–4:** `HYPOTHESIS` (self-contained proof candidates awaiting independent human mathematical review).
- **Finite exact certifications (100% `Fraction` / integer arithmetic, zero uncertified floats):** `REPRODUCED` / `OBSERVED` across Farey-Bridge equivalence checks on canonical/sporadic tight and patched clocks, exact rational witnesses closing $V_3(X)$ ($1 \le X \le 11$) and $V_5(X)$ ($1 \le X \le 35$), exact 2-adic fiber inequalities up to $X = 500$, simplex-volume sandwiches for $B \in \{3, 5, 7, 11\}$, and exact Euler-product checks on $\operatorname{Div}(M)$ ($1 \le M \le 200$) plus generators $\{72, 120, 180, 2310\}$.
