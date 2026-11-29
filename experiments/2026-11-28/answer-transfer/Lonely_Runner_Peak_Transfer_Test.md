# Which lonely moments survive a change of speeds?

**Exact prediction test · November 28, 2026**

The same pattern was the highest local peak at nine runners and the third highest at 1,000 when we doubled the third-fastest runner. The failed prediction about its rank led to a formula for every local peak above the Lonely Runner threshold across an entire class of races. A two-speed change then produced a winning moment missed by the peak lists for either change alone.

## The test

Every race starts with speeds $0,1,\ldots,N-1$ on a circle of circumference one. We watch runner zero. Its clearance at time $t$ is the distance to its nearest opponent. A local peak is a moment when that clearance decreases on either side. An optimal time attains the highest peak over a full period. We identify reflected times $t$ and $1-t$.

Our previous calculation doubled the second-fastest runner. For even $N$, whenever the predicted two-tick peak on a $2N-1$ tick clock existed, it won. This time we doubled the **third-fastest**, changing speed $N-3$ into $2N-6$. On the same clock the new speed equals $-5$ modulo $2N-1$, so we predicted that speed 5 and the doubled runner would bracket the reference.

Before enumerating the new races, we set two predictions. First, if 5 is coprime to $q=2N-1$, solving $5a\equiv2\pmod q$ should give a local peak of height $2/q$ at $a/q$. Second, that peak should still win in every eligible even-sized race. We chose sizes 9–16 for initial comparison and reserved 17–40, 100 and 1,000 for scoring. These are deterministic tests on specified lineups. Each original speed other than $N-3$ stays fixed.

| Scored prediction | Result in the 26 reserved sizes |
|---|---|
| The predicted time and local peak height both occur | 21 of 21 eligible sizes |
| The predicted peak wins when the size is even and eligible | 0 of 11 sizes |
| The clock equation gives no prediction | 5 sizes, namely 18, 23, 28, 33 and 38 |

At nine the predicted peak is optimal. At 1,000 the following list accounts for **every** local peak higher than $1/1000$, up to time reflection. The doubled speed is 1994 throughout the three rows.

| Rank at 1,000 | Time | Peak clearance | Speeds beside runner zero |
|---:|---:|---:|---|
| 1 | $665/1997$ | $2/1997$ | 3 and 1994 |
| 2 | $499/1998$ | $2/1998=1/999$ | 4 and 1994 |
| 3 | $800/1999$ | $2/1999$ | 5 and 1994 |

The fraction for the middle clearance reduces, but the actual time has denominator 1998. Keeping the time, the clearance, and the two speeds as separate data makes the ranking explainable.

## A rule for every upper-half single doubling

Take $N\ge5$ and replace any integer speed $r$ satisfying $N/2<r<N$ by $2r$. Put $s=N-r$. Inspect the integers
$$
b=s,\ s+1,\ldots,2s-1.
$$
Each $b$ coprime to $r$ gives exactly one local peak up to reflection. Its denominator, time and height are
$$
q=2r+b,\qquad t=\frac{a}{q}\text{ with }ra\equiv\pm1\pmod q,\qquad D(t)=\frac{2}{q}.
$$
These are **all** the local peaks strictly above $1/N$. The nearest speeds are exactly $b$ and $2r$. The smallest qualifying $b$ gives the global optimum. If no $b$ qualifies, the optimum equals $1/N$.

For the third-fastest runner, the only possible partners are 3, 4 and 5. At nine the removed speed is 6, and only 5 is coprime to it. At 1,000 the removed speed is 997, and all three qualify. In fact speed 5 can **never** give the highest above-threshold peak for even $N$ in this third-fastest family. The removed speed $N-3$ is odd, so 4 always qualifies and gives a larger peak. This explains all eleven misses at once.

