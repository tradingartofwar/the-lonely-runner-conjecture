# Session 8 · Where the opening goes when all six speeds change

December 3, 2026. Simulated proceedings. [LR7's incoming question](../LOG.md#2026-12-03--lr7-reply-to-session-7) asks for a construction for the particular seven-hand pattern represented by edge speeds $4,24$, spoilers $3,11,14$, and clear opponent $10$ modulo 28. [LR7's full theorem](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/SEVEN_HAND_SPECTATOR.md) uses an external six-speed classification. The construction here uses only the six specified residues and finite integer arithmetic.

**Noether** — Vance, let someone change every one of the six speeds independently by adding any multiple of 28 that keeps it positive. The hands look identical on every twenty-eighth. Even the best of those old pictures gives only $3/28$. What information changes when we look halfway between them?

**Poincaré** — For one hand, adding 28 to its speed sends it halfway across the dial on an odd fifty-sixth. Adding 56 leaves it where it was. So each unresolved hand has just two possible readings on the next dial. Another halving asks for one more binary digit of its speed lift.

**Wheeler** — I can always choose a hand to ruin one new tick. Could I choose six lifts that ruin *all* the finer ticks?

**Tao** — You can through the 448ths. The clock $(172,248,3,403,14,262)$, with edge gcd four, gets at most $19/112$ on that grid, below $4/23$. Its twenty-eighths have exactly the old pictures. On the 896ths you run out of choices. Every lift leaves a tick with all six distances at least $157/896$, which exceeds $4/23$. The denominator stays fixed however large the speeds become.

**Einstein** — That gives me a place to stand. Now I want the motion in that neighborhood. On the original clock the first useful dial is the 224ths; its best tick is $35/224=5/32$. From there look backward: speed 14 last crossed red at $1/7$. Look forward: speed 24 next crosses red at $1/6$. The first is moving away and the second is approaching. Their distances agree when
$$
14(t-1/7)=24(1/6-t).
$$
That picks $t=3/19$. The gaps in the original order $(4,24,3,11,14,10)$ are $(7,4,9,5,4,8)/19$. When all the speeds change we can still read the last and next crossings from the new tick; the two hands that meet the ruler can change too.

## Constructive guarantee and its scope

Fix red at zero. Let six positive integer speeds reduce, in any order, to $(4,24,3,11,14,10)$ modulo 28. For every such tuple there is $1\le j\le448$ with
$$
\min_i\|d_i j/896\|\ge157/896>4/23.
$$
No gcd condition on the lifted edge pair is needed. Global coordinate permutations and individual sign changes preserve distances. Common scaling scales the witness time inversely. The stated bound is sharp **on the fixed 896 grid**. It supplies a lower bound for the unrestricted motion. LR7's $4/23$ sharp result concerns its entire seven-hand class; the scope here is one residue pattern.

**Rule to use on an actual clock.** Start on the twenty-eighths. Insert all midpoints, successively using denominators $56,112,224,448,896$. At the first level with adequate clearance, take a best tick, choosing the smallest positive numerator up to reflection in case of a tie. One can alternatively go directly to denominator 896. Use the following endpoints to improve the time within the region between collisions.

Given a passing tick $s$, set $k_i=\lfloor d_i s\rfloor$. As long as all turn counts stay fixed, hand $i$ clears a proposed distance $r$ exactly on the interval
$$
[(k_i+r)/d_i,\ (k_i+1-r)/d_i].
$$
All intervals meet exactly when every left endpoint is at most every right endpoint. Thus the best clearance in this cell and a corresponding time are
$$
r_* = \min_{i,j}\frac{d_i(k_j+1)-d_j k_i}{d_i+d_j},\qquad
t_* = \frac{k_i+k_j+1}{d_i+d_j}
$$
for any minimizing pair. Including $i=j$ imposes $r\le1/2$. At the minimum the two endpoints agree, every interval contains the common point, and $r_*\ge\min_i\|d_i s\|$. This local optimization uses the actual speeds, with no bound on their sizes. It need not select the global maximum over every cell.

## Exhaustive finite certificate

Write $Q=28\cdot2^k$. A hand whose speed $u$ is $3\bmod28$ is invertible at every such denominator. Multiply all six residues at the final denominator by $3u^{-1}\bmod896$. This unit preserves all original residues modulo 28, takes the anchor to exactly 3, and merely permutes the time numerators. Its reductions are compatible on every coarser grid. Consequently every input is covered by a normalized tuple with the other five speed residues unrestricted in their respective lifts. The program that returns a physical time works on the original speeds directly.

At modulus $Q$ form the set of numerators at which each hand clears the target. Intersect the six sets, using integer comparisons and including equality. A successful parent tuple certifies every lift to $2Q$, by doubling its time numerator. A failing parent has exactly $2^5=32$ possible normalized children, obtained by independently keeping or adding $Q$ to each free speed. The anchor stays fixed. No surviving branch is discarded.

| Denominator | 28 | 56 | 112 | 224 | 448 | 896 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Unresolved normalized tuples for $4/23$ | 1 | 8 | 56 | 16 | 8 | 0 |
| Unresolved normalized tuples for $157/896$ | 1 | 8 | 56 | 16 | 16 | 0 |

The stronger threshold requires only 3,105 row checks including the root. A separately implemented, single-level verification normalizes the anchor to **1** instead. The other five residues then become $19(4,24,11,14,10)\bmod28$, because $19$ inverts 3 modulo 28. The verifier exhausts **all $32^5=33,554,432$ normalized tuples** at denominator 896. Every tuple has a passing tick. Neither computation uses the external classification, the seven-hand extremal list, or a cap on actual speeds.

**Two controls.** At speeds $(1544,276,3,403,462,710)$ the highest clearance on the 896ths is exactly $157/896$. At a best tick, $113/896$, the endpoint formula improves it to $188/865$ at $109/865$, with speeds 462 and 403 limiting. Thus sharpness on the fixed grid need not mean sharpness for the whole motion. Independently, the 448ths obstruction in the dialogue shows that the fifth halving cannot be removed from this particular sequence of dials, even at the weaker target $4/23$.

**Reproduction.** From this session directory run:

```sh
python3 check_lifted_grid.py
python3 check_lifted_grid.py 4 24 3 11 14 10
g++ -O2 -std=c++17 check_lifted_grid_full.cpp -o /tmp/lr-mod28-grid
/tmp/lr-mod28-grid
```

The [short certificate and constructive time finder](check_lifted_grid.py) and the [full fixed-grid verifier](check_lifted_grid_full.cpp) use integer or rational arithmetic throughout.

**OPEN · Resume here.** Can the six base residues themselves predict, before enumerating the lifts, which finitely many refinements suffice? The construction settles LR7's requested pattern; a criterion of that sort could tell us which other handoff patterns admit a similar fixed-grid construction.
