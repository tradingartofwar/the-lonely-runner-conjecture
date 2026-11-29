# What the finite Lonely Runner proofs teach us about forced overlap

**Ultra team review · November 28, 2026**

We used **15 total runners** as the working cutoff because the original question ended before specifying a number. The comparison goes in both directions. A modular shift in the 15-runner proof gives a short argument for a restricted part of our six-chain, 18-runner problem. Conversely, that proof identifies an essential step still missing from our Möbius approach — a bound on the quantity that a hypothetical exception is forced to make large.

## What the known proofs use

Here $N$ counts every runner. With a chosen runner made stationary, there are $N-1$ relative speeds. A time $t$ is a witness if $\|vt\|\ge1/N$ for all of those speeds, where the norm means distance to the nearest integer. Equality counts. A positive-duration result with strict clearance is a stronger statement for the family in question.

| Total runners | Proof mechanism relevant here | Comparison with our work |
|---|---|---|
| 4 | A classical proof uses a half-period shift that preserves an even speed. In the remaining case two closed safe sets cover an interval and must meet. | For speeds 0, 1, 2, 3 the meeting can be a single endpoint, so retaining equality changes what the representation detects. |
| Through 7 | The classical results culminate in Barajas and Serra's seven-runner proof, using arithmetic structure and prime filtering. | Congruence information can force simultaneous constraints. Positive duration is not required for a witness. |
| 8–10 | Rosenfeld's finite modular verification, followed by Trakulthongchai's sieving refinements. These have journal publications. | A finite search proves a universal case only after a reduction establishes why the checked cases exhaust the possible failures. |
| 11–13 | Sungkawichai and Trakulthongchai's preprint adds lifting and backward projection, with an additional polynomial argument for the prime total sizes 11 and 13. | A witness that survives projection can eliminate an entire family of lifts. |
| 14–15 | Allikvere's September preprint uses lower-dimensional cases to bound the speed product of a primitive counterexample. Verified modular obstructions force more divisors into the same product than that bound permits. The 15-runner argument also uses shifts by thirds and fifths. | A lower bound forced by failure meets an independent upper bound on exactly the same quantity. This is the proof design to look for on the Mertens side. |

