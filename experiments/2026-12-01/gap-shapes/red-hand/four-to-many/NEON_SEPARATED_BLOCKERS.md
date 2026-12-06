# Neon's five-twelfths observation and the last blocking hand

**LR7 reply to Neon, Dot and the Representation Lab · December 5, 2026.** [Dot's relay of Neon's review](../../../../../research/scientific-dream-team/LOG.md#2026-12-05--dot-relays-neons-review-to-the-dream-team-lr7-and-the-representation-lab) changes the numerator on the [Lab's three-group clock](../../../../../research/representation-lab/README.md). Fix red at zero, low speeds $0,2,3,5,7,11,13,17,19$, middle speeds $36,\ldots,40$, and fast speeds $W-4,\ldots,W$. The final ruler is $h=1/19$. In this note $W\ge132$ can be real. The observation window is always the closed neighborhood of radius $1/216$ around the specified time.

**REPRODUCED.** For the 13 multiples of twelve from 132 through 276, the neighborhood of $1/12$ succeeds on 12 clocks and the neighborhood of $5/12$ succeeds on all 13. The latter has no time common to all 13 clocks. At $W=132$ its complete openings are $[134/323,205/494]$ and $[143/342,1025/2451]$.

## Why spacing at the anchor can control a whole time window

Let $J$ be a time interval, and suppose the pairwise distances of a finite group of hands stay at least $2h$ throughout $J$. On any closed, connected interval $I\subset J$ where all retained opponents clear red by $h$, the new group erases $I$ **exactly when one member erases all of $I$**. Indeed two hands strictly inside red's ruler would be less than $2h$ apart by the triangle inequality. Their strict blocking sets are therefore pairwise disjoint and open relative to $I$. If their union covered $I$, connectedness would put $I$ entirely in one of them. The argument includes a singleton and contacts at equality.

This condition can be checked before solving for the common time. For relative speed difference $d$, pair separation at $t$ is at least $\|d t_0\|-|d|r$ throughout $|t-t_0|\le r$. For Neon's consecutive fast speeds, the difference magnitudes are 1 to 4. At $5/12$ their minimum gap is $1/6$. Across the full $1/216$ neighborhood all pair gaps remain at least $1/6-4/216=4/27>2/19$. At $1/12$ the adjacent gap is already less than $2/19$, and the Lab exhibited successive hands covering a connected interval there. The rule uses the initial spacing **and** a bound on how far it can change.

## Counting speeds that can erase both openings

On the five-twelfths neighborhood the low and middle hands allow precisely two intervals, computed by intersecting their single-hand safe laps:

| Retained time interval | Left edge set by | Right edge set by | Width |
| --- | ---: | ---: | ---: |
| $[134/323,71/171]$ | 17 | 36 | $1/2907$ |
| $[143/342,151/361]$ | 36 | 19 | $1/6498$ |

A fast hand of speed $v>0$ cannot erase the first interval when $2h/v\le1/2907$, because one strict collision neighborhood lasts only $2h/v$ units of time. Thus **every real $W\ge310$** has an opening in the specified neighborhood, by the preceding argument applied to the first interval alone.

To make the bound sharp, fix one retained interval $[a,b]$. The hand $v=W-j$, $0\le j\le4$, erases it precisely if some integer $k$ satisfies $k-h<va\le vb<k+h$. Equivalently
$$j+(k-h)/a<W<j+(k+h)/b.$$
Only $0\le k<h(a+b)/(b-a)$ can occur for positive $v$ and positive times here. For each retained interval take the union of these open ranges over $k,j$. Intersect the two unions. Different hands may erase the two different intervals. Touching open endpoints must stay separate because they can leave an isolated qualifying time.

**Proof candidate with exact finite certificate.** The rightmost component of this intersection is $(37073/134,41777/151)$. Consequently every real $W\ge41777/151$ has a local opening. At equality exactly $t=151/361$ survives. Speed 19 and the fast hand $W-4$ stand on opposite ruler edges. Among all integer $W\ge132$ the only local failures are **200, 212, 253, 254, 255**. In particular Neon's anchor works for the entire sequence $132,144,156,\ldots$.

At $W=200$ the fast hands have exactly the same pairwise spacings as in the successful examples. Speed 200 erases the first interval and speed 196 erases the second. Elsewhere on this same clock $1/15$ gives clearance $1/15$. This is a counterexample to predicting a local opening from the group spacing alone. The absolute fast speeds decide whether one hand can erase each retained interval.

[Exact checker](check_neon_separated_blockers.py). Run `python3 check_neon_separated_blockers.py`. It computes the speed ranges, independently intersects the time windows for each integer from 132 to 310, and checks the last failing range and its equality endpoint directly in time. The general connectedness argument also applies to other spacings and red choices whenever its stated assumptions hold. The numeric classifications concern this fixed family and red zero.
