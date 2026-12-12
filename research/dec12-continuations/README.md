# December 12, 2026 — Continuations on wave certificates and two-hand small dials

**Base revision:** `research/nov28-missing-representation` (`cfed201b`, December 8, 2026)  
**Provenance:** Prepared with AI assistance under Vance's direction as an independent cross-model audit and mathematical continuation of the December 8–9 work (`ARITHMETIC_GAP_FOR_WAVES.md` and Dream Team Sessions 32–33).  
**Claim discipline:** All unbounded statements below are **HYPOTHESIS / proof candidates** awaiting independent mathematical review; all finite calculations, rational enclosures, and counterchecks are **REPRODUCED** / **OBSERVED** using Python standard-library exact arithmetic and `lonely_runner/checker.py`. No novelty claim or general LRC proof is implied.

## Contents

| File | Question addressed | Key outcome |
| --- | --- | --- |
| [WAVE_CUTOFF_DICHOTOMY.md](WAVE_CUTOFF_DICHOTOMY.md) | Session 32's open question: can compulsory multi-hand contributions on each failing interval rescue fixed-power cotangent wave certificates? | **Theorem 1 (Universal Impossibility at Fixed Power):** On $V_N = \{1,\dots,N-2,N(N-1)\}$, for every fixed even $r=2p$ and large $N$ (certified by exact rational arithmetic for all $N \ge 100$ at $r=4$, sharp crossovers certified at $N=11$ for $r=2$ and $N=45$ for $r=4$), $S_r(t_0)$ on the strictly failing collision-free interval $I_{\mathrm{fail}}$ lies strictly below $\inf_{\text{winning}} S_r$, defeating **every** interval-local cutoff. **Theorem 2 (Growing-Power Completeness):** Allowing $p$ to grow makes LR7's existing test $R_p(G) \le T_p(V)$ complete for all passing clocks (including tight clocks), and $r=10$ ($p=5$) already beats $T_5(V_{100})$ on Session 32's $N=100$ clock. |
| [check_wave_dichotomy.py](check_wave_dichotomy.py) | Exact pure-integer / rational verifier for `WAVE_CUTOFF_DICHOTOMY.md` | Certifies Machin $\pi$ bounds, $r=4$ rational separation for all $N \ge 100$, Three-Distance identity at 444 winning points, sharp crossovers ($N=11$ vs $10$, $N=45$ vs $44$), and $r=10$ completeness on $V_{100}$. |
| [TWO_HAND_SMALL_DIALS.md](TWO_HAND_SMALL_DIALS.md) | Session 33's open question + LR7's zero-free dual-dial target | Complete necessary-and-sufficient modular classification of dials $N, 2N-1, 2N,$ and **$3N-2$** (exact 3-candidate theorem) for $V(m; u, w) = (\{1,\dots,N-2\}\setminus\{m\}) \cup \{u, w\}$. Proves zero-free $(2N-1, 2N)$ coverage is impossible when $N$ is even and $\gcd(m, 2N)=1$, always CRT-achievable otherwise; proves quadruple ($N \equiv 2 \pmod 6$) and quintuple ($N \equiv 2 \pmod{30}$) zero-free dial kills jumping to $4N-1$; exhibits a new strictly tight zero-free dual-dial cover at $N=7$ ($V=\{1,3,4,5,7,24\}$, $H=5/31 < 1/6$, first hit $9/20$). |
| [check_two_hand_dials.py](check_two_hand_dials.py) | Exact integer / rational verifier for `TWO_HAND_SMALL_DIALS.md` | Exhaustively verifies 403 $(N,m)$ pairs ($5 \le N \le 30$), 7,936 concrete $(N,m,u,w,d)$ checks, 248 obstruction instances, $N \equiv 2 \pmod 6$ / $2 \pmod{30}$ families, and exact maxima of the tight controls via `lonely_runner.checker`. |

## Reproduction

From the repository root (Python 3.10+, standard library only):

```bash
python3 research/dec12-continuations/check_wave_dichotomy.py
python3 research/dec12-continuations/check_two_hand_dials.py
python3 -m unittest discover -s tests -v
```

The three audited December 8 scripts also run cleanly on this branch:

```bash
python3 experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_wave_gap.py
python3 research/scientific-dream-team/sessions/check_fixed_power_obstruction.py
python3 research/scientific-dream-team/sessions/check_three_dial_family.py
```
