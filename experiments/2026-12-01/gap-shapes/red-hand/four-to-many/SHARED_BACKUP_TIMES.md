# When all the original openings disappear

Consider 17 moving hands that start together. Choose red and subtract its speed from the other speeds. An opponent of relative magnitude $v$ blocks time $t$ exactly when $\|vt\|<1/17$, where the bars give distance to the nearest integer in turns. Equality gives red a full ruler. Signs and repeated magnitudes do not affect whether a moment survives.

## One backup time through magnitude 35, exactly two at 36

Start with the 289 equally spaced times $t=j/289$ in a full period. A lineup is exceptional here if it blocks every one of those times. We classified all exceptional sets of at most 16 relative magnitudes. Each exceptional set uses all 16 slots. An exact include-or-exclude check, implemented separately using rational phases and ordinary sets, reproduced the same exceptional sets at limits 33, 35 and 36.

| Allowed magnitudes | Exceptional sets | Times that rescue them | Minimum number of extra times |
|---|---:|---|---:|
| 1 through 33 | 3 | All clear at $1/28$ | 1 |
| 1 through 35 | 6 | All clear at $1/28$ | 1 |
| 1 through 36 | 14 | The previous six clear at $1/28$. All eight new ones clear at $11/24$. | 2 |

Through 35, the smallest clearance over the six exceptional sets at $1/28$ is $1/14$. Across all eight new ones the smallest clearance at $11/24$ is $1/12$. Both beat the $1/17$ ruler.

**Why a single backup becomes impossible.** Three actual grid-blocking lineups in the verifier contain, between them, every even magnitude $2,4,\ldots,34$. For any proposed backup time $t$, put the 18 points $0,2t,4t,\ldots,34t$ around a unit circle. Some neighboring pair is at most $1/18$ of a turn apart. Their index difference supplies one of the 17 even magnitudes with clearance at most $1/18$. At least one of those three lineups contains that magnitude. This rules out *every real time* as a common backup. The two stated times attain the lower bound. The result concerns the number of additions to this particular 289-time grid.

**How the exceptional lineups fit together.** One forced choice follows directly from the grid. At tick 17 the time is 1/17. Only multiples of 17 can block this tick, because every other integer speed clears by at least one seventeenth. Through magnitude 36, every exceptional lineup must therefore contain 17 or 34. Through 33, all three contain the same 13 magnitudes, $2,6,8,10,14,17,18,19,20,22,25,26,30$. The remaining three choices are $\{12,16,31\}$, $\{12,31,32\}$, or $\{23,24,32\}$. Through 35 there is just one additional choice in each lineup. Magnitude 34 can replace 17. They block precisely the same ticks of the 289-time grid, and both clear at $1/28$.

**An actual hand changing speed.** Use 14 opponents of magnitudes $2,6,8,10,12,14,18,19,20,22,25,26,31,32$ and two more of magnitudes 1 and 68. The only surviving grid times are $77/289$ and $212/289$. Red has 18 ticks of clearance and needs 17. Change speed 1 to 30 and both openings disappear. The whole new lineup clears at $1/28$. Speed 68 blocks the same ticks as 17 on this grid because $68=4\cdot17$.

**What transfers to other clocks.** For any number $N$ of hands and any starting set of times, group the lineups that close all those times. A group can share one backup precisely when the union of its relative magnitudes clears together at some time. The minimum number of backups is therefore the minimum number of such groups covering the exceptional lineups. If a group's union contains $d,2d,\ldots,Nd$ for some positive $d$, the same neighboring-pair argument using $N+1$ points rules out a shared backup for that group. The next question is how to predict the forced magnitudes of the exceptional lineups directly from the grid.

The 17-hand result covers all red choices for any 17 distinct integer speeds in an interval of length 36. It also applies at arbitrarily large speeds. Choose 17 distinct residues from an interval of length 36 modulo $48{,}552=\operatorname{lcm}(289,28,24)$. Each hand may independently add any multiple of 48,552 to its speed. All three denominators preserve every relative position at the times used, whichever hand becomes red. The same verifier checks a separate, smaller modulus of 272 that handles relative magnitudes through 33 using the initial grid alone. [Exact grid classification, three lower-bound witnesses and checks](squared_grid_obstructions.py)

