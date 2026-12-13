# December 13, 2026 — Leave-one-out wave engine and empty-space cumulants

**Base revision:** `research/nov28-missing-representation` (`cfed201b`, December 8, 2026)  
**Provenance:** Prepared with AI assistance under Vance's direction following his "mapping the empty spaces with waves" intuition and continuing `GENERAL_PROOF_ATTEMPT.md`.  
**Claim discipline:** Unbounded theorems are **HYPOTHESIS / proof candidates** awaiting independent mathematical review; finite calculations, rational/integer enclosures, and counterchecks are **REPRODUCED** / **OBSERVED**. Literature comparison dated December 13, 2026; no novelty claim or general LRC proof is implied.

## Contents

| File | Question addressed | Key outcome |
| --- | --- | --- |
| [LEAVE_ONE_OUT_RELATIONS.md](LEAVE_ONE_OUT_RELATIONS.md) | Can we eliminate the $(2L+1)^k$ dimensional loss in `GENERAL_PROOF_ATTEMPT.md` using a leave-one-out wave inequality? | **Theorem 1 (5-line Leave-One-Out Kernel Engine):** For any nonnegative positive-definite kernel $J$ normalized to $\widehat{J}(0) = 1$, $\mathbb{E}_t[W_{\setminus j}(td)] \le \mathbb{E}_t[W(td)]$ eliminates the $(2L+1)^k$ factor completely. **Theorem 2:** For every $N \ge 19$, any real clock with no strict opening must have an odd-sum relation with coefficients strictly in **$\{-1, 0, +1\}$** (and in $\{-2,\dots,2\}$ for $N \ge 6$); absent such a relation, $H > \frac{1}{\pi}\arcsin(1/\sqrt{2(N-1)})$. **Theorem 3:** Using the $r$-fold Fejér kernel $K_m^r / \widehat{K_m^r}(0)$ establishes a rank-by-rank relation hierarchy and slashes `GENERAL_PROOF_ATTEMPT.md`'s $L = N^6$ full-rank bound down to **$M = O(N^2 \log N)$** ($14{,}418\times$ smaller at $N=15$: `790` vs. `11,390,625`; $15{,}802{,}781\times$ smaller at $N=100$: `63,280` vs. `10^12`). |
| [EMPTY_SPACE_CUMULANTS.md](EMPTY_SPACE_CUMULANTS.md) | Which wave-interference orders actually erase the $\approx 13.5\%$ baseline empty space on tight clocks? | Exact rational decomposition $U = U_0 + U_2 + U_3 + \dots + U_k$ across 10 clocks (cross-checked against `lonely_runner.checker.feasible_intervals`), showing $U_2 > 0$ on `{1..7}` and `Z20` while **$U_3$** (triple odd-order interference from additive triples) delivers the dominant negative blow ($-15.9\%$ to $-25.0\%$). |
| [check_leave_one_out_relations.py](check_leave_one_out_relations.py) | Exact pure-integer / rational verifier | Verifies the Leave-One-Out identity in exact `Fraction` arithmetic, certifies Theorems 2 and 3 with outward-rounded integer Machin/Taylor bounds and rigorous lower Riemann bounds on $I_r$, checks sharpness at $N = 18$ vs. $N = 19$, and cross-checks all 10 empty-space cumulant decompositions. |

## Reproduction

From the repository root (Python 3.10+, standard library only):

```bash
python3 research/dec13-empty-space-relations/check_leave_one_out_relations.py
python3 -m unittest discover -s tests -v
```