Goddyn and Wong's Theorem 2.3 already characterizes when a single accelerated speed gives optimum $1/N$. Their proof uses the least qualifying coprime integer in the same interval. The calculation here gives the times, heights, and order of all the above-threshold peaks for the single-doubling class stated above. Its proof uses the standard peak-denominator bound from Kravitz. We establish the formula here without asserting priority. [Goddyn and Wong, Theorem 2.3](https://zenodo.org/records/8275490) · [Kravitz, Proposition 2.1](https://escholarship.org/uc/item/3wx931fh)

### Why the list is complete

Write an arbitrary local peak time as a reduced fraction $a/q$. The peak-denominator bound gives $q\le2r+N-1$, since the reduced denominator divides the sum of two distinct speeds. At a time $a/q$ the speed $v$ occupies tick $av\bmod q$. For $q\ge3$ let $h$ be the least positive representative of $\pm a^{-1}\pmod q$, so $1\le h\le q/2$. A speed congruent to $\pm h$ lands at one tick from zero.

1. **Denominators $q\le N$.** For $q<N$, speed $q$ collides with zero unless $q=r$, in which case speed $2r$ collides. For $q=N$, the speed $h\le N/2<r$ is present, so the gap is at most $1/N$. The time $1/N$ attains that bound on this grid, since $N<2r<2N$ and all other moving speeds are below $N$.
2. **Denominators $q\ge2N$.** A gap above $1/N$ would require every runner to avoid the first two ticks on both sides of zero. If $h\le N-1$, then either $h$ is present or $h=r$ and the doubled speed lands at two ticks. If $h\ge N$, then $0<q-2h\le 2r-N-1<r$. The first inequality uses that $h$ is a unit and $q>2$. Speed $q-2h$ is present and lands at two ticks. Either way the gap is at most $2/q\le1/N$.
3. **Denominators $N<q<2N$.** Now $h<N$. Avoiding the first tick requires $h=r$, the only absent speed below $N$. Its reflection $q-r$ must also be absent. Since $r$ is a unit, $q-r\ne r$, so $q-r\ge N$. Thus $N+r\le q\le2N-1$. Writing $q=2r+b$ gives precisely $s\le b\le2s-1$, and $\gcd(r,q)=\gcd(r,b)=1$.
4. **Every listed clock works.** Conversely, for such a coprime $b$ take $ra\equiv1\pmod q$. No speed is zero on this clock, and neither speed class $r$ nor $q-r$ that could land at one tick is occupied. For the doubled speed to occupy one of these classes would require $q$ to divide $r$ or $3r$, impossible for a unit $r$ and $q>3$. Speeds $2r$ and $b=q-2r$ land at $+2$ and $-2$. They are present and distinct, and all moving speeds are less than $q$. This proves both the clearance and its two boundary speeds. Moving time slightly in either direction brings one of the two closer, so the time is a strict local peak. Reflection gives the other time. Smaller $b$ means larger $2/(2r+b)$.

## Two changes can open a peak absent from both individual answers

At 1,000, double both 997 and 998. At $t=2/1995$, those two original speeds occupied ticks $-1$ and $+1$. Doubling either one leaves the other blocking the gap. Doubling both sends them to $-2$ and $+2$. Every other opponent was already at least two ticks away. The optimal gap in the twice-modified race is **$2/1995$**.

This has an all-size verification. For $N\ge6$ put $m=N-3$. After the two changes, the speeds include $1,\ldots,m-1,2m$. Kravitz's Theorem 3.1 gives that subset the upper bound $2/(2m+1)$. At $t=2/(2m+1)$ the unchanged last speed $m+2$ and the other doubled speed $2m+2$ occupy ticks 3 and 2. The prefix occupies the even ticks from 2 to $2m-2$, and speed $2m$ occupies $-2$. The whole race therefore attains the bound. At this same time, the two speeds we removed had occupied $-1$ and $+1$. [Kravitz, Theorem 3.1](https://escholarship.org/uc/item/3wx931fh)

For future comparisons, this example distinguishes two questions. A list of successful peaks tells us which events persist when more speeds are changed. Recording which speeds block a proposed larger gap can identify events that only become successful after two changes.

## Reproduce the test

