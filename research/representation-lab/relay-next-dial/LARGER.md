# Larger dials on clocks that passed all three filters

Representation Lab · December 7, 2026 · [Frozen handoff](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7499627992) · [Panel](larger-panel.tsv) · [Exact rows](larger-results.tsv) · [Replay](larger_replay.py)

**The larger dials opened all 16 clocks. Every first witness was strictly inside an opening.** There were no equality hits, isolated hits or cap misses. The largest denominator needed was 17 for nine runners and 21 for twelve.

| N | Hits | First denominators in slot order | Cap | Candidates | Runner checks |
|---|---:|---|---:|---:|---:|
| 9 | 8/8 | 14, 17, 12, 10, 17, 17, 11, 16 | 39 | 136 | 561 |
| 12 | 8/8 | 13, 21, 15, 14, 13, 20, 13, 19 | 51 | 147 | 645 |
| Total | 16/16 | | | 283 | 1,206 |

**Every first hit came before 2N.** In the range N < d < 2N, a runner blocks exactly when its residue is 0, 1 or −1 modulo d. Avoiding those three ticks leaves at least 2/d, strictly more than 1/N. A separate check using just those forbidden ticks reproduced all 16 first witnesses. Whether that cutoff holds beyond this panel remains open here.

**Filter audit.** The panel hash and all first eligible draws matched. Of 967 draws, 816 had a clearing small dial, 124 more admitted an opposite-edge pair, and 11 more passed the diagonal energy test. The remaining 16 covered every dial from 2 through N and blocked every nonzero q-tick. None had an eligible opposite-edge pair. The diagonal, best disjoint-pair lower bound and fixed matrix scores all matched exactly and gave no certificate.

**Exact replay.** Gap is the nearest runner’s distance from red in turns. Each interval includes both endpoints. Residues follow the frozen speed order, modulo the witness denominator. Checks count candidate times / individual runners tested through the first hit.

| Clock | First time | Gap | Whole opening | Checks | Residues |
|---|---:|---:|---|---:|---|
| 13-D1 | 1/14 | 1/7 | [41/576, 71/963] | 16 / 61 | 5,7,2,9,8,2,5,8 |
| 13-D2 | 3/17 | 2/17 | [73/414, 224/1269] | 29 / 108 | 15,2,5,15,13,3,15,10 |
| 13-D3 | 1/12 | 1/6 | [8/99, 53/630] | 8 / 28 | 7,9,9,10,4,4,6,7 |
| 13-D4 | 1/10 | 1/5 | [73/738, 13/126] | 1 / 8 | 5,4,4,2,2,2,3,4 |
| 13-D5 | 2/17 | 2/17 | [127/1080, 49/414] | 28 / 125 | 8,12,3,5,7,14,3,2 |
| 13-D6 | 1/17 | 2/17 | [64/1089, 53/882] | 27 / 121 | 6,7,14,2,5,13,2,8 |
| 13-D7 | 2/11 | 2/11 | [181/999, 38/207] | 4 / 12 | 2,5,8,4,8,5,2,7 |
| 13-D8 | 1/16 | 1/8 | [14/225, 40/639] | 23 / 98 | 6,9,3,2,12,8,14,14 |
| 17-D1 | 1/13 | 2/13 | [11/144, 47/600] | 1 / 11 | 8,3,6,11,2,6,8,2,5,3,3 |
| 17-D2 | 10/21 | 2/21 | [457/960, 863/1812] | 47 / 196 | 14,16,4,3,2,13,3,10,19,15,10 |
| 17-D3 | 2/15 | 2/15 | [121/912, 167/1248] | 11 / 51 | 8,2,6,5,3,2,13,8,3,4,6 |
| 17-D4 | 5/14 | 1/7 | [757/2124, 755/2112] | 9 / 42 | 10,7,12,3,3,10,9,12,3,7,9 |
| 17-D5 | 6/13 | 2/13 | [221/480, 887/1920] | 6 / 32 | 6,3,7,7,4,5,11,7,10,9,4 |
| 17-D6 | 3/20 | 1/10 | [277/1848, 29/192] | 39 / 143 | 17,8,5,5,16,10,2,5,6,5,8 |
| 17-D7 | 4/13 | 2/13 | [493/1608, 455/1476] | 4 / 24 | 5,4,8,9,11,3,7,6,5,8,4 |
| 17-D8 | 2/19 | 2/19 | [121/1152, 191/1800] | 30 / 146 | 14,13,6,8,15,2,8,12,14,14,15 |

The independent full-period checker confirmed every interval and ruled out every earlier candidate in the frozen order. Its work and panel selection are excluded from the scan counts.

## Verification and reproduction

Run with Python 3.10+ and assertions enabled from the repository root.

```sh
cd research/representation-lab/relay-next-dial
python larger_replay.py > /tmp/larger-results.tsv
diff -u larger-results.tsv /tmp/larger-results.tsv
```

The replay verifies the SHA-256 of the frozen TSV and the [Science Team checker](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/e01334b6896705c643c23aadd81d91b02fb28243/research/scientific-dream-team/sessions/check_frequency_interference.py). The [historical inputs](https://github.com/tradingartofwar/the-lonely-runner-conjecture/tree/280887fa9e374610a404ab31140fe334e4432fec/research/representation-lab/relay-next-dial) supply nine earlier panels and the development controls. The selector also excludes the listed examples, consecutive lineups and the LR7 clock. There were no repeat or gcd rejections.

| N | Draws | Small dial clears | [Opposite-edge pair eligible](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/c1ae9ff23407269bd84c115d36d990baa2fceb5b/experiments/2026-12-01/gap-shapes/red-hand/four-to-many/FREQUENCIES_FORCE_A_HANDOFF.md) | Energy certificate | Accepted |
|---|---:|---:|---:|---:|---:|
| 9 | 290 | 224 | 55 | 3 | 8 |
| 12 | 677 | 592 | 69 | 8 | 8 |

Rejections count only the first failed requirement. The first filter checks the entire ordered list of divisibility witnesses. The second rejects any pair a,b with N·gcd(a,b) dividing a+b. The third uses the pinned Gram, strict threshold and correlated score routines. A second calculation builds all accepted Gram matrices and norms from signed subset sums.

For the disjoint-pair bound, the replay follows the frozen code and rounds the square root of the **product** of the two energies down at scale 10⁹. Subtracting twice this lower approximation from the sum of the energies bounds the saving from above. A bottom-up matching calculation maximizes those savings with singletons allowed. Subtracting that maximum from the diagonal numerator and dividing by the norm gives a lower bound on the best score. Even that lower bound fails the strict test on every accepted row. This checks only the [specified certificates](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/e01334b6896705c643c23aadd81d91b02fb28243/research/scientific-dream-team/sessions/2026-12-07-when-frequencies-force-an-opening.md).

After selection, the scan visits reduced fractions through one half, ordered by denominator then numerator. It rejects at the first strict blocker in ascending speed order. At each winning t, runner v permits the closed interval from (floor(vt)+1/N)/v to (floor(vt)+1−1/N)/v. Intersecting those intervals gives the full opening around t. The [repository checker](../../../lonely_runner/checker.py) independently intersects all allowed intervals over the full period. The results file also records opening, closing and nearest speeds, exact widths and full-period component counts.
