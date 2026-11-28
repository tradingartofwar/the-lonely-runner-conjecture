# Lonely Runner research packet
**November 28, 2026 · Common-start integer speeds, unit track.** Times may differ by runner and exact equality counts. The proof candidates received independent implementations and checks within the AI team. Mathematical peer review and novelty assessment are open.

## What was carried out

- **18 runners, moved corner.** All references in the 6-by-3 two-clock shape after replacing (5,2) by (6,2), for all positive p,q producing distinct speeds. Four phase targets cover p+q≥45 after common-divisor normalization. Every one of 10,710 roles in the 595 smaller allowed pairs also has an exact witness. Read research/corner/PROOF.md. An interval verifier searched independently and physical modular checks replay the main certificate.
- **19 runners, two arbitrary lifts.** Start with 0,1,…,17,19. Keep zero fixed, and change any two other entries by any integer multiples of 37, including negative multiples. All 19 runners obtain clearance 1/19. A common grid settles 18 roles; a closed-interval reduction settles the last. The C++ and Python proofs independently exhaust the same 14,331 bounded nodes, using 1,357 and 321 explicit leaves respectively because the Python audit uses the widest available interval. Read research/prime/README.md. Fifteen newly sealed challenge cases checked 285 constructed witnesses and all 5,130 opponent distances.
- **Fresh trial.** The draw protocol, seed commitment, sealed inputs, original timing data and full witness ledger are in research/prospective/. The menu certified 50,014 of 50,080 roles in the two retained bands. Independent rechecks used a different algorithm for feasible numerators and the pinned project's own alternative implementation for the two baseline policies. Fixed 4 alone covered 3,128 stationary runners; adaptive covered 3,129. Adding the five primes yielded 3,129 for either baseline; adding 961 after them yielded 3,130 for both. The all-reference grid scores apply to the menu alone. The positive-weight baseline implementations operate on the stationary reference.
- **Failures and fresh controls.** All 66 residual roles had a distinct opponent congruent to the reference modulo 961. This rules out all 480 tested numerators at once. Such a precheck on this panel could avoid 31,680 of the 78,282 candidate trials the frozen lift actually attempted; this is an operation count, not a measured runtime improvement. All 66 residual roles subsequently had a verified witness of denominator at most 24 in an exploratory scan through 128. Read research/checks/opened_residuals.json. These rescues were outside the prospective score. The separately constructed controls in research/challenge/ include 128 deliberately blocked roles (eight lineups) where the whole menu must fail and all 128 work at 1/16. These controls measure a mechanism rather than its frequency.
- **Two fast newcomers.** For any 16 fixed integer speeds with minimum 0 and maximum M, add x<y with x≥4M. The proof candidate covers the two newcomers' roles for every M≤5,016. It also covers unbounded M if every old speed lies within 210 of one end of [0,M]. The first gap in the stated uniform tests occurs at M=5017, R=22261, d=y−x=420. That is a failure of the method. The old runners' own roles require separate arguments. See research/diameter/PROOF.md.

## Offline reproduction

Use standard Python 3.10+ with assertions enabled, from the packet root. C++17 is optional for the additional C++ verifier. Replaying the fresh panel recreates the same inputs and witnesses. Timings vary by machine. To preserve the original timing output, replay in a copy.

```sh
python3 research/corner/check_corner.py
python3 research/corner_audit/verify.py
python3 research/prime/controls.py
python3 research/checks/prime_audit.py
python3 research/prime_challenge/check.py
python3 research/diameter/check.py
python3 research/challenge/check.py
python3 research/prospective/build_panel.py pinned-source
python3 research/prospective/score.py pinned-source
python3 research/checks/trial_audit.py pinned-source
c++ -O2 -std=c++17 research/prime/lifts.cpp -o /tmp/lr-lifts
/tmp/lr-lifts
```

The challenger froze the constructor and interval-helper hashes before choosing its inputs. The large-speed constructor uses the proof's interval shortened, when needed, to length 1/x for the smaller of the two absolute speeds. In that case subtracting the two periodic blocking bounds leaves positive duration at least 11/(19x), and the constructor handles at most a few periods of x. Each returned rational time is physically rechecked.

## Literature and attribution

The two-clock family is an explicit application of a known approach to one-dimensional orbits inside a two-dimensional torus. Jain and Kravitz give a general finite procedure for relative spectra. Pandey proves results for progressions and small sumsets; for p=1,q=101 at the stationary corner, the ordinary and displaced 17-speed sets have sumset sizes 52 and 55, above the strict 48 cutoff of Theorem 3.2. A bibliographic search did not establish priority for either specific shape. In a separate direction, Yuhan Zhang studies one-entry modifications of the consecutive stationary-speed problem and Fan–Sun study adding very fast speeds to an existing reference. The result for two newcomers in this packet concerns the newcomers as references.

- [Jain and Kravitz, Relative Lonely Runner spectra](https://arxiv.org/abs/2411.12684)
- [Pandey, On the lonely runner conjecture](https://dml.cz/handle/10338.dmlcz/140683)
- [Zhang, Tight instances of the Lonely Runner Conjecture](https://arxiv.org/abs/2608.13599v3)
- [Fan and Sun, Lemma 15](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i1p38/pdf)
- [Earlier diameter-420 research note](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/741b709186300823e1e8d657b321218d5ede0b1f/experiments/forced-overlap/NEWCOMER_DIAMETER_420.md)

The read-only dependencies in pinned-source are the files needed for this trial, copied from [the project at revision 043bdb0](https://github.com/tradingartofwar/the-lonely-runner-conjecture/tree/043bdb0ad78d143deb96da83e395148edbcf0194). The original licenses are included. This research was conducted separately from the closed hosted pilot. No historical observation was entered as a new hosted finding.