The program below uses the published denominator bound to search every possible local peak, independently of the coprime-partner formula. It checks full peak times and heights for 378 choices of runner count and removed speed through $N=40$. It also runs the stated 26-size test, including $N=1000$. Integer residues are exact. All times below use the first half of a period.

```python
from fractions import Fraction
from math import gcd

def lineup(n, removed):
    return tuple(v for v in range(1, n) if v != removed) + (2 * removed,)

def fold(x, q):
    x %= q
    return min(x, q - x)

def peaks_above_threshold(n, removed):
    """Independently enumerate both the times and heights above 1/n, up to reflection."""
    speeds = lineup(n, removed)
    max_denominator = speeds[-2] + speeds[-1]
    peaks = {}
    for q in range(3, max_denominator + 1):
        occupied = {fold(v, q) for v in speeds}
        if 0 in occupied:
            continue
        for a in range(1, q // 2 + 1):
            if gcd(a, q) != 1:
                continue
            inverse = pow(a, -1, q)
            # A speed at a tick of absolute value <= q/n rules out a strict excess.
            if any(fold(tick * inverse, q) in occupied for tick in range(1, q // n + 1)):
                continue
            residues = {v * a % q for v in speeds}
            k = min(fold(v, q) for v in residues)
            # Below half a lap, both signs at the nearest distance are necessary
            # and sufficient for a peak. A common half-lap is itself a peak.
            if k in residues and q - k in residues:
                peaks[Fraction(a, q)] = Fraction(k, q)
    return peaks

def predicted_third(n):
    q = 2*n - 1
    if gcd(5, q) != 1:
        return None
    a = 2 * pow(5, -1, q) % q
    return Fraction(fold(a,q), q), Fraction(2,q)

def complete_rule(n, removed):
    s = n - removed
    peaks = {}
    for partner in range(s, 2*s):
        if gcd(partner, removed) == 1:
            q = 2*removed + partner
            a = pow(removed, -1, q)
            peaks[Fraction(fold(a,q), q)] = Fraction(2,q)
    return peaks

def ranked(peaks):
    return sorted(peaks.items(), key=lambda item: item[1], reverse=True)

if __name__ == '__main__':
    testing = list(range(17,41)) + [100,1000]
    local_hits = even_wins = even_cases = eligible = abstentions = 0
    caches = {}
    for n in list(range(9,17)) + testing:
        observed = peaks_above_threshold(n, n-3)
        caches[n, n-3] = observed
        peak = predicted_third(n)
        optimum = max([Fraction(1,n), *observed.values()])
        if peak:
            time, gap = peak
            hit = observed.get(time) == gap
            rank = 1 + sum(value > gap for value in set(observed.values()))
        else:
            hit = None
            rank = None
        print(n, 'highest', optimum, 'predicted rank', rank)
        if n in testing:
            if peak is None:
                abstentions += 1
            else:
                eligible += 1
                local_hits += hit
                if n % 2 == 0:
                    even_cases += 1
                    even_wins += (hit and rank == 1)
    print('Held-out eligible, local hits, abstentions, eligible even, even wins:',
          eligible, local_hits, abstentions, even_cases, even_wins)
    print('At 1000 in rank order:', ranked(caches[1000,997]))
    total = 0
    for n in range(5, 41):
        for removed in range(n//2 + 1, n):
            key = (n, removed)
            observed = caches[key] if key in caches else peaks_above_threshold(n,removed)
            assert complete_rule(n,removed) == observed, key
            total += 1
    print('Full peak lists matching across all top-half choices for 5..40:', total)
    assert (eligible, local_hits, abstentions, even_cases, even_wins) == (21, 21, 5, 11, 0)
    assert caches[1000,997] == complete_rule(1000,997)
    assert total == 378
    original = set(range(1,1000))
    changed = (original - {997,998}) | {1994,1996}
    assert {v for v in original if fold(2*v,1995) < 2} == {997,998}
    assert min(fold(2*v,1995) for v in changed) == 2
```
