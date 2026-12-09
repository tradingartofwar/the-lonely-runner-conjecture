# One shared core, every positive integer addition

This is a post-test result for a stationary observer and common start. Fix six moving speeds $B=(1,2,3,4,5,7)$, add any positive integer speed $s$ different from those six, and keep the eight-runner threshold $1/8$. Write $M(s)$ for the full-period maximum clearance of zero.

| Added speed | Exact peak | One attaining time |
|---|---|---|
| $6\nmid s$ | $1/6$ | $1/6$ |
| $s=6$ or $s=12$ | $1/8$ | $1/8$ |
| $s=6k$ with $k\ge3$ | $k/(6k+5)$ | $(k+1)/(6k+5)$ |

In particular, 6 and 12 are the only tight additions. The checker had already recorded both as tight controls. This argument covers every larger speed as well.

## Where the peak can occur

By reflection it suffices to consider $0\le t\le1/2$. Intersecting the closed safe arcs $[(j+1/8)/v,(j+7/8)/v]$ gives this short calculation. The first row follows by intersecting the arcs for speeds 1 through 4.

| Speeds included | All surviving intervals in the first half-period |
|---|---|
| $1,2,3,4$ | $[1/8,7/32]$, $[9/32,7/24]$, $[3/8,7/16]$ |
| Also 5 | $[1/8,7/40]$, $[9/32,7/24]$, $\{3/8\}$, $[17/40,7/16]$ |
| Also 7 | $\{1/8\}$, $[9/56,7/40]$, $\{3/8\}$ |

Only the middle interval can give clearance above $1/8$. On that interval the exact core clearance is $7t-1$ up to $t=1/6$, then $1-5t$ thereafter. Indeed, 7 has just completed its first lap and 5 is approaching its first meeting. Their distances cross at $1/6$. The distances for 2, 3 and 4 exceed $1/6$ throughout. The distance for 1 equals $t$, at least the lesser of $7t-1$ and $1-5t$. Thus the unique core maximizer in this half-period is $t_0=1/6$, at height $1/6$.

If $6\nmid s$, speed $s$ is at least $1/6$ away at $t_0$. It leaves this ceiling intact.

## When the newcomer collides at the top

If $s=6k$, the newcomer collides at $t_0$. At time $t_0+x$ its distance is at most $s|x|$. On the positive side of the middle interval the clearance is therefore at most
$\min(sx,1/6-5x)$, bounded by $s/[6(s+5)]$. On the negative side the corresponding bound is $s/[6(s+7)]$. Moving right costs five units of core clearance per unit of time. Moving left costs seven.

For $s\ge18$, the right-hand bound is greater than $1/8$. Set $x=1/[6(s+5)]$. Since $x\le1/138<1/120=7/40-1/6$, the time stays in the middle interval. The newcomer has traveled exactly $sx=s/[6(s+5)]<1/2$ from its meeting. Speed 5 is equally far away. This attains the upper bound, and all other components have ceiling at most $1/8$. Substituting $s=6k$ yields the third row of the formula.

For $s=6,12$ both directional bounds are below $1/8$. The isolated time $1/8$ gives exactly $1/8$ with either addition. This proves the second row and preserves the equality cases.

## Scope and precedent

Kravitz's 2021 paper studies how the peak changes upon adding one fast runner. Lemmas 6.4 and 6.9 treat sufficiently large speeds using old maximizing times, the added speed's residue and the opposing slopes there. The large-speed mechanism above is an instance of that published work. The complete interval calculation here gives the cutoff and the two exceptions for this particular core, with an attaining time in every case. We make no priority claim for the formula. [Kravitz, §6](https://escholarship.org/uc/item/3wx931fh) · [Earlier project tight controls](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/f0c4654db7e51b29e81b794a9ab950a5af4ebe63/notes/TIGHT_CASES_4_8_12.md)