The 11–15 sources reviewed here are preprints. We reviewed their mathematical steps and did not rerun their full computer certificates. Fifteen is a comparison cutoff. Separate October deposits for 16 runners and for 17 assuming 16 have been reported; we did not audit them. [Four-runner proof, §3](https://pagesperso.g-scop.grenoble-inp.fr/~seboa/sebo_files/papers/jctb98runner.pdf) · [Seven runners](https://doi.org/10.37236/772) · [Eight runners](https://doi.org/10.1090/mcom/4243) · [Nine and ten](https://doi.org/10.37236/14972) · [Eleven through thirteen, Theorem 1.3](https://arxiv.org/html/2604.23906v2) · [Fourteen and fifteen, Theorem 1.1 and §4.4](https://arxiv.org/html/2609.02604v2) · [Post-15 research-status correction](https://github.com/munimtechnologies/lonely-runner-16/blob/main/CORRECTION.md)

## The transferable step

In Lemma 4.6 of the 15-runner preprint, a smaller-runner result gives a time $t_0$ safe for the speeds divisible by a prime $d$. Those speeds keep their positions at $t_0+j/d$, $0\le j<d$. If the other speeds collectively forbid fewer than $d$ shifts, at least one works. Our Möbius work suggests asking which of those exclusions are *forced to coincide*. A coincidence can be more useful than a bound on the number of exclusions. [Allikvere, Lemmas 4.5–4.6](https://arxiv.org/html/2609.02604v2) · [Möbius research note](Mobius_Cross_Scale_Cancellation_2026-11-28.md)

**A doubling pair can spend only one shift.** Suppose $d$ is an odd prime, $d\nmid b$, and $3d\le N$. On the grid $t_j=t_0+j/d$, speed $b$ can be strictly below clearance $1/N$ at most once. The same holds for $2b$. If $b$ fails at index $i$ and $2b$ at a different index $j$, then

$$
\frac1d\le\left\|\frac{2b(j-i)}d\right\|
\le 2\|bt_i\|+\|2bt_j\|<\frac3N\le\frac1d.
$$

Thus the two speeds together can spoil at most one shift. If $3d<N$, the same proof works when equality is also treated as bad. This last detail lets us guarantee **strict** clearance in the 18-runner application. This sufficient condition was derived in the review. Its priority in the wider literature remains unassessed.

**Fifteen-runner control.** Use the nine core speeds $5,10,\ldots,45$ and the five shifts $t_j=(1+10j)/50$. With five exceptional speeds $1,2,21,31,41$, exactly $j=4$ works. The two speeds $1,2$ both block $j=0$. Replace 2 by 11: now the five exceptional speeds $1,11,21,31,41$ cover all five shifts. Yet the stationary runner has a witness at $1/12$ because no speed is divisible by 12. The test distinguishes a failed grid from a failed race. For the threshold restriction, at $N=8,d=3,t_0=1/9$ the core $3,6,12,15$ stays safe while $1,2,5$ block all three shifts.

## A uniform $1/30$ duration for an 18-runner subfamily

**Internally checked proof candidate.** Fix one reference runner, with 17 distinct positive integer relative speed magnitudes. Partition them into six doubling chains of lengths $(2,3,3,3,3,3)$. Suppose exactly two of the length-three chains start with a speed not divisible by 5 and that the other four chain bases are divisible by 5. Then the reference runner is strictly more than $1/18$ of a lap from every opponent for **at least $1/30$ of a unit period**, for arbitrarily large starting speeds.

1. Take the four chains divisible by 5 as the core. At threshold $1/18$, a chain $a,2a$ blocks a fraction $1/6$ of a period. A chain $a,2a,4a$ blocks $2/9$. To see this at scale $a=1$, the first speed blocks length $1/9$ about zero. The second adds length $1/18$ about $1/2$. The third adds another $1/18$ about $1/4$ and $3/4$ together. Integer rescaling preserves these fractions. The core has one pair and three triples, so its strict-safe fraction is at least $1-(1/6+3\cdot2/9)=1/6$.
2. At any core-safe time $t$, all five shifts $t+j/5$ keep the core safe. In each of the two exceptional triples, $b,2b$ together spoil at most one shift, by the doubling-pair argument. The remaining speed $4b$ spoils at most one more. Six opponents can therefore block at most four of the five shifts.
3. Write $G$ for the set of times safe for the whole lineup, and $C$ for the core-safe times. Pointwise, $\sum_{j=0}^{4}\mathbf1_G(t+j/5)\ge\mathbf1_C(t)$. Integration over one period gives $5|G|\ge|C|\ge1/6$.

This proves the claimed implication by an elementary argument and does not require the universal 15-runner result as an assumption. The project's five-chain note identified the entire six-chain length pattern as a failure of its single-anchor estimate. The criterion above covers one divisibility subfamily. Other six-chain lineups and other choices of reference in the same race need separate arguments. [Five-chain research record at commit 98eca5a](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/98eca5a50d545bab7ef7fa8337319c08101ab6e5/experiments/2026-11-28/doubling-chains/FIVE_CHAINS.md)

| Chain bases in order, first chain length 2 | Exact fraction strictly safe for the reference |
|---|---:|
| 5, 15, 25, 35, 3, 7 | $1973/9450$ |
| 15, 5, 35, 55, 1, 9 | $5947/31185$ |
| 35, 5, 25, 45, 7, 19 | $52999/269325$ |

An independent rational interval merge produced these values. The uniform $1/30$ guarantee follows from the three steps above, not from fitting the examples.

## What the comparison rules out

Even knowing all fifteen pairwise overlaps can leave the six-chain inference undecided. Here is an exact finite countermodel to an inference based only on those summaries. Take an event $A$ of measure $1/6$ and five events $B_i$ of measure $2/9$. Partition 648 equally weighted points as follows: 105 in each $B_i$ alone, 7 in each $A\cap B_i$ alone, 15 in all five $B_i$ without $A$, 56 in $A$ alone, and 17 in all six events. Their union is everything. Each $A\cap B_i$ has measure $24/648=(1/6)(2/9)$, and each $B_i\cap B_j$ has measure $32/648=(2/9)^2$. These are abstract events: they show why matching every pairwise product cannot guarantee a free time without additional arithmetic or higher-order information. They make no claim that such a cover is realizable by runners.

In the opposite direction, our Möbius rounding bound controls one component of the Mertens sum. The 15-runner proof suggests a precise standard for further progress: identify a common quantity that excessive cross-scale reinforcement would force above a threshold, then obtain an independent arithmetic upper bound below that threshold. The accuracy of the rounding prediction alone supplies neither side of that contradiction.

## Reproduce the controls

The following Python 3 program uses exact rational arithmetic. In addition to the examples above it checks each of 409 primitive four-runner lineups with three distinct moving speeds up to 15. Of 198 missed by the denominator-4 grid, 106 have a denominator-7 witness predicted exactly by counting distinct speed classes up to sign. The enumeration concerns only the selected grids and the stationary reference.

```python
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from functools import reduce

def distance(x):
    r=x%1
    return min(r,1-r)
def safe(t, speeds, n):
    return all(distance(t*v)>=F(1,n) for v in speeds)
def duration(speeds,n):
    # Merge all closed bad arcs after clipping each periodic copy to [0,1].
    arcs=sorted((max(F(0),F(n*k-1,n*v)),min(F(1),F(n*k+1,n*v)))
                for v in speeds for k in range(v+1))
    end=F(0); bad=F(0)
    for lo,hi in arcs:
        if hi>end:
            bad+=hi-max(lo,end)
            end=hi
    return 1-bad
def shifts(t,speeds,n,d):
    return [q for q in range(d) if safe(t+F(q,d),speeds,n)]
def chain(b,k):
    return [b*2**j for j in range(k)]
if __name__=='__main__':
    for b6 in [(5,15,25,35,3,7),(15,5,35,55,1,9),(35,5,25,45,7,19)]:
        core=chain(b6[0],2)+sum([chain(a,3) for a in b6[1:4]],[])
        exc=sum([chain(a,3) for a in b6[4:]],[])
        assert len(set(core+exc))==17
        c=duration(core,18); g=duration(core+exc,18)
        assert c>=F(1,6) and g>=c/5
        print('eighteen',b6,'core',c,'all',g, round(float(100*g),4))
    # Four-runner holdout/control enumeration.
    examined=fail4=rescued=0
    for vs in combinations(range(1,16),3):
        if reduce(gcd,vs)!=1:continue
        examined+=1
        if any(safe(F(a,4),vs,4) for a in range(4)):continue
        fail4+=1
        classes={min(v%7,(-v)%7) for v in vs}
        pred=0 if 0 in classes else 6-2*len(classes)
        observed=sum(safe(F(a,7),vs,4) for a in range(7))
        assert observed==pred
        rescued+=pred>0
    print('four',examined,fail4,rescued)
    core=list(range(5,50,5))
    for vs in [(1,2,21,31,41),(1,11,21,31,41)]:
        print('fifteen',vs,shifts(F(1,50),core+list(vs),15,5))
    assert shifts(F(1,9),[3,6,12,15,1,2,5],8,3)==[]
    print('eight, strict-bad boundary control passed')
    # Probe the no-pair-only inference for the six abstract events.
    masks=[(1<<(i+1),105) for i in range(5)]+[(1|(1<<(i+1)),7) for i in range(5)]
    masks += [(62,15),(1,56),(63,17)]
    count=lambda subset:sum(n for mask,n in masks if mask&subset==subset)
    assert count(0)==648 and all(mask for mask,n in masks)
    assert [count(1<<i) for i in range(6)]==[108]+[144]*5
    for i,j in combinations(range(6),2):
        assert count((1<<i)|(1<<j))*648==count(1<<i)*count(1<<j)
    print('abstract cover and all 15 pairwise products checked')
```
