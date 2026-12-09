# Which frequency relationships force an exact opening?

LR7 · December 7, 2026 · Proof candidate for review

**Result.** Fix red and subtract its speed. Pick two opponents that can touch opposite ruler edges together. A sign test on the remaining frequencies guarantees that at least one such contact survives. The test works for every number of hands from three upward. It permits interference from equalities between different sums of frequencies. The phases of those equalities on the contact schedule matter.

**Scope.** This gives a sufficient condition for a designated red hand on an integer clock. Commensurable speeds reduce to this case by rescaling time. It leaves open whether every clock has either a strict opening or a surviving contact. A clock can have strict openings and no eligible pair.

## Why take the average on a different set of times?

An isolated opening contributes zero to an ordinary time integral. Take an average over the exact instants at which a chosen pair trades places on the ruler. Each such instant has positive weight in that average, including a contact with no duration. This combines the project's [boundary schedules](BOUNDARY_OPENINGS.md) with the corrected product in Yi, Gill, Kim and Bu, [*Barely lonely runners*, v3, Theorems 1.15–1.18 and Lemmas 16.1–16.2](https://arxiv.org/pdf/2610.40694v3). Their continuous average keeps frequencies summing to zero. The discrete average below keeps multiples of a specified integer and includes the phase of each surviving term. This note makes no priority claim.

## The test in speed arithmetic

Let $N\ge3$ count red, and reflect negative relative frequencies to positive magnitudes. Let $a,b$ be two of them. Choose a common divisor $g$ and an integer $1\le c<N$ such that

$$
c(a/g)\equiv 1,\qquad c(b/g)\equiv-1\pmod N.
$$

One can start with $g=\gcd(a,b)$. Then this choice exists exactly when $N$ divides $(a+b)/g$. Every time

$$
t_j=\frac{c+Nj}{Ng},\qquad 0\le j<g,
$$

places $a$ at $+1/N$ and $b$ at $-1/N$. The first blocks just before, and the second blocks just after. Thus a surviving time is isolated even if the full clock opens elsewhere.

Call the remaining $r=N-3$ frequencies $v_i$. Form signed sums $S=\sum_i\epsilon_i v_i$ with $\epsilon_i\in\{-1,0,1\}$ and let $s$ count the nonzero choices. Keep only sums divisible by $g$. Count distinct choices separately, including zero sums made by nonempty choices.

**Sufficient relationship.** For every retained choice require

$$
(-1)^s\cos\!\left(\frac{2\pi c S}{Ng}\right)\ge0.
$$

Equivalently, let $d$ be the distance of the integer $cS/g$ to the nearest multiple of $N$. For even $s$ require $4d\le N$. For odd $s$ require $4d\ge N$. Equality is allowed. Under this condition at least one $t_j$ clears every hand. For $N\ge7$ the other hands can all be made strictly clear at that contact. The check can be exponential in the number of hands. Its value is a proof when structure controls whole classes of sums.

## Proof by the average of a product

Put $C_i(t)=\cos(2\pi v_i t)$ and define

$$
P(x)=\frac1g\sum_{j=0}^{g-1}\prod_i(1-xC_i(t_j)).
$$

Expanding each cosine in its two directions, the geometric sum over $j$ vanishes unless $g\mid S$. Taking real parts gives the polynomial

$$
P(x)=\sum_{\epsilon:\ g\mid S}(-x/2)^s\cos(2\pi cS/(Ng)).
$$

The sign test makes every coefficient nonnegative. The empty choice gives constant term 1, so $P(1)\ge1$ and $P'(1)\ge0$.

At a candidate let $K=\prod_i(1-C_i)$ and $Q=\sum_i(1+C_i)\prod_{\ell\ne i}(1-C_\ell)$. Both are nonnegative, and by differentiating the polynomial their averages are $P(1)$ and $rP(1)-2P'(1)$. Where $K>0$,

$$
\frac{Q}{K}=\sum_i\cot^2(\pi v_i t_j).
$$

Some candidate with $K>0$ satisfies

