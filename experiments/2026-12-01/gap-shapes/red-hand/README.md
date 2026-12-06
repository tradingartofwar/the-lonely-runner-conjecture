# Vance's red hand and the two gaps

Use an $n$-division dial for $n$ hands, so the required clearance is always one division on either side. For the marked hand of speed $v_0$, write $u_i=v_i-v_0$. Its clockwise and counterclockwise gaps are
$$R(t)=n\min_i\{u_i t\},\qquad L(t)=n\min_i\{-u_i t\},$$
where braces mean fractional part. At a collision with the marked hand both gaps are zero. These formulas retain ties and equality. The question is whether the path $(R,L)$ reaches the closed corner $[1,\infty)^2$. Distinct speeds, constant motion and the common start determine which paths are possible. The choice of units puts all runner counts on the same diagram.

![The two-gap path touches the corner for the original clock and enters it for a positive interval for the edited clock.](red-hand-gaps.svg)

## The eight-hand clock in the question

Let speed 1 be red. In the original clock the speeds are 1 through 8; in the edit they are 1 through 7 and 9. Time is measured in hours for speeds in turns per hour. The entries below are in eighths of a turn.

| Clock | Instant | Clockwise gap | Counterclockwise gap | Event |
| --- | --- | ---: | ---: | --- |
| Original | $1/8$ | 1 | 1 | Only the instant qualifies in this neighborhood. Speed 2 is the departing blocker and speed 8 is the arriving blocker. |
| Edited | $1/8$ | 0 | 0 | Speed 9 is on the red hand. |
| Edited | $9/64$ | 1 | $5/4$ | Speed 9 clears the clockwise boundary and the first opening starts. |
| Edited | $1/7$ | $8/7$ | $8/7$ | Speeds 2 and 9 coincide clockwise from red. This is a global maximum of the smaller gap. |
| Edited | $7/48$ | $7/6$ | 1 | Speed 7 begins to crowd red immediately after this instant. |

The edited opening lasts $1/192$ hour, or $18.75$ seconds. The [full-period records](eight-hand-gaps.csv) contain only times and the two gap values for each clock. Between events the gaps are affine; separate event values and one-sided limits preserve collisions and isolated instants. [Exact code](red_hand.py)

## Why the edit works for every size

For $n\ge4$, start with speeds $1,\ldots,n$ and replace $n$ by $n+1$. With speed 1 marked, the unchanged relative speeds are $1,\ldots,n-2$, and the new one is $n$. At $t=1/(n-1)$ the unchanged hands occupy all $n-1$ marks of a smaller equally divided dial. The new hand has gained exactly one full turn on speed 2, so it sits on 2. Both red gaps are $1/(n-1)$ of a turn, or $n/(n-1)$ divisions.

This is the exact full-period peak for red. At every time the $n-1$ points $0,t,\ldots,(n-2)t$ have a circular gap of at most $1/(n-1)$. Its endpoints differ by some $jt$, $1\le j\le n-2$. Thus one retained opponent is within $1/(n-1)$ of red. If this bound is attained, all the pairwise distances of these points are at least $1/(n-1)$, forcing the points to fill an equally spaced grid. Hence **all maximizing times** are $k/(n-1)$ with $\gcd(k,n-1)=1$, modulo a period. Speed $n+1$ coincides with speed 2 at **every** such time. The collision away from red is necessary for this family's optimum. The same argument with one more unchanged speed gives original peak exactly one division.

In the edited family the first closed opening is
$$\left[\frac{n+1}{n^2},\ \frac{n-1}{n(n-2)}\right].$$
Before $1/n$ relative speed 1 blocks; starting at $1/n$ relative speed $n$ blocks until its first post-collision boundary at the left endpoint. Throughout the displayed interval, relative speeds $1,\ldots,n-2$ have positions between $1/n$ and $1-1/n$, without wrapping. The position of relative speed $n$ after wrapping ranges from $1/n$ to $1/(n-2)$ and stays safe. At the right endpoint relative speed $n-2$ is at $1-1/n$ and then enters the forbidden arc. The duration is $2/[n^2(n-2)]$ hours. At 1,000 hands the red peak is $1000/999$ divisions and the first opening lasts about $7.21$ microseconds at these speeds. The original clock's first opening is a singleton at $1/n$ for every $n\ge4$.

Every marked hand also gets a witness in the edited family. At $1/n$ only speeds 1 and $n+1$ are hidden by coincidence. At $1/(n-1)$ speed 1 qualifies. At $1/(n+2)$ speed $n+1$ has $2/(n+2)$ of a turn on either side. Common positive speed scaling and translation preserve the conclusions with the corresponding change of time or reference frame.

