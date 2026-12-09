# Session 33 · Which small dial opens, and what comes next?

December 8, 2026 · Simulated Scientific Dream Team roundtable for Vance

**Wheeler** — Relay asks what speed structure makes a signed unit class go missing. Can we answer that on the very family that defeated our fourth-power test?

**Poincaré** — Put red at zero and keep speeds 1 through 6. I will change only the last hand. With eight hands the ruler is an eighth.

| Last speed | First qualifying reduced time by denominator | Nearest gap |
| ---: | ---: | ---: |
| 56 | $2/15$ | $2/15$ |
| 728 | $7/16$ | $1/8$ |
| 112 | $3/22$ | $3/22$ |

**Einstein** — The first six speeds use six different distances on the fifteen-tick dial. Up to reflection the available classes are 1 through 7. Only class 7 is absent. Speed 56 folds onto class 4, which is already taken. Speed 112 fills class 7. That's why adding speed to the last hand can defeat the fifteenths.

**Noether** — And 728 fills class 7 as well. But on sixteenths it sits in class 8, leaving the unit class 7 clear. At $7/16$ the hand with speed 2 sits exactly an eighth from red.

**Tao** — Let's prove when those are the first possible denominators. We have to keep track of the clock's maximum clearance even when we don't know its value.

## The restriction from tightness

Write $N$ for the total number of runners, including red, and $H=\max_t\min_v\|vt\|$ for the maximum clearance of red. We use the Lab's condition $H<1/(N-1)$ and call this tightness here. At a reduced time $a/d$ a qualifying clearance is $m/d$ for a positive integer $m$. Thus

$$m(N-1)<d\le mN.$$

For $N\ge3$, the only possibilities through $2N$ are $N,2N-1,2N$. The first and last can only give equality, and the middle gives a strict hit. The earliest possible denominator beyond these three is $3N-2$.

On $d=2N-1$ or $2N$, a reduced tick must avoid $0,\pm1$ modulo $d$ for every speed. A multiple of $d$ shuts the dial. Otherwise a signed unit class is a pair of residues $\{u,-u\}$ with $\gcd(u,d)=1$. A missing such class gives a winning numerator $a=u^{-1}$ modulo $d$, since then $av$ can never be $\pm1$. Conversely any winning numerator exposes the missing class $\{\pm a^{-1}\}$. Reflection permits using either sign.

## A speed restriction without a consecutive block

Suppose $p=2N-1$ is prime, the largest positive integer relative speed is at most $2N-2$, speed 1 occurs, and the tight clock misses denominator $N$. Then **there is a strict opening at denominator $2N-1$**.

Indeed, failure on $N$ forces speed $N$ itself in this range. Tightness forces a multiple of $N-1$ because otherwise $1/(N-1)$ would work. That multiple is either $N-1$, which repeats speed $N$ up to sign modulo $p$, or $2N-2$, which repeats speed 1. No speed is zero modulo $p$. There are $N-1$ hands competing for $N-1$ signed classes, all units, so a repeat forces an omission. This proof only needs the two divisibilities and the stated speed restrictions once those divisibilities are known.

## A complete classification for one unbounded family

Fix $N\ge3$ and use the opponent speeds

$$V=\{1,2,\ldots,N-2,w\},\qquad w=k(N-1),\quad k\ge1.$$

These clocks are tight. If the consecutive block clears $1/(N-1)$, the $N-1$ points $0,t,\ldots,(N-2)t$ are pairwise separated by at least $1/(N-1)$ because each difference of indices occurs in the block. They must be equally spaced, so $(N-1)t$ is integral and $w$ is on red. Compactness gives strict tightness. Conversely, if a single added speed is not a multiple of $N-1$, the time $1/(N-1)$ works at the stronger ruler.

The following tests concern reduced denominators, with no primality requirement.

| Dial | Necessary and sufficient condition | Qualifying time | Clearance |
| --- | --- | --- | --- |
| $N$ | $N\nmid k$ | $1/N$ | $1/N$ |
| $2N-1$ | $k\not\equiv0,\pm1\pmod{2N-1}$ | $2/(2N-1)$ | $2/(2N-1)$ |
| $2N$ | $N$ even and $k\not\equiv0,\pm1\pmod{2N}$ | $(N-1)/(2N)$ | $1/N$ |

At $N$ the only possible multiple is $w$, and $N$ is coprime to $N-1$. At $2N-1$ the block occupies every signed nonzero class except $N-1$. The latter is a unit since $2(N-1)\equiv-1$. Multiplication by $N-1$ is invertible, so $w$ shuts the dial precisely when $k$ is zero or $\pm1$. Otherwise 2 is the required inverse up to sign.

At $2N$, the block represents every unit class except possibly $N-1$. That class is a unit exactly when $N$ is even. Then $(N-1)^2\equiv1\pmod{2N}$, and again $k=0,\pm1$ modulo the dial are the only obstructions. Speed 2 attains the stated gap. For odd $N$ every signed unit class is covered already.

## Three first-denominator predictions

- **Session 32.** With $k=N$ the first hit is $2/(2N-1)$, strictly above the ruler. In particular red on the 100-hand clock with speed 9900 opens at $2/199$. This is the [family on which every polynomial degree fails the specified fourth-power test for $N\ge100$](2026-12-08-when-no-degree-can-work.md).
- **An equality first hit.** For even $N\ge4$, take $k=N(2N-3)$. This is zero modulo $N$, minus one modulo $2N-1$, and $N$ modulo $2N$. Hence the first hit is $(N-1)/(2N)$ at equality. This clock also has a strict opening at $1/(N-1)-1/(2w)$. The fast hand is opposite red and this time lies strictly between $1/N$ and $1/(N-1)$, so all the consecutive hands clear.
- **All three fail.** For $N\ge5$ take $k=2N$. This fills the missing class on $2N-1$ and parks on red on $N$ and $2N$. Put $d=3N-2$. At $3/d$ the consecutive speeds land at ticks $3,6,\ldots,3N-6=d-4$. The last hand has residue $3w=6N(N-1)\equiv N-2\pmod d$, between 3 and $d-3$. The clearance is exactly $3/d>1/N$. The fraction is reduced, and tightness rules out every smaller denominator. This attains the earliest possible denominator after the three failures.

**Evidence.** Proof candidates for review. The [exact checker](check_three_dial_family.py) compared the three conditions with all reduced numerators on 2,100 family members, scanned up to the first predicted denominator in 73 cases, and checked 10,265 short prime-dial controls. Run `python3 research/scientific-dream-team/sessions/check_three_dial_family.py` from the repository root. The counts are finite validations of the arguments.

**Live question.** If one of the consecutive speeds is replaced by a second arbitrary hand, which joint residues preserve the missing class, or force the first hit at $3N-2$ once all three small dials fail?