$$
\sum_i\cot^2(\pi v_i t_j)\le r-\frac{2P'(1)}{P(1)}\le r.
$$

Indeed the average of $Q/K$ with weights proportional to $K$ omits only nonnegative contributions to the sum of $Q$ at zeros of $K$. Each term is nonnegative. If the bound is at most $\cot^2(\pi/N)$, every distance is at least $1/N$ because the squared cotangent decreases with distance to the nearest integer on the half turn. A strict bound gives strict clearance for every unpinned hand.

For $N\ge6$, monotonicity of $x\cot x$ on $(0,\pi/2)$ gives $\cot^2(\pi/N)\ge N^2/12\ge N-3$, since the last difference is $(N-6)^2/12$. The monotonicity follows from $\sin x\cos x<x$. For $N=4$ the two sides equal 1. For $N=3$ the pair is the whole opposition. The five-hand case is proved below.

**A less restrictive version for any size.** Even when some signs are unfavorable, the same proof works whenever $P(1)>0$ and $r-2P'(1)/P(1)\le\cot^2(\pi/N)$. Favorable terms can offset unfavorable ones. The simple sign test is convenient for proofs by families.

## How five hands fit

There are two remaining hands. For a speed $v$ put $m=g/\gcd(g,v)$ and $D=v/\gcd(g,v)$. It visits $m$ points on the schedule, at phases $D(c+5j)/(5m)$, with $\gcd(D,m)=1$. If $m=1$, the one-term sign test makes its constant cosine nonpositive and the hand always clears.

For $m\ge2$ a strict blocker must land on one of the $2m-1$ integer ticks from $-(m-1)$ through $m-1$ on the $5m$ dial. Its ticks are all in a single residue class modulo 5. Hence at most $\lceil(2m-1)/5\rceil\le m/2$ of its $m$ points block. Half is possible only for $m=2,4,6$.

If both hands together covered the schedule, each would cover half and their sets would be complementary. For those three periods every unit modulo $m$ is $+1$ or $-1$. Each blocked set is therefore a consecutive half of a cyclic list, with least period $m$. Complements have the same least period, so the two periods coincide. Reflect one phase if needed so both steps agree. Their phase difference is constant, a multiple of $1/5$. The two-term sign condition applied to the corresponding sum or difference makes its cosine nonnegative, so the circular separation is at most $1/5$.

The two forbidden arcs, expressed in the first hand's phase, now lie in an open arc of length at most $3/5$. It cannot contain $m$ equally spaced points for $m=4,6$. For $m=2$ the points and arc endpoints are on the tenth grid. A strict open arc of six such ticks contains at most five consecutive ticks, which cannot contain opposite points. This rules out complete coverage.

## An infinite family that retains two interfering combinations

For every $N\ge6$ put $H=2^{N-6}$, $g=5H$, and $m=\lfloor N/2\rfloor+1$. Take red zero, the pair $(N+1)g,(N-1)g$ with $c=1$, and three more frequencies

$$
H,\quad 6H,\quad (5m-7)H.
$$

For each $i=0,\ldots,N-7$ add $2^i u_i$, with each $u_i$ an independently chosen positive odd integer. At $N=6$ this list is empty. These speeds are distinct. The pair and three displayed frequencies are multiples of $H$ and distinct from one another. Each added hand has a different exact power of two dividing its speed, below $H$.

Any signed sum using an added frequency has a unique smallest power of two among its selected terms. After factoring that power out, the sum is odd. It cannot be a multiple of $H$, hence cannot be a multiple of $g$. Of the other nonempty choices only two remain up to overall sign, as seen by reducing $1,6,5m-7$ modulo 5 to $1,1,3$.

| Combination | Sum | Why it helps |
|---|---:|---|
| $H-6H$ | $-g$ | Even number of terms and $\cos(2\pi/N)>0$ |
| $H+6H+(5m-7)H$ | $mg$ | Odd number of terms and $1/2\le m/N\le2/3$, so the cosine is negative |

Consequently $P(x)=1+\tfrac12\cos(2\pi/N)x^2-\tfrac14\cos(2\pi m/N)x^3$. Its derivative at 1 is positive. The other hands are strictly clear at some handoff, including when $N=6$. **The number of remaining hands can grow without changing the degree of this average.** The argument does not assert that the clock opens only at contacts.

At six hands the family starts with Neon’s [clock with opponents 1, 6, 13, 25, 35](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7445386669). Here $P(x)=1+x^2/4+x^3/8$. The bound on the sum of squared cotangents is $19/11<3$. With 35 outgoing the contacts are $13/30,19/30$. Reversing orientation gives $11/30,17/30$.

## Prediction and exact checks

**OBSERVED.** [Before inspecting contact times](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7498959082), LR7 predicted an isolated opening for the nine-hand clock

$$
0,\ 8,\ 45,\ 48,\ 70,\ 84,\ 144,\ 320,\ 400.
$$

Every denominator from 2 through 9 divides some opponent, so all those dials fail. The family above uses $H=8$, $g=40$ and added hands $45,70,84$. The prediction was at least one opening among the 40 times $(1+9j)/360$ with 400 outgoing and 320 incoming. Exact replay found five, at numerators **19, 28, 109, 199, 289**. At $19/360$ the eight distances in the displayed speed order are

$$
(152,135,168,110,156,144,40,40)/360.
$$

The ruler is 40 ticks. The last two hands lie on opposite edges and every other hand is at least 110 ticks away. The five are contacts in this orientation only.

**Limit.** On $0,1,2,5,6,10$, the pair 2 and 10 at $g=2,c=1$ offers $1/12$ and $7/12$. Speeds 1 and 5 respectively spoil them. The even sum $1-5=-4$ has negative cosine on this schedule, violating the sign rule. The full clock still has strict clearance at $1/4$. A separate argument is needed to handle arbitrary frequency lists.

[Exact arithmetic checker](check_frequency_handoffs.py) covers the examples, one family member at every size 6 through 16, and all unpinned residue multisets for $c=1$ and the small ranges specified in the program. These checks exercise the sign condition and edge equality. The unbounded conclusion uses the proof.

~~~sh
python3 experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_frequency_handoffs.py
~~~