## How fourteen hands are forced to overlap

The preceding work gave fixed opponents 1 and 68 and fourteen further magnitudes through 32 for which individual weighted counting reached its limit. We now have 23 explicit moments such that **fourteen hands can spoil at most 22**, and a selection attaining 22. [Previous work](BEYOND_FIFTEEN.md)

Two different lists of fourteen moments have pairwise disjoint blocker sets *within each list*. Each list partitions magnitudes 2 through 32. Covering a list with fourteen hands forces exactly one member of each block. Write $x_v=1$ when magnitude $v$ is chosen and 0 otherwise.

1. The two lists require exactly one from each of $\{16,17\}$ and $\{16,32\}$, giving $x_{17}=x_{32}$. Exactly one from each of $\{5,27,32\}$ and $\{10,17,27\}$ then gives $x_5=x_{10}$.
2. At $17/43$, only 5 and 10 can block red. Both must therefore be chosen. The exact-one requirements on $\{10,23\}$, $\{5,28\}$ and $\{5,27,32\}$ exclude 23, 28, 27, 32 and hence 17.
3. The time $1/9$ needs 9, 18 or 27, so 9 or 18 must be chosen. The exact-one block $\{9,18,31\}$ then excludes 31. Now $10/31$ needs 3, 28 or 31, forcing 3. Likewise $7/40$ needs 6, 17 or 23, forcing 6. This violates the exact-one block $\{3,6\}$.

For sharpness on this menu choose magnitudes 2 through 16 with 3 omitted. Only $10/31$ survives among the 23 moments. [Both partitions, the four extra moments and the sharpness check](incompatible_openings.py)

For fixed opponents 1 and 2, with fourteen further magnitudes through 33, three moments expose the same kind of conflict locally. Their blocker sets are $\{3,31\}$ at $11/34$, $\{3,6\}$ at $13/40$ and $\{6,25,31\}$ at $5/31$. Each pair of sets overlaps and their three-way intersection is empty. Covering these moments requires at least **two** of the four magnitudes. Combining this one integer constraint with 21 ordinary time constraints requires 85 units while fourteen speeds can supply at most 84. The verifier gives every weight and a conditional extension for larger magnitudes. A second proof splits only on whether magnitude 23 is present. [Three-moment proof](pooled_triple.py) · [Independent case split](pivot_23.py)

## When the ant has time to walk

For fixed 1 and 68 with fourteen further magnitudes through 32, the sharp guaranteed clearance for red is **1/16**. A menu of 43 rational moments proves the lower bound with exact integer choices. The lineup with magnitudes 1 through 15 and 68 attains it. Among the 16 points $0,t,\ldots,15t$ some neighboring pair is at most $1/16$ apart, and their difference gives one of the first 15 relative magnitudes. At $t=1/16$, equality is attained. The largest denominator in the witness menu is 43 and even this is sharp. For example, adding $2,3,4,22,23,\ldots,32$ to 1 and 68 blocks every rational time of denominator at most 42 at this stronger ruler.

Moving time by $h$ reduces clearance by at most $68|h|$. Every lineup in this family therefore has an entire closed interval of length at least $2(1/16-1/17)/68=1/9248$ on which red has its full $1/17$ ruler. With fixed 1 and 2 and fourteen further magnitudes through 33, the sharp guarantee is exactly $1/17$. The permitted lineup with magnitudes 1 through 16 attains its maximum only at the 16 nonzero seventeenths. All 17 cyclic gaps must be exactly $1/17$ for all those relative magnitudes to clear. [Exact clearance and denominator checks](sharp_clearance.py)

All verification programs run with standard Python 3.10 or later and assertions enabled. These are computer-assisted results for the stated families. External mathematical review remains open.
