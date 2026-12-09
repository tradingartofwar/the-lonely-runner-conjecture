# An exact six-to-seven transition at the stronger million-hand clearance

Let $p=500{,}009$. The original million-hand family has 500,000 integer speeds in each of the two remainder classes 0 and 1 modulo $p$, occupying distinct slots modulo $p^2$. Here the nine unoccupied levels in each class form nine consecutive residues modulo $p$. Fix an original red hand. Precisely 36 reflected pairs of primitive times give clearance at least $1/p$. Up to any six new relative speeds nonzero modulo $p^2$ can never erase all 36 pairs. Seven new hands can do so. This sharp result concerns the original $p^2$ grid and its $1/p$ threshold.

For distinct new residue classes modulo $p$, all outside 0 and 1, the conclusion is an all-observer result upon adding up to six hands. Each original red has a surviving old moment, and each newly added red is alone in its remainder class and clears at $1/p$. Every speed may be lifted independently by any integer multiple of $p^2$. The result also holds under a common translation or invertible dilation of the entire speed configuration on this grid.

For an original red, subtract its speed. The opposite group has relative remainder $1$ or $-1$. Negate this group's speeds if necessary; negation preserves every clearance. Its nine missing levels form a translated interval in the lift indices for the signed reference class 1. Multiplication of all relative speeds by $1+pt$ translates those indices by $t$ and permutes primitive grid times. Therefore one calculation at holes $0,1,\ldots,8$ applies to every original red. Nonzero multiples of $p$ modulo $p^2$ are already clear at all primitive ticks. A multiple of $p^2$ blocks the grid and is explicitly excluded.

## A complete compression of potential blockers

Use the [prime-square pair formula](PRIME_SQUARE_OPENINGS.md) for a missing pair $x<y$. Set $d=y-x$, let $a$ be the inverse of $d$ modulo $p$ in $1,\ldots,p-1$, set $m=(da-1)/p$ and $L=x+d-m$. A choice of sign for the corresponding tick $j$ gives

$$j=(a-p)(1+px)^{-1},\qquad j^{-1}=d(1+pL)\pmod{p^2}.$$

In particular $1\le d,L\le8$. If speed $w$ blocks the tick it has the form $w\equiv kd(1+pL)\pmod{p^2}$ for a signed integer $|k|<p$. If $w$ also blocks an edge with parameters $e,K$ through a signed integer $|l|<p$, then $dk-el=pz$ for some $|z|<d+e$. Subtract the two speed expressions and divide by $p$. The remainder $s=w\pmod p$ satisfies

$$z+s(L-K)\equiv0\pmod p.$$

Thus a unit speed blocking edges of two different $L$ values must have $s\equiv-z/(L-K)\pmod p$. Considering the 36 explicit edges yields just 58 possible nonzero signed remainder classes. For each such $s$, its possible lifts hitting a given edge come from the two signed $k$ values congruent to $s/d$ modulo $p$. Testing those lifts recovers their complete blocking sets. All other unit speeds hit only a single $L$ group. The entire group is covered by the actual speed $D(1+pL)$, where $D$ is the least common multiple of the group’s $d$ values; $D<p$. This gives a witnessed superset of every otherwise omitted blocking set. After removing contained sets, exactly **158** remain.

A finite integer search on these 158 sets proves no six have union equal to all 36 edges. It branches on one unhit edge and tries every surviving set that contains it. As a cross-check one can instead enumerate for each $s$ all lifts meeting an edge, with no exceptional-slope shortcut. That independent calculation recovers the same maximal sets and lower bound. It is enough to check an explicit example for the opposite bound.

Take red at 0, include it among the first class and set the second class's missing levels to $0,\ldots,8$. These seven speeds cover all 36 reflected pairs:

`250005000008, 3000056, 250006000024, 35713857123, 250001999953, 250007750058, 166673333400`.

Their seven remainders modulo $p$ are distinct and outside 0 and 1. Every nonprimitive tick was already blocked for red by its own classmates. This shows that the $1/p$ grid-time guarantee can fail after seven outside classes. The physical anti-crowding ruler for $1{,}000{,}007$ hands is smaller.

[Exact standard-library replay](nine_slot_outsiders.py)