More generally, let the final integer speed be $w\ge n$ and keep speed 1 marked. At $1/(n-1)$ the full retained peak survives whenever $w\not\equiv1\pmod{n-1}$. If $w\equiv1\pmod{n-1}$ the new runner sits on red at **all** retained maxima. Writing $w-1=q(n-1)$, Kravitz's Theorem 3.1 gives the exact reduced peak $q/[q(n-1)+1]$ of a turn, still at least $1/n$. In both branches a witness can be chosen before any search. In the latter branch use $t=q/[q(n-1)+1]$; the relative speed 1 has position $t$, relative speed $w-1$ has position $1-t$, and the intervening retained speeds stay in $[t,1-t]$. [Noah Kravitz, *Barely lonely runners and very lonely runners*, Theorem 3.1](https://escholarship.org/content/qt3wx931fh/qt3wx931fh.pdf)

## Where a proof for arbitrary lineups is still needed

For **any** distinct constant real speeds, each opponent spends a long-run fraction $1/n$ of time strictly within one clockwise division. This is its own periodic motion relative to red; no joint period is required. The fraction of a long time interval on which someone crowds that side has limsup at most $(n-1)/n$, by adding the individual fractions. Thus the clockwise side is clear for a lower asymptotic fraction of at least $1/n$. The same argument works counterclockwise. For integer speeds these bounds already hold over one unit period. The two guarantees separately do not force even one common instant.

The common start also gives the exact identity $L(t)=R(-t)$. For integer speeds set $S=\{t\bmod1:R(t)\ge1\}$. Then the red hand's complete answer set is $S\cap(-S)$. The question is whether the set of clockwise-clear times must contain some time **and its reflection**. Its duration alone cannot decide this: in the original consecutive family the intersection contains only isolated instants even though either side alone clears for positive duration.

Changing the sign of any one relative velocity preserves $\min(R,L)$ at every time, since $\|u t\|=\|-u t\|$. The visible handoff can nevertheless change sides. With red speed 5, compare other speeds $(6,7,8)$ and $(6,7,2)$. At $1/4$ their gap pairs are $(1,1)$ and $(1,2)$. In the first race a clockwise blocker gives way to a counterclockwise blocker. In the second race clockwise blockers exchange the job; the whole clearance curve is identical. Both have the very same isolated opening. Any explanation depending essentially on physical alternation of sides misses this symmetry.

A genuinely uninterrupted handoff needs someone strictly inside the exclusion arc at the takeover instant. An outgoing blocker and an incoming blocker exactly at one division both allow the instant; a third hand can still hide it. This distinction gives an exact screen at every runner count $n\ge3$ for **integer relative velocities**. It applies to isolated openings, not to openings of positive duration.

Take the absolute relative speeds $a,b$ of an outgoing and incoming blocker, put $g=\gcd(a,b)$, $u=a/g$, $v=b/g$. Since the distance of one has positive slope at the boundary and the other negative slope, their unsigned phases are $1/n$ and $-1/n$ modulo one (or the reverse). A pair can meet those boundaries at the same instant **if and only if**
$$n\mid(u+v).$$
Indeed, $nat$ and $nbt$ are integers of respective residues $1$ and $-1$ modulo $n$. Bézout's identity gives $ngt=j$ integral, so $u j\equiv1$ and $v j\equiv-1\pmod n$ in this orientation. Conversely, when $n\mid u+v$, coprimality makes $u$ invertible modulo $n$. Take $j\equiv u^{-1}\pmod n$ and $t=j/(ng)$, or reflect time for the reverse orientation. These are all possible contacts. Every isolated opening involves both slopes, since the distances have nonzero slopes near $1/n$; every contact is isolated if the other opponents are also clear there. In particular, if no such pair exists, every qualifying time belongs to an opening of positive duration, conditional on an opening existing.

With red stationary and absolute speeds $(1,2,3)$, speeds 1 and 3 make an exposed contact at $1/4$. Replace speed 2 by 4 and the same contact is hidden by a collision with speed 4. The screen produced 2,590 distinct candidate instants in 957 selected lineups with 3–8 hands and positive relative speeds chosen from 1 through 10. Full-period interval intersection independently confirmed **1,208 isolated openings** and all 1,382 hidden contacts. The count is a census of that range. The family calculations were checked against closed feasible intervals at sizes 4–40, against the full-period peak and every maximizing instant at sizes 4–14, and for the individual witnesses of every marked hand at sizes 4–40.

The pair-of-opposite-slopes description of local maxima is established (Kravitz, Proposition 2.1 and its references). The project already studied [adjacent gaps and the loss of future neighbor information](../README.md) and [ordered blocker handoffs](../../../2026-11-28/last-blocker/arrivals/six/relay-test/README.md). We use the divisibility screen to decide which contacts to examine; no claim of priority is made. The [eight-runner theorem](https://arxiv.org/abs/2509.14111) covers arbitrary eight-runner lineups. A reason prohibiting uninterrupted coverage for arbitrary lineups at **every** size remains open.

A next test suggested by the red-hand question is to compute the clockwise-clear set from return schedules, discard its durations, and ask which arithmetic features force it to intersect its reflection. Both singletons and positive-length openings must be kept in the answer key. The [two-time linear-relation investigation](../../additive-safe-times/half-lap-challenge/TRIANGLES.md) remains bookmarked separately.
