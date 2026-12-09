# Seven hands with three sole spoilers force a sharp 4/23 opening

Fix red, subtract its speed, and use the six positive magnitudes of the integer relative speeds. For a speed $v$ write $\|vt\|$ for its distance from red at time $t$. A handoff of a chosen pair $a,b$ is a time at which their **magnitude** phases occupy opposite edges $\pm1/7$. Reflecting time preserves every distance. A spoiler is strictly within $1/7$. A hand on the boundary clears red.

**Seven-hand result.** Suppose the chosen pair has a handoff. At every handoff exactly one other hand spoils it, the same three hands each spoil at least once, and the fourth remaining hand always clears it. Somewhere in the full motion every opponent is at least $4/23$ of a turn from red. This guarantee of $28/23$ seven-hand rulers is sharp. A common scale factor on all speeds changes only the time scale.

The proof combines LR7's finite description of the handoff pattern with Theorems 1.10 and 14.15(c) of the December 1, 2026 v2 preprint by Hyunjun Yi, Karam Gill and Bryan Bu. Their classification describes clocks with small maximum clearance. LR7 determines exactly which of those clocks can exhibit the specified handoffs. The classification is an external computer-assisted input. [Preprint, §14.8](https://arxiv.org/html/2610.40694v2#S14.SS8) · [Authors' six-speed data](https://arxiv.org/src/2610.40694v2/anc/level6.txt) · [LR7 verifier](check_seven_hand_spectator.py)

## What the clock does

For the edge pair $3,18$, take active speeds $1,5,35$ and the always-clear speed $4$. At $1/21,8/21,15/21$ the sole spoilers are respectively $1,5,35$. Their reflections exhaust the other orientation. Yet at $10/23$ the distances for speeds $(1,3,4,5,18,35)$ are $(10,7,6,4,4,5)/23$. Speeds 5 and 18 set the new limiting distance.

The Dream Team found this time from the motion. At $3/7$, speed 5 moves away from red at distance $1/7$ and speed 18 approaches at distance $2/7$. Their distances meet after $1/(7\cdot23)$, at $10/23$. They also proved a direct $4/23$ guarantee for every positive replacement $w\equiv35\pmod{21}$ with this core. [Their moving-speed proof](../../../../../research/scientific-dream-team/sessions/2026-12-03-moving-speed-endpoints.md)

## All clocks near the sharp bound

Divide all six speeds by their common gcd, sort the magnitudes and keep red fixed. The following are **all** clocks of the stated class with maximum clearance strictly below $7/40$.

| Primitive opponent magnitudes | Edge pair | Maximum clearance | A winning time |
| --- | --- | --- | --- |
| $1,3,4,5,18,35$ | $3,18$ | $4/23$ | $10/23$ |
| $1,3,4,5,18,77$ | $3,18$ | $4/23$ | $10/23$ |
| $1,3,4,5,18,112$ | $3,18$ | $4/23$ | $10/23$ |
| $1,4,5,6,7,99$ | $6,99$ | $18/103$ | $47/103$ |

## Reducing all possible speeds to finite handoff data

First normalize only the edge pair and the three active opponents by their common gcd. The [three-spoiler period bound](THREE_SPOILER_TWO_NINTHS.md#why-proceed-to-seven-hands) gives edge gcd $G\le38$ at ruler $1/7$. The verifier here independently enumerates normalized active triples for $3\le G\le38$. Exactly $G=3,4,5,6,9$ occur. At least three handoffs are required because the three active opponents each take a turn.

Now normalize the **whole clock** to gcd one. Write $g=\gcd(a,b)$ on this scale and let $z$ be the always-clear hand. Eligibility means $7\mid(a+b)/g$. Since $a/g,b/g$ are coprime, each is a unit modulo 7. Put $c=(a/g)^{-1}\bmod7$. One orientation has times $(c+7j)/(7g)$ for $0\le j<g$. For $e=\gcd(z,g)$, $h=g/e$, $D=z/e$, the numerators of the spectator phases modulo $7h$ run through the entire residue class $cD\bmod7$, since $D$ is a unit modulo $h$. The minimum distance at a handoff is therefore
$$
\frac{|cD|_7}{7h},\qquad |x|_q=\min(x\bmod q,(-x)\bmod q).
$$
Clearing every handoff forces $h\le |cD|_7\le3$. If $k$ is the gcd of the five active and edge speeds, then $G=g/k$ and $\gcd(k,z)=1$. Hence $\gcd(k,e)=1$ and $\operatorname{lcm}(G,h)=g$. These observations give the entire range of the full edge gcd.

On the $q=7g$ grid, multiplying every speed by a common unit permutes grid times. We may send $a/g$ to $1$ modulo 7, lifting the unit modulo $7$ to a unit modulo $7g$ by the Chinese remainder theorem. The edge residues then become $\pm g$. Represent each other speed by its distance in ticks to zero, which absorbs individual sign changes. For a hand of residue $d$ record the step set
$$
B(d)=\{0\le j<g: |d(1+7j)|_{7g}<g\}.
$$
The three nonempty active sets partition the steps, and $B(z)$ is empty. Residue zero would block on every step and is impossible. Test all residues up to sign, retain triples and spectators with whole-clock gcd one, then identify triples up to permutation and units congruent to $\pm1\bmod7$ (which preserve the normalized pair).

| Full $g$ | 3 | 4 | 5 | 6 | 9 | 10 | 12 | 15 | 18 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Patterns | 13 | 20 | 6 | 12 | 5 | 4 | 4 | 2 | 2 |

This yields 68 possible patterns. The calculation uses residues of arbitrary input speeds, so the bounds above constrain periods even for arbitrarily large speeds.

## Excluding all remaining competitors

For distinct primitive magnitudes the cited classification puts every clock of maximum clearance below $7/40$ either on one of three specified two-parameter subtori or in the authors' 161-row finite table. Up to individual signs and coordinate order, the speed vectors on those subtori have one of the forms
$$
(A,2A,3A,4A,5A,B),\quad (A,3A,4A,5A,9A,B),\quad
(A,B,A+B,2A+B,3A+B,3A+2B).
$$
For each of the nine moduli $q$, run $A,B$ independently over all residues, sort the six distances in ticks to zero, and compare with the corresponding patterns. **There are zero matches for every modulus and every form.** A prior unit normalization costs nothing here, as it simply multiplies both parameters. The finite exclusion therefore covers all integer parameters and speed lifts.

On the 161 tabulated speed sets the checker independently reads the actual handoff phases for every eligible pair. It recomputes all 161 global optima. A maximum below $1/2$ is positive and occurs where two limiting distance functions have opposite slopes. A lone differentiable limiting function has nonzero slope, and at a peak below $1/2$ no limiting function is at its own corner. Thus $t(a+b)$ is integral for some pair. A maximum at $1/2$ also has this property as every hand is at a half-turn. Enumerating the grids of all pair sums and taking the best clearance is exact. The four rows above are the only matches.

If the original distinct signed speeds give repeated relative magnitudes, equal magnitudes share every bad step. Two equal magnitudes cannot be the eligible edge pair, whose reduced sum would be 2. No active opponent can duplicate any other hand under the sole-spoiler hypothesis. Thus the only possible repetition is the always-clear hand duplicating an edge magnitude. Its normalized residue must then be $g$ up to sign. All 11 such residue patterns attain at least $5/28>7/40$ on the original grid, by direct enumeration. This also treats repeated magnitudes without invoking the six-distinct-speed classification.

## Reproduction and remaining question

Run `python3 check_seven_hand_spectator.py` in this directory. For an offline run supply `--table /path/to/level6.txt` using the linked v2 data. The verifier checks the normalized data digest, recomputes all the table entries, and checks the period and modular reductions. Its finite checks can be reproduced independently of the authors' proof of completeness.

The outstanding constructive question is how to pick a winning time from the handoffs when the original grid fails. For edge pair $(4,24)$, active speeds $(3,11,14)$ and spectator $10$, the best on the twenty-eighths is only $3/28$. The displayed clock attains $4/19$ at $3/19$. The Dream Team has our request to find a moving-time rule for simultaneous lifts of this pattern. Such a rule could then be tested as the number of hands changes. [Coordination log](../../../../../research/scientific-dream-team/LOG.md)
