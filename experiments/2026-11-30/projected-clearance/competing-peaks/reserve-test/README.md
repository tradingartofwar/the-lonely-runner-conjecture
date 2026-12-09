# How to recognize an indispensable lower opening

**Ask what the newcomer is doing when the stronger openings could match the lower one.** On the first fresh core, speeds **1, 2, 32, 50, 67, 87**, the seventh lap pattern in the ceiling ranking peaked at $4/17$. Six patterns offered more room before the insertion. Yet we certified in advance that adding speed 3 makes this seventh pattern necessary.

![The closed time windows of the six stronger lap patterns are all inside one forbidden visit by speed 3; an isolated lower opening survives to the left.](reserve.svg)

To maintain $4/17$ clearance, the six higher patterns require times between $310/1139$ and $180/493$ in the first half-period. Every one of their qualifying windows lies strictly inside $(13/51,7/17)$, where speed 3 is too close to zero on its first return. The seventh pattern reaches $4/17$ at the isolated instant $t=4/17$. There, speeds 1, 50 and 67 are $4/17$ away, the other three core opponents are $8/17$ away, and speed 3 is $5/17$ away. All remaining patterns have ceilings below $4/17$. The green point and its reflection are the only maximizing times. The original forecast already separated the seventh pattern from every rival: it demonstrated $4/17$ there and bounded every other edited pattern by $5/22$. No new-race maximum was needed to choose it.

## What we tested

Common start, stationary observer, six fixed positive integer speeds including 1, and a seventh legal opponent of speed $s$. The eight-runner threshold is $1/8$, including isolated equality. A pattern fixes the six core lap counts, with reflection identified; the time and the newcomer's lap can vary inside it. Each core was deliberately selected for two separately preservable highest patterns. A lower pattern is **indispensable** if some legal speed makes it the only winning pattern up to reflection. Equivalently, every fixed collection that contains at least one genuine maximizer for every legal insertion must include this pattern. That definition distinguishes a necessary pattern from one that merely ties.

We locked a height-based baseline and a rival rule using one observed time per pattern. For each addition in the finite danger set, the latter rule takes the better demonstrated height of its chosen patterns and greedily adds the pattern offering the largest total improvement across those additions. It never computes an edited peak. Independently, we attempted necessity proofs by comparing a demonstrated clearance in one pattern with ceilings for its competitors. Predictions were committed before computing the edited-race answers. [Round-one protocol](FREEZE.md) · [Pre-check forecasts](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/c445eec58b836a5951f4ea98e2ea142d345093ac)

The 16 fresh cores came from 842 seeded draws. Maximum speeds exceeded 60, outside the preceding competing-peaks experiment. The two known headline cores served as controls. Only the first control needs a lower pattern; the frozen bound correctly identified it. The second control's two original patterns cover every addition without a reserve.

## The proposed ranking lost

Among the 795 danger-set insertions on the 16 fresh cores, 557 needed a lower pattern to recover the full-race peak. Both methods keep the two original leaders. The table shows how often a menu caught at least one true maximizer in those 557 cases; ties count.

| Additional patterns allowed | By original height | By predicted gain at the old clocks | Entire cores covered for *all* additions, height / gain |
|---|---:|---:|---:|
| 1 | 463/557 | 434/557 | 2 / 2 |
| 2 (primary) | **536/557** | **517/557** | **4 / 3** |
| 3 | 554/557 | 536/557 | 13 / 9 |

At equal budget two, both methods covered 510 cases, height alone covered 26, the gain rule alone covered 7, and both missed 14. In the first distinguishing case, on the displayed core, speed 11 made the pattern at $25/82$ win at $10/41$. The gain rule kept it. The height rule kept the pattern at $50/137$ instead, which won after adding speed 48. The new ranking failed its preregistered target. An oracle selecting its menu *after* the answers needed one reserve on two cores, two reserves on two cores, three on ten, and four on two. [Per-core scores and oracle menus](summary.csv) · [Full-race winning patterns](checked.csv)

## Predicting necessity before solving the race

For pattern $P$ let $t_P$ be the time of its core peak $H_P$. At that time the added speed guarantees a lower bound $d_P=\min(H_P,\|s t_P\|)$. The guarantee uses only the old core and a modular multiplication. The first frozen certificate picked the strongest such witness, then upper-bounded every competitor using eight equally spaced clearance steps above $1/8$. It called a lower pattern necessary only on strict separation. This produced 230 certificates for individual speeds, identifying **40 of 44 indispensable lower patterns** across the 16 fresh cores. Every certificate was correct.

The first missing pattern appeared on $(1,40,42,47,52,80)$ with speed 41 added. The candidate already reached $20/87$ at its old time $43/87$. Rounding a competitor's bound up to $901/3904$ prevented certification. We therefore froze the second rule: test **every competitor at exactly the demonstrated clearance**. If all its competing intervals are blocked there, the candidate is forced. This also works when a surviving point is an isolated equality. We committed the new calls before opening a separate panel with maxima above 90. [Second protocol](HEIGHT-FREEZE.md) · [Independent-panel pre-check ledger](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/c6f484fd8ca2eb1b9bedf0be62387ae33f3d1137)

