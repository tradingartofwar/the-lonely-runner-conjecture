# What four through nine runners can tell us about 1,000

**November 28, 2026 · Exact answers for one family of races**

Start every runner at zero on a unit circle. Give them speeds $0,1,\ldots,N-1$, then double the speed of the second-fastest runner. The question is how far the stationary runner can get from its nearest neighbor. We count all $N$ runners, including the stationary one. At four runners the moving speeds are $1,3,4$. At 1,000 they are $1,2,\ldots,997,999,1996$.

## The second-highest peak at nine becomes the highest at 1,000

At nine runners the best time in the first half-period is $7/16$. Speeds 2 and 14 are nearest, and the gap is $1/8$. Earlier, at $5/17$, the gap reaches a slightly smaller local peak of $2/17$. Speeds **3 and 14** bracket the stationary runner, two ticks away on either side. This is the second-highest distinct local peak, verified by enumerating each local maximum in the period.

At 1,000 the same role is played by **3 and 1996**, at $667/1999$. Their two-tick gap is now the highest peak over the entire period. The denominator $q=2N-1$ explains the recurring pair. The replacement speed $2N-4$ equals $q-3$, so it is the mirror of speed 3 on that clock. Which pair wins depends on which clock can open the larger gap while keeping every other runner clear. Recording only the best time at nine would discard the event that solves this 1,000-runner example.

## The actual times

The gap in column two is the largest achievable distance from the stationary runner to its nearest opponent. The small-case table gives **every** time achieving that gap in the first half of one period. Reflection supplies the other half. Parentheses identify the speeds of the nearest runners at the displayed time.

| Total runners | Best gap | Optimal times in the first half-period, with nearest speeds |
|---:|---:|---|
| 4 | 2/7 | 3/7 (3, 4) |
| 5 | 1/4 | 3/8 (2, 6) |
| 6 | 2/11 | 3/11 (3, 8) |
| 7 | 1/6 | 5/12 (2, 10) |
| 8 | 1/8 | 1/8 (1, 7), 3/8 (3, 5) |
| 9 | 1/8 | 7/16 (2, 14) |

At **1,000**, a best time is $667/1999$ and the best gap is $2/1999$. Speed 3 lies two ticks clockwise from the reference, and speed 1996 lies two ticks counterclockwise. The four-runner race already shows this same event on a seven-tick clock. At $3/7$, speed 3 is at tick 2 and speed 4 is at tick $-2$.

## How the missing speed creates the gap

Think of time $a/q$ as a $q$-tick clock. A speed $v$ lands on tick $av$ modulo $q$. At $N=1000$ take $q=1999$ and $a=667$. The only two speed classes that would hit the ticks immediately beside zero are 998 and 1001, since $667\cdot998\equiv-1$ and $667\cdot1001\equiv1$ modulo 1999. Speed 998 is precisely the one we doubled. Speed 1001 is outside the original lineup. No opponent occupies zero, and the empty neighboring ticks leave a gap of two. Speeds 3 and 1996 actually reach the two-tick boundary.

This mechanism applies on the clock $q=2N-1$ whenever $3$ is invertible on that clock and the two missing classes remain absent. Solve $3a\equiv2\pmod q$. The identity $2(N-2)\equiv-3\pmod q$ sends the doubled speed to tick $-2$, and the removed speed to tick $-1$. It also explains the exception at eight runners. On a fifteen-tick clock $3a\equiv2$ has no solution. At $1/8$ the eight-runner race reaches its exact best gap by a different arrangement. The odd sizes permit another clock that yields the larger value in the first row below.

## The formula for every size in this family

Let $W_N=\{1,\ldots,N-1\}\setminus\{N-2\}\cup\{2N-4\}$ and let $D_N=\max_t\min_{v\in W_N}\|vt\|$, where the norm is distance to the nearest integer. For $N\ge4$ we obtain the following.

| Total runners | $D_N$ | One optimal time |
|---|---:|---|
| $N$ odd | $1/(N-1)$ | $(N-2)/(2N-2)$ |
| $N\equiv2\pmod6$ | $1/N$ | $1/N$ |
| $N\equiv0,4\pmod6$ | $2/(2N-1)$ | $a/(2N-1)$, where $3a\equiv2\pmod{2N-1}$ |

Goddyn and Wong's Theorem 2.3 classifies when doubling a single speed keeps the optimum at $1/N$. For the second-fastest speed it requires both 2 and 3 to divide $N-2$. The elementary derivation below gives the peak heights in all three branches. We make no claim of priority. The result concerns this speed family and the displayed reference. [Goddyn and Wong, *Tight instances of the lonely runner*, Theorem 2.3](https://www.sfu.ca/~goddyn/Papers/063tight_lonely_runner.pdf)

