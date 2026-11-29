# When two blockers predict the winner

**November 28, 2026 · Stationary reference · Consecutive integer speeds with upper-half doublings**

Take $N$ runners with speeds $0,1,\ldots,N-1$, all starting together on a unit circle. Choose speeds strictly between $N/2$ and $N$ and double each once. The gap is the stationary runner's distance to its closest opponent. Times are measured modulo one. Reflected times $t$ and $1-t$ give the same gap.

## The prediction and the result

For two chosen speeds $r<s$ with no common divisor above one, let $q=r+s$. Pick $a$ with $ar\equiv1\pmod q$. At time $a/q$ the two original speeds land one tick on opposite sides of zero. They are the only blockers, since all original speeds are smaller than $q$. Doubling moves them to $+2$ and $-2$. We recorded the prediction that this would be a local peak, and the stronger prediction that it would win even for nonadjacent speeds, before running the selected cases.

| Total runners | Eligible coprime pairs | Adjacent winners | Separated winners | Pairs sharing a factor |
|---:|---:|---:|---:|---:|
| 17 | 18 | 7 | 11 | 10 |
| 23 | 33 | 10 | 23 | 22 |
| 31 | 67 | 14 | 53 | 38 |
| 1,000 | 11 | 5 | 6 | 4 |
| **Total** | **129** | **36** | **93** | **74** |

The first three sizes use every pair in the strict upper half. The 1,000-runner pool is speeds 994 through 999. All 129 predicted times won and each was unique up to reflection. All 74 shared-factor controls attained exactly the better of the two individual changes.

Consider two races with 1,000 runners each. In the first, doubling 994 alone gives $2/1997$, and doubling 999 alone gives $2/1999$. Together they give $2/1993$ at $399/1993$. In the second, doubling 996 alone gives $2/1997$, and doubling 998 alone gives $2/1999$. Together they give $2/1997$ at $399/1997$. The individual peak heights agree across the two examples. The common divisor of the changed speeds distinguishes their joint behavior.

## Exact rule for any two upper-half changes

Write $D_1(x)$ for the best gap when only speed $x$ is doubled. For $N\ge5$ and $N/2<r<s<N$, the optimum with both doubled is
$$
D_2(r,s)=
\begin{cases}
2/(r+s),&\gcd(r,s)=1,\\
\max(D_1(r),D_1(s)),&\gcd(r,s)>1.
\end{cases}
$$
In the coprime case the two winning times have numerators $\pm r^{-1}$ modulo $r+s$. The joint change strictly improves on either single change.

### How to bound every possible time