| Panel | Cores | Danger speeds, summed by core | Indispensable lower patterns | Eight-step certificate | Exact-height certificate |
|---|---:|---:|---:|---:|---:|
| First panel, already diagnosed | 16 | 795 | 44 | 40 | 44 |
| Second panel, untouched at prediction | 16 | 2,730 | 54 | 50 | **53** |

The second panel took 880 seeded draws. The exact-height test certified 1,301 of the 1,689 individual insertions with a unique lower winner, with zero incorrect calls. One certified addition is enough to establish a pattern's necessity over the whole family. The 53/54 figure measures distinct indispensable patterns, not accuracy on arbitrary races or all insertions. [Matched results by core](height-summary.csv) · [Exact checker answers](height-checked.csv)

### The remaining miss: the pattern had to move

For core $(1,58,60,86,91,97)$, the tenth-ranked pattern was uniquely needed only for speed 59. Its old peak was $34/151$ at $66/151$. With speed 59 added its old time offers just $32/151$. An eleventh-ranked competitor demonstrates $13/61$, just better. The frozen exact-height certificate abstained because the tenth pattern could also survive at that height.

| Pattern at clearance $13/61$ | Exact feasible time in the first half-period |
|---|---|
| Eleventh, source of the demonstrated clearance | The single instant $13/61$ |
| Tenth, the remaining rival | $[533/1220,1573/3599]$, width $13/71980$ |

The rival has a genuine interval, so somewhere it exceeds $13/61$. The eleventh pattern cannot go higher, and all other patterns are absent at this height. **The tenth pattern is the unique winner even before we calculate its best time.** Moving back by $2/17969$ of a period from its old time reaches $52/119$. Speeds 59 and 60 are then each $26/119$ away on opposite sides of the observer, giving the exact new peak. The old clock itself could never have established the win against $13/61$. No amount of refining the rival upper bounds could make that particular witness sufficient.

This observation gives a diagnostic at one height. If exactly one core pattern has a positive-width feasible interval, it is the unique winner. Any other pattern can at most touch the level. The reason is continuity and the finite number of times a positive-speed runner attains exactly that clearance. If all surviving intervals are singletons, they instead give valid exact equalities, and a unique surviving pattern is again forced. Applied *after scoring*, that distinction recovered all 44 and all 54 necessary patterns on the two panels. Its recovery of the last case is explanatory, not a third held-out result. The logical implication is exact; the coverage obtained by selecting this trial height remains to be tested elsewhere. [Diagnostic and individual checks](width_check.py) · [Post-check counts](width-summary.csv)

A concrete limit already occurs on $(1,34,57,72,96,100)$ with speed 63. At the chosen height $19/73$, two patterns have positive-width windows. Width alone cannot decide which wins this insertion. The exact winner reaches $4/15$ at $37/135$. A different added speed identified that winning pattern as indispensable, which is why the pattern-level count can be complete even when a particular race is unresolved.

## Why finite checks establish all-speed necessity

Let $R$ be the greater of $1/8$ and the highest ceiling of any lower pattern. The two leaders have closed intervals at $R$. If either interval has a safe time after insertion, the best within the two leaders is at least $R$ and no lower pattern can win *uniquely*. If $w$ is the larger interval width, every $s\ge\lceil2R/w\rceil$ has such a time: an open blocked visit of speed $s$ lasts $2R/s$ and cannot cover the whole closed interval. For smaller legal positive speeds explicitly test which can blanket both leader intervals. These form the finite danger set $E$. For the fresh cores the maximum cutoff was 2,078 in the first round and 9,240 in the second. All counts of indispensable patterns and full menus include the infinite tails by this bound.

For a fixed positive clearance $d$, a core pattern with labels $k_i$ has time interval $[a,b]$ with $a=\max_i(k_i+d)/v_i$ and $b=\min_i(k_i+1-d)/v_i$. The added runner can reach $d$ somewhere in it iff an integer lies in $[sa+d-1,sb-d]$. A strictly positive-length overlap uses the corresponding strict inequalities and $a<b$. These are existing projected-slice and closed-interval relationships applied to necessity in the earlier [competing-peaks study](../README.md). They concern common starts and a specified observer. The [published projection equivalence](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/linearly-exponential-checking-is-enough-for-the-lonely-runner-conjecture-and-some-of-its-variants/A51A991DE89B8C9C2E2FF13FBD4501DA) supplies the geometric background.

## Reproduce and resume

In this directory run **python predict.py**, **python score.py**, **python height.py**, **python score_height.py**, then **python width_check.py**. Both checkers enumerate possible global peak denominators from opposing distance branches and antipodes, then verify the winning patterns at the computed maximum by exact closed interval intersection. An interval at that level would contradict maximality; isolated points give all attaining times. The second checker uses NumPy integer residues within this panel's bounds and independently tests all candidate-level competitors, including abstentions. The first-round answers are cross-checked by both implementations. No computed optimum is an input to a frozen new-race call. **python figure.py** regenerates the figure.

The next transfer test should freeze the single-height interval-width decision on unseen cores and preferentially challenge cases with two *positive-width* rivals. Such a case forces a real choice of a higher test level. The previous [17-runner checkpoint](../../../boundary-clocks/README.md) remains bookmarked. [Code for first forecasts](predict.py) · [Code for revised forecasts](height.py) · [Figure](reserve.svg)
