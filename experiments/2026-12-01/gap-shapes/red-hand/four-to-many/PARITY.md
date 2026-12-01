# Two ways to carry a smaller clock’s opening forward

## Keep a quarter turn at every size

Start with any four distinct integer speeds. The four-runner theorem gives each marked hand an instant when its nearest opponent is at least a quarter turn away. Double every old speed and add any odd speed $w$. For an old marked hand of original speed $r$ and witness $t$, examine
$$t/2 \quad\text{and}\quad (t+1)/2.$$
Every doubled old hand has its original position at both instants. The new hand's positions relative to red differ by $(w-2r)/2$, a half turn modulo one. At least one of the two distances is at least $1/4$. When the new hand is marked, $1/2$ puts it half a turn from all the old hands together. Both statements include equality.

This can be repeated, with a different odd speed each time. Every observer in every resulting clock has a witness with clearance at least $1/4$, for arbitrarily many hands. Starting with $0,1,2,3$ shows the constant is sharp for this family. From zero, the three retained speeds $K,2K,3K$ cap the peak at $1/4$: among the four points $0,Kt,2Kt,3Kt$ two are separated by at most a quarter turn, and their difference is a retained relative position. Direct arithmetic on one instance, doubling speeds then adding $2n+1$ at size $n$, checked all 999,000 final gaps for 1,000 observers. Among the selected times 999 give a quarter turn and one a half turn.

### Recognizing when a clock admits the reduction

More generally suppose the retained integer speeds are all congruent to $c$ modulo $D\ge2$, and the added speed $w$ differs from that class. Shifts by $j/D$ preserve all old relative positions. For any old red hand, the newcomer visits $q=D/\gcd(D,w-c)\ge2$ equally spaced positions relative to it. At least one position is within $1/(2q)$ of the antipode, giving clearance $\ge1/2-1/(2q)\ge1/4$. For the new red hand take the best $j/D$ starting at zero. All old hands coincide there and its distance is $\lfloor q/2\rfloor/q\ge1/3$.

To test a given set $S$, let $g(S)$ be the gcd of its pairwise speed differences. Removing $w$ leaves a common class that excludes $w$ exactly when $g(S\setminus\{w\})>g(S)$. Indeed $g(S)=\gcd(g(S\setminus\{w\}),w-c)$ for any retained speed $c$. Choose $D=g(S\setminus\{w\})$ in the forward construction. A modulus that distinguishes $w$ continues to distinguish it after deleting any other speed as long as some other hand remains. Consequently, whenever any removal sequence reaches four hands, a greedy sequence also can: remove any admissible hand and carry out the original sequence on the remaining subset, skipping deletions no longer needed.

This quarter-turn family is strongly structured. The five-hand clock $0,1,2,3,4$ passes the ordinary conjecture but admits no such deletion. On the project's previously drawn irregular clocks of sizes 5 through 1,000, only the five-hand instance admitted even the first deletion (one out of 996). Common-period perturbations are established pre-jump techniques. [Ho Tin Fan and Alec Sun, Theorem 4](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i1p38/pdf) gives the closely related stronger-threshold estimate for primitive stationary-observer speed sets with all but one sharing a factor. No priority claim is made here.

## Preserve every labeled distance by reflecting one opponent

Place red at 0 and retain $5,6,10$. At $t=1/15$ their clockwise positions in fifteenths are $5,6,10$. This is the first time attaining their peak $1/3$: speeds $5,10$ alone cap the peak at $1/3$, by applying the gap argument to $0,5t,10t$. An added speed 1 blocks at $1/15$ and its reflection $14/15$, and the full clock $0,1,5,6,10$ has no gcd deletion. At $4/15$, the old positions are $5,9,10$ in fifteenths. Only speed 6 reflected. Every old distance survives exactly, while the newcomer clears red by $4/15$.

The general arithmetic test is short. For primitive old integer relative speeds $u_i$ (gcd of their absolute values 1) and a reduced old witness $a/q$, every time giving the same labeled distances has the form $b/q$ modulo one, where
$$b\equiv a\ \text{or}\ -a\pmod{q/\gcd(q,|u_i|)}\quad\text{for each }i.$$
Indeed equal distances imply $u_it'\equiv\pm u_i a/q\bmod1$, hence $qu_it'$ is integral for each $i$ and Bézout gives $qt'$ integral. Substitution gives the congruences. In this example the moduli are $3,5,3$ and the resulting numerators are $1,4,11,14$.

For this fixed observer and core the construction handles every distinct positive integer added speed $w$:
* If $w$ lies outside $0,\pm1,\pm2\bmod15$, use $1/15$.
* If $w\equiv\pm1,\pm2\bmod15$, use $4/15$. The new distance in fifteenths is 4 or 7.
* If $15\mid w$, use $1/15+1/(5w)$. The new distance is exactly $1/5$. Every old distance changes by at most $10/(5w)\le2/15$, so all stay at least $1/3-2/15=1/5$.

Through added speed 1,000 the three rules covered 665, 266 and 66 admissible additions respectively. The modular-and-perturbation argument proves the unbounded assertion for this selected core. It supplies a way to transfer an opening when positions alone carry too much information. Neither construction establishes transfer for arbitrary lineups.
