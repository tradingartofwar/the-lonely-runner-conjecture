# Fixed prime grid on lineups with all small denominators blocked

**November 28, 2026 · REPRODUCED within the stated domain.** This is the earlier bounded prime-grid comparison referenced by the [selector protocol](../PROTOCOL.md). Each lineup starts together, with runner zero as the observer. For each total count $n=5,\ldots,11$, enumerate all increasing $(n-1)$-tuples from $1,\ldots,2n$ whose joint gcd is one. Keep the tuple if every $q=2,\ldots,n$ divides at least one speed. Every reduced time with any of those denominators is then a collision.

Take the smallest prime $p>n$. In every row $p<2n$, so an opponent is at least $1/n$ away at time $a/p$ precisely when $av\bmod p$ avoids $0,1,p-1$. A multiple of $p$ therefore spoils every numerator. Otherwise, fold each speed residue and its negative into a single class. If the least absent positive class is $b$, choose the least positive inverse of $b$ modulo $p$ as the numerator. The two classes that would land one tick away are both absent. If all folded classes occur, every numerator has a one-tick blocker. This class test exhausts the primitive numerators of this one prime grid. The reciprocal baseline uses only $a=1$.

| Total runners | Prime | Eligible | Decoded witness | Reciprocal witness | Multiple of prime | All folded classes present, no multiple |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 7 | 57 | 20 | 8 | 12 | 25 |
| 6 | 7 | 284 | 52 | 30 | 88 | 144 |
| 7 | 11 | 682 | 358 | 41 | 197 | 127 |
| 8 | 11 | 2,561 | 1,078 | 231 | 782 | 701 |
| 9 | 11 | 8,887 | 2,972 | 1,064 | 2,832 | 3,083 |
| 10 | 11 | 29,023 | 6,567 | 2,500 | 9,728 | 12,728 |
| 11 | 13 | 90,598 | 31,200 | 10,602 | 29,922 | 29,476 |

The reciprocal witnesses are a subset of the decoded witnesses. The two rightmost categories contain all misses and are disjoint. For 10 and 11 runners pooled, 37,767 of 119,621 lineups have witnesses on the fixed grid, including 13,102 at the reciprocal time. Choosing the numerator recovers 24,665 additional witnesses. An empty grid leaves times at other denominators open.

Run from this directory with Python 3.10 or later.

```sh
python replay.py | diff - results.csv
```

The AI-assisted replay constructs the set of passing numerators by direct integer distance tests for each speed, then intersects those sets for each lineup. Separately it applies the absent-class decoder. It verifies each proposed numerator, confirms that each miss has no passing numerator, and checks that a successful grid has exactly two passing numerators per missing folded class. The modular-unit formulation is standard. [Perarnau and Serra, §3.1, version 3, 2025](https://arxiv.org/html/2409.20160v3#S3.SS1)