Put $M=N-1$. Bracket any $t\in[0,1]$ by neighboring reduced fractions $i/b,j/d$ in the Farey sequence of order $M$. The elementary Farey identities give $bj-di=1$, $\gcd(b,d)=1$, and $b+d\ge N$. For $\alpha=bt-i$ and $\beta=j-dt$ we have $\alpha,\beta\ge0$ and $d\alpha+b\beta=1$. Define $w_x=2$ when speed $x$ was doubled, and $w_x=1$ otherwise. Distances of the actual speeds $w_b b$ and $w_d d$ are bounded by $w_b\alpha$ and $w_d\beta$. The gap throughout the interval is at most
$$
1/(d/w_b+b/w_d).
$$
[Standard Farey identities](https://web.york.cuny.edu/~malk/tidbits/tidbit-fractions.html)

If neither endpoint denominator was changed, this bounds the gap by $1/N$. If just one endpoint denominator $x$ was changed and the other is $u$, the bound is $2/(2x+u)$. Since $x+u\ge N$, its denominator is at least $x+N>r+s$. If both were changed, they must be $r,s$, giving the bound $2/(r+s)$. This last possibility requires $r,s$ to be coprime. In the coprime case the predicted time attains the bound. Equality requires both endpoint constraints to be equalities, giving the mediant $(i+j)/(r+s)$ and the two stated modular inverses up to sign. The same interval bounds with a single change show that neither individual change can reach $2/(r+s)$.

For the shared-factor case, the only possible bounds above $1/N$ arise from a mixed interval, with changed $x$ and unchanged $u$. Its denominator $Q=2x+u$ must be below $2N$. The conditions give $N-x\le u\le2(N-x)-1$ and $\gcd(x,u)=1$. At $a/Q$ with $ax\equiv1\pmod Q$, the single change at $x$ realizes this bound. Indeed $Q\ge N+x$, so both one-tick classes $x,Q-x$ are absent, and $2x$ lands at two ticks. Thus every mixed interval is bounded by $\max(D_1(r),D_1(s))$.

For the reverse inequality, the baseline $1/N$ is always attained or exceeded at $t=1/N$. For a single-change winner above this baseline use the preceding form $a/Q$. It follows either from the same interval argument and attainability of each candidate, or from the previous note's single-change formula. Write $y$ for the second speed, and let $g=\gcd(x,y)>1$. To spoil the gap, $2y$ would have to land at 0 or $\pm1$, which would make one of $2y,2y-x,2y+x$ a multiple of $Q$. Each is positive and strictly less than $2Q$. Each is divisible by $g$, whereas $Q$ is coprime to $g$. Thus no such multiple exists. This proves that the better single-change gap survives.

Goddyn and Wong already proved a sufficient criterion for simultaneous accelerations to preserve the baseline $1/N$. Their 74-runner example doubles 70 and 72, and our calculation reproduces $1/74$. The project result here concerns the optimal gap even when it exceeds the baseline. We have not established publication priority. [Goddyn and Wong, *Tight instances of the lonely runner*, Section 3](https://zenodo.org/records/8275490)

## A second proof uses phases to recognize equality

Let $q=r+s$ and mark the $q$ positions $0,t,2t,\ldots,(q-1)t$, counting multiplicity. Any three indices $i<j<k$ have positive differences $x=j-i$, $y=k-j$, and $x+y<q$. At least one difference is an actual speed in the modified race. Indeed, any missing difference is either $r$ or at least $s$. If both $x,y$ were missing, the constraint $x+y<r+s$ would force $x=y=r$, and then $2r$ is present.

If the gap exceeded $2/q$, take a circular arc of length strictly between $2/q$ and the gap. An arc of this length contains more than two marks on average as it travels around the track. At some position it contains three marks, forcing the distance for one actual speed to be smaller than the gap. This proves the upper bound directly.

At equality, an open arc of length $2/q$ always contains at most two marks, and the mean count is two. The count is constant almost everywhere, so its first Fourier coefficient vanishes. That coefficient is a nonzero factor (from the arc of length $2/q$) times the phase sum $\sum_{j=0}^{q-1}e^{2\pi i jt}$ or its conjugate, depending on convention. The geometric-series identity then forces $qt$ to be integral. This is a concrete use of the wave representation. An extremal counting argument first establishes when phase cancellation must occur, and the cancellation then rules out every off-grid time.

## What three or more changes can do

For 11 runners, double speeds 6, 7 and 10. At $t=5/32$ the actual speeds are $1,2,3,4,5,8,9,12,14,20$. Their signed tick positions are $5,10,15,-12,-7,8,13,-4,6,4$. The best gap is $4/32=1/8$, also attained at the reflected time. The best peak whose nearest runner is **two** ticks away on the reduced time grid is $2/17$, strictly smaller. Keeping the denominator of the time records this distinction even though the clearance fraction reduces.

In fact, for this family of lineups, all local peaks above $1/N$ on a reduced time grid involve either two or four ticks. Here is the exact test and its proof. Let $D$ be any subset of the integer speeds strictly between $N/2$ and $N$, with $N\ge4$. Inverse numerators below are modulo the specified denominator.

- **Two ticks.** Pick $b\in D$ and $2b<q<2N$ coprime to $b$. If $q-b<N$, require $q-b\in D$. Require $q-2b\notin D$, and require that no $d\in D$ has $2d\equiv0,\pm b\pmod q$. Then $t=\pm b^{-1}/q$ (with the inverse taken as an integer modulo $q$) gives a peak of height $2/q$.
- **Four ticks.** Pick an even $c$ and an integer $e$ coprime to $c$ with $c,e,e+c/2$ all in $D$. Set $q=3c+2e$. The two times with numerator $\pm(c+e)^{-1}$ modulo $q$ give a peak of height $4/q$. Any additional upper-half doublings preserve this peak.

Taking the largest value on these lists together with $1/N$ gives the stationary runner's optimum. The baseline is guaranteed at $t=1/N$ because every doubled speed is strictly between $N$ and $2N$.

### Why other tick counts are impossible

At a local peak with height $h/q$ at a reduced time $a/q$, the nearest runners occur on opposite sides. Their positive speeds sum to a multiple of $q$ and the denominator is at most the sum of the two fastest speeds, hence $q<4N$. The untouched prefix $1,\ldots,\lfloor N/2\rfloor$ bounds the gap by $1/(\lfloor N/2\rfloor+1)$, by applying the circle pigeonhole bound to its multiples of $t$ including zero. Thus $h<8$. A denominator below $N$ gives a collision, since either speed $q$ or its double is present, so every above-threshold peak has $h\ge2$. [Kravitz, Proposition 2.1](https://escholarship.org/uc/item/3wx931fh)

Let $b$ be the folded inverse of $a$, the smaller representative of $\pm a^{-1}\pmod q$. For $h\ge3$, necessarily $b\ge N$, since retaining or doubling the original speed $b$ would put a runner at one or two ticks. Hence $q>2N$ and all actual speeds are below $q$. Write $c=q-2b>0$, a speed class at two ticks before doubling.

If $h=3$, then $q<3N$ and $c<N$. Speed $c$ must be doubled, so $c>N/2$. The two required classes for the nearest runners are $b-c$ and $q-(b-c)=b+2c$, because $b-c\equiv3b\pmod q$. The first is positive, and the second exceeds $2N$. The required opposing runner cannot exist.

If $h\ge5$, then $c\ge N$, since its original or doubled speed would reach at most four ticks. Thus $q\ge3N$. The two active speeds must sum to $q$, and both must be doubled because a mixed pair sums to less than $3N$. Their sum $q$ and their nearest tick count $h$ must be even. The only possibility is $h=6$. Here $b<3N/2$ and $c<2N$. The three-tick class $|b-c|$ must exceed $N/2$ since smaller speeds are retained. It is nonzero since $b$ is a unit. As $b-c<N/2$, this gives $N/2<c-b<N$. The opposite six-tick classes would be $2(c-b)$ and $q-2(c-b)=4b-c>2N$. Again the opposing runner cannot exist.

### Why the two lists are exact

For $h=2$, $q<2N$, so $b<N$ and $b$ must be doubled to get past tick one. The reflected original class $q-b$ must also be doubled if it is present. The congruence check removes every doubled speed that would land at zero or one tick. Speed $2b$ reaches one of the two-tick boundaries. Its opposite class is $x=q-2b$, with $0<x<N$. If $x$ had been doubled, it would exceed $N/2$ originally, so $q+x=2(b+x)>2N$ could not replace it. Speed $x$ itself could not arise by doubling any allowed speed because $x<N$. Thus $x$ must remain. Conversely $x$ and $2b$ give the opposite boundaries and all closer positions have been excluded. The strict local peak follows by perturbing time in each direction.

For $h=4$, $b\ge N$ and $2c<q$ because $q<4N\le4b$. The opposite four-tick speeds must be $2c$ and $q-2c$. Hence $c<N$, and $c$ must have been doubled to avoid two ticks, so $c>N/2$. Write $e=b-c>0$, a three-tick class. From $q-2c=2e+c<2N$ we get $e<N$. Hence $e$ too must have been doubled, and $e>N/2$. The required speed $2e+c>N$ can only come from doubling $e+c/2$. Thus $c$ is even, and $\gcd(c,e)=\gcd(b,q)=1$. Conversely, given this triple, $b=e+c$ and $q=3c+2e$. The inverse classes for tick one are $b,q-b$, both odd and greater than $N$; neither is an actual speed. For tick two, $c$ has been doubled and $q-c=2b>2N$. For tick three, $e$ has been doubled and $q-e=e+3c>2N$. No double can equal either absent original $c$ or $e$, since both are below $N$. The speeds $2c$ and $2e+c$ land on opposite four-tick boundaries. They stay there under any further allowed changes.

## Independent exact checks

The code searches candidate peak times by the denominator bound and checks the actual runner positions at each time. The two- and four-tick formulas are used only afterward for comparison. It reproduces the 203 two-change races, the 74-runner control and the 11-runner example. It also compares the entire list of above-threshold peaks for every allowed doubling subset at each size from 4 through 16. All **506 lineups and 3,511 local peaks** agreed, counting a time and its reflection once. These computations audit the all-size arguments above. The scope is the designated stationary runner in the specified family.

```python
from fractions import Fraction
from itertools import combinations
from math import gcd

def fold(x, q):
    return min(x % q, (-x) % q)

def speeds(n,r,s):
    return sorted((set(range(1,n)) - {r,s}) | {2*r,2*s})

def all_qualifying_peaks(n, changes):
    r = min(changes, default=n)
    v = sorted((set(range(1,n)) - set(changes)) | {2*x for x in changes})
    # Core 1..r-1 gives the upper bound 1/r at every time. A time
    # a/q at a maximum has q <= sum of the fastest two speeds.
    q_max = v[-1]+v[-2]
    # Search all local peaks above 1/n. Also include equality clocks.
    # q must satisfy k*r <= q <= k*n when the gap is k/q >= 1/n.
    possible = set()
    for k in range(1, q_max//r+1):
        possible.update(range(k*r, min(k*n,q_max)+1))
    peaks = {}
    for q in sorted(possible):
        occupied = {fold(x,q) for x in v}
        if 0 in occupied:
            continue
        for a in range(1,q//2+1):
            if gcd(a,q) != 1:
                continue
            b = pow(a,-1,q)
            if any(fold(j*b,q) in occupied for j in range(1, (q-1)//n+1)):
                continue
            residues = {a*x % q for x in v}
            k = min(fold(x,q) for x in residues)
            if k not in residues or q-k not in residues:
                continue
            value = Fraction(k,q)
            peaks[Fraction(a,q)] = value
    assert peaks
    return peaks

def exact_optimum(n, *changes):
    peaks = all_qualifying_peaks(n, changes)
    largest = max(peaks.values())
    return largest, sorted(t for t, gap in peaks.items() if gap == largest)

def forecast(n, r, s):
    q = r+s
    a = pow(r,-1,q)
    v = speeds(n,r,s)
    residues = {x*a%q for x in v}
    assert 0 not in residues and 1 not in residues and (q-1) not in residues
    assert 2 in residues and (q-2) in residues
    return Fraction(2,q), Fraction(fold(a,q), q)

if __name__ == "__main__":
    totals = [0]*6
    noncoprime_matches = 0
    for n in (17,23,31,1000):
        pool = range(994,n) if n == 1000 else range(n//2+1,n)
        # Eligible, ineligible, adjacent wins, separated wins, local hits, unique (up to reflection).
        row = [0]*6
        singles = {r: exact_optimum(n,r)[0] for r in pool}
        for r,s in combinations(pool,2):
            gap, times = exact_optimum(n,r,s)
            if gcd(r,s) != 1:
                row[1] += 1
                assert gap < Fraction(2,r+s)
                assert gap == max(singles[r], singles[s])
                noncoprime_matches += 1
                if n == 1000 and (r,s) == (996,998):
                    print('Shared factor:', n,r,s,gap,times,'single optima',singles[r],singles[s])
                continue
            predicted, time = forecast(n,r,s)
            row[0] += 1
            row[2 if s == r+1 else 3] += (gap == predicted)
            row[4] += 1
            row[5] += (times == [time])
            if n == 1000 and (r,s) == (994,999):
                print('Coprime example:', n,r,s,gap,times,'single optima',singles[r],singles[s])
        print(n, row)
        totals = [a+b for a,b in zip(totals,row)]
    print('Totals:', totals)
    assert totals == [129,74,36,93,129,129]
    assert noncoprime_matches == 74
    print('Published 74-runner control:', exact_optimum(74,70,72)[0])
    peaks3 = all_qualifying_peaks(11,(6,7,10))
    two_tick = {t:g for t,g in peaks3.items() if t.denominator*g == 2}
    print('Three changes at 11:', exact_optimum(11,6,7,10), 'best two-tick peak:', max(two_tick.values()))
    assert exact_optimum(11,6,7,10) == (Fraction(1,8), [Fraction(5,32)])
    assert max(two_tick.values()) == Fraction(2,17)


def predicted_peaks(n, changes):
    chosen = set(changes)
    peaks = {}
    for b in chosen:
        for q in range(2*b+1, 2*n):
            if gcd(b,q) != 1:
                continue
            if q-b < n and q-b not in chosen:
                continue
            if q-2*b in chosen:
                continue
            if any(2*x % q in (0,b,q-b) for x in chosen):
                continue
            a = pow(b,-1,q)
            peaks[Fraction(fold(a,q),q)] = Fraction(2,q)
    for c in chosen:
        if c % 2:
            continue
        for e in chosen:
            if gcd(e,c) != 1 or e+c//2 not in chosen:
                continue
            q = 2*e+3*c
            a = pow(e+c,-1,q)
            peaks[Fraction(fold(a,q),q)] = Fraction(4,q)
    return peaks

if __name__ == '__main__':
    race_count = peak_count = 0
    for n in range(4,17):
        pool = list(range(n//2+1,n))
        for m in range(len(pool)+1):
            for changes in combinations(pool,m):
                observed = {t:g for t,g in all_qualifying_peaks(n,changes).items()
                            if g>Fraction(1,n)}
                assert observed == predicted_peaks(n,changes), (n,changes,observed)
                race_count += 1
                peak_count += len(observed)
    print('All-subset audit:', race_count, peak_count)
    assert (race_count,peak_count) == (506,3511)

```
