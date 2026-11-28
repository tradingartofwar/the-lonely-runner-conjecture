# Four arbitrary doubling chains leave time clear

**November 28, 2026 · Proof candidate (HYPOTHESIS), pending independent review.** Fix a reference runner and normalize 17 distinct positive integer relative speed magnitudes on a unit circle. If they partition into at most four chains of the form $a,2a,\ldots,2^{m-1}a$, that runner has strict clearance above $1/18$ for at least **$19/1248$ of a unit period** (about 1.52%). Each of the four starting speeds is unrestricted subject to distinctness. The same time fraction holds after a common change of speed unit.

The [initial proof](README.md) counted time blocked by multiple chains and treated each overlap as though both chains had the length of the shorter one. For lengths $(3,3,3,8)$ it gave a negative lower bound. Keeping the longer chain's extra terms gives the positive bound $3/112$ for that entire length pattern.

## Why retaining the longer chain works

Use $B_m$ for the fraction blocked by one chain of length $m$. For $1\le r\le s\le6$ let $I_{r,s}$ be the minimum overlap between an $r$-chain and an $s$-chain over all integer scales. The table is obtained by the finite certificate below.

| Shorter length | 1 | 2 | 3 | 4 | 5 | 6 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1/153 | 1/135 | 1/117 | 1/88 | 1/63 | 1/48 |
| 2 | | 1/78 | 5/312 | 1/44 | 29/1008 | 37/1008 |
| 3 | | | 1/36 | 47/1296 | 5/112 | 109/2016 |
| 4 | | | | 23/468 | 227/3744 | 275/3744 |
| 5 | | | | | 97/1248 | 691/7488 |
| 6 | | | | | | 277/2496 |

The [shifted-grid identity](README.md#a-scale-independent-lower-bound-for-pair-overlap) applies to different blocked sets $E_r$ and $E_s$. After removing a common scale factor, at coprime scales $a,b$ the desired measure is $\int H_{E_r,b}(u)H_{E_s,a}(u)\,du/(ab)$. To certify a proposed minimum $I$, first evaluate the overlap at one explicit pair of scales by merging its physical bad-time intervals. If $E_r$ has $P_r$ circular components, every
$b\ge \lceil P_r B_s/(B_r B_s-I)\rceil$ gives an overlap of at least $I$ by the grid discrepancy bound. The denominator is positive in all 21 cases. Exchange the two chains for the cutoff on $a$. The remaining scales have finite exact count vectors. When multiplying vectors, use the finer cells of $E_s$ and repeat each entry for $E_r$ over its constituent finer cells. The verifier checks the remaining coprime pairs, confirms the displayed minimum is attained, and compares both integrations at two extra ratios for every row.

For any sorted partition $m_1\le\cdots\le m_h$ of 17, set $s=\min(6,m_h)$. Count the last chain first and subtract its guaranteed overlap with each other chain. This yields strict good duration at least

$$1-\sum_i B_{m_i}+\sum_{i<h} I_{\min(6,m_i),s}.$$

| Chains | Length partitions with a positive bound | Smallest bound | Minimizing lengths |
| ---: | ---: | ---: | --- |
| 1 | 1 of 1 | 19751/73728 | 17 |
| 2 | 8 of 8 | 671/4992 | 8, 9 |
| 3 | 24 of 24 | 8699/104832 | 3, 5, 9 |
| 4 | 39 of 39 | 19/1248 | 4, 4, 4, 5 |
| 5 | 1 of 47 | −12035/185328 | 2, 3, 4, 4, 4 |

The four-chain minimum can be checked directly from the table. The three length-four chains each block $5/18$ of the cycle and the length-five chain blocks $1/3$. Each of the three overlaps with the length-five chain accounts for at least $227/3744$, leaving $1-3(5/18)-1/3+3(227/3744)=19/1248$. At the specific scales $(2,3,7,13)$ a physical endpoint sweep gives $307/1512$ good time. The uniform bound need not be sharp.

## Replay and open question

```sh
python3 experiments/2026-11-28/doubling-chains/four_chains.py
```

For five chains the bound can be negative even when a concrete lineup has generous clearance. For lengths $(2,3,4,4,4)$ and scales $(2,3,5,7,13)$ a direct sweep gives $641/3276$ good time. The [five-chain follow-up](FIVE_CHAINS.md) measures overlap with the combined blocked times of two chains and gives a positive bound for all 47 patterns. The result concerns a selected reference, and arbitrary eighteen-runner lineups remain open. See the [source comparison and earlier proof](README.md#replay-and-limits). Codex supplied the derivation and verifier.