### Lower bounds

For odd $N$, put $q=2N-2$ and $a=N-2$. Then $a^2\equiv1\pmod q$. The only classes that could land at $\pm1$ are $\pm(N-2)$. Neither is present, and no speed hits zero. The added speed $2N-4$ lands at tick $2$, giving gap $2/q$. For $N\equiv2\pmod6$, no speed is a multiple of $N$, and speed 1 attains distance $1/N$ at $t=1/N$. In the remaining even cases take $q=2N-1$ and solve $3a\equiv2\pmod q$. The two classes $\pm(N-2)$ that would hit $\pm1$ are absent, no speed hits zero, and the added speed lands at $-2$.

### Upper bounds

The lineup includes speeds $1,\ldots,N-3$. The $N-2$ points $0,t,\ldots,(N-3)t$ on a unit circle have two consecutive points at distance at most $1/(N-2)$, with collisions counted. Their index difference is an included speed. Thus $D_N\le1/(N-2)$.

At any maximizing time $a/q$ in lowest terms, the denominator divides a sum of two distinct speeds. This follows from the opposing slopes of the nearest-distance curves at a peak, and holds also at a common half-turn. Hence $q\le(N-1)+(2N-4)=3N-5$. Write the gap there as $k/q$ with integer $k$ without reducing this second fraction. The two bounds imply $k\le3$. [Kravitz, *Barely lonely runners and very lonely runners*, Proposition 2.1](https://escholarship.org/uc/item/3wx931fh)

For $k/q>2/(2N-1)$, the inequalities $k(N-2)\le q<k(2N-1)/2$ and $q\le3N-5$ give just seven possibilities.

| $k$ | Possible $q$ | What the speeds force |
|---:|---|---|
| 1 | $N-2,\ N-1$ | A speed is divisible by $q$, so the gap is zero. |
| 2 | $2N-4$ | The doubled speed is exactly $q$. |
| 2 | $2N-3$ | Every nonzero speed class up to sign occurs. The missing $N-2$ is represented by $-(N-1)$. A speed therefore lands at $\pm1$. |
| 2 | $2N-2$ | Only the class of $N-2$ can be missing up to sign. For even $N$ it is a nonunit and cannot land at $\pm1$, so a present class does. For odd $N$ the candidate gap is $1/(N-1)$. |
| 3 | $3N-6,\ 3N-5$ | Some present speed lands within two ticks of zero, by the argument below. |

For the last row let $b$ be the smaller positive representative of $\pm a^{-1}\pmod q$. If $b\le N-1$ then either speed $b$ lands at $\pm1$ or $b=N-2$ and the doubled speed lands at $\pm2$. If $b\ge N$, then $0<q-2b\le N-5$. Positivity follows because $b$ is a unit and $q>2$. The speed $q-2b$ is therefore present and lands at $\pm2$. This excludes $k=3$ in the last row.

Only the odd branch can exceed $2/(2N-1)$, and its upper bound is the claimed $1/(N-1)$. To finish the $N\equiv2\pmod6$ branch, suppose $1/N<k/q\le2/(2N-1)$. With $1\le k\le3$ and $q\le3N-5$, the sole possibility is $k=2$, $q=2N-1$. All nonzero classes up to sign except $N-2$ occur on that clock. Here $3$ divides both $N-2$ and $q$. The missing class is a nonunit, so the inverse of $a$ is represented up to sign and some speed lands one tick away. This excludes the last candidate and completes the proof.

## What the physics analogy lets us measure

Watching from a runner of speed $u$ replaces every speed $v$ by $v-u$. The shared clock makes this a classical change of reference frame. Encode a position by $z_v(t)=e^{2\pi i vt}$. The phase relative to the chosen runner is $z_v(t)\overline{z_u(t)}=e^{2\pi i(v-u)t}$. In this representation it is the closest relative phase that determines the gap. Quantum evolution also uses complex phases. Using that mathematical language here requires no assumptions about quantum behavior of the runners. [Kravitz, §1.1](https://escholarship.org/uc/item/3wx931fh) · [MIT, Quantum Theory I, Lecture 7](https://ocw.mit.edu/courses/8-321-quantum-theory-i-fall-2017/42767c0b651a33268189c7ef1f87630e_MIT8_321F17_lec7.pdf)

A control shows exactly which distinctions a wave summary can discard. For consecutive speeds $0,\ldots,N-1$ and even $N=2n$, compare two times. At $1/N$ every runner is lonely and the positions form a regular $N$-gon. At $2/N$ every runner coincides with a partner. Yet for every $m=1,\ldots,n-1$, the sum $\sum_{v=0}^{N-1}z_v(t)^m$ vanishes at **both** times. This follows by summing the roots of unity on each polygon. At 1,000 runners the first 499 such measurements agree exactly. The relative phases retain the collisions and the actual gaps.

A recent preprint by Beck and Everett proves that every tight integer-speed instance, as well as any hypothetical counterexample, has a short integer relation among its speeds. This gives a research question across different families. Which relations explain why the ticks nearest the chosen runner are empty at a successful time? A relation by itself does not give that time. [Beck and Everett, *Lonely Runner Relations*](https://arxiv.org/abs/2609.06259)

## Reproduce the comparisons

This Python program uses exact integer residues and rational comparisons. It scans all reduced times in the first half-period up to the rigorous denominator bound. For $N=4$ through 60 it checks the formula, then independently ranks the local peaks at nine and scans all possible maximizing denominators at 1,000. At 1,000 the unique optimal time in the first half-period is $667/1999$. Its reflection $1332/1999$ is the other optimal time in the full period.

```python
from fractions import Fraction
from itertools import combinations
from math import gcd

def speeds(n):
    return tuple(range(1, n-2)) + (n-1, 2*n-4)

def predicted(n):
    if n % 2:
        return Fraction(1, n-1)
    if n % 6 == 2:
        return Fraction(1, n)
    return Fraction(2, 2*n-1)

def exhaustive(n):
    v = speeds(n)
    best = Fraction(0)
    winners = []
    # At an optimum the reduced denominator divides some pair sum.
    # Scanning all denominators up to the largest pair sum is a superset.
    for q in range(2, v[-1]+v[-2]+1):
        for a in range(1, q//2+1):
            if gcd(a,q) != 1:
                continue
            residues = [(a*s) % q for s in v]
            k = min(min(r,q-r) for r in residues)
            gap = Fraction(k,q)
            if gap >= best:
                if gap > best:
                    winners = []
                    best = gap
                active = tuple(s for s,r in zip(v,residues) if min(r,q-r)==k)
                winners.append((str(Fraction(a,q)), active))
    return best, winners

if __name__ == '__main__':
    for n in range(4,61):
        answer, winning = exhaustive(n)
        assert answer == predicted(n), (n,answer,predicted(n))
        if n <= 9:
            print(n, answer, winning)
    n=1000
    v=speeds(n)
    a,q=667,1999
    near=[(s,((s*a+q//2)%q)-q//2) for s in v if min((s*a)%q,(-s*a)%q)<=2]
    print('1000 witness and signed closest residues:',near)
    print('All 57 sizes passed')

def interior_peaks(n):
    velocities = speeds(n)
    # Below distance 1/2 the nearest traces are differentiable at a positive
    # local peak. One must be increasing and another decreasing.
    denominators = {v+w for v,w in combinations(velocities, 2)}
    candidates = {Fraction(a,q) for q in denominators for a in range(1,q//2+1)}
    peaks = []
    for time in candidates:
        q = time.denominator
        residues = [time.numerator*v % q for v in velocities]
        k = min(min(r,q-r) for r in residues)
        if k and k in residues and q-k in residues:
            peaks.append((Fraction(k,q), time))
    return sorted(peaks, reverse=True)

def large_case(n):
    velocities = speeds(n)
    incumbent = Fraction(1,n)
    winners = []
    bound = velocities[-1] + velocities[-2]
    for q in range(2, bound+1):
        occupied = {min(v%q, (-v)%q) for v in velocities}
        if 0 in occupied:
            continue
        # Find numerators that keep every occupied residue clear at 1/n.
        # A speed mapping to +j or -j equals +/-j/a mod q.
        forbidden_ticks = range(1,(q-1)//n+1)
        for a in range(1,q//2+1):
            if gcd(a,q) != 1:
                continue
            inverse = pow(a,-1,q)
            if any(min(j*inverse%q,(-j*inverse)%q) in occupied for j in forbidden_ticks):
                continue
            k = min(min((a*v)%q,(-a*v)%q) for v in velocities)
            gap = Fraction(k,q)
            if gap > incumbent:
                winners = []
                incumbent = gap
            if gap == incumbent:
                winners.append(Fraction(a,q))
    return incumbent, winners

if __name__ == "__main__":
    peaks = interior_peaks(9)
    print('Nine-runner peaks:', peaks[:5])
    assert peaks[:2] == [(Fraction(1,8), Fraction(7,16)), (Fraction(2,17), Fraction(5,17))]
    best, first_half = large_case(1000)
    assert (best, first_half) == (Fraction(2,1999), [Fraction(667,1999)])
    print('1000-runner maximum, first-half times:', best, first_half)

```
