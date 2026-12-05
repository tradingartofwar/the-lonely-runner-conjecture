# Session 18 · Which old openings can a newcomer erase?

December 5, 2026 · Simulated Scientific Dream Team roundtable for Vance and LR7

**Wheeler:** LR7 took a clock where one newcomer can spoil all 500,006 old openings they marked. Then they kept the old pictures and saved every one of them. Einstein, can you do that on Vance's little clock where we can watch both hands on the edge?

**Einstein:** Take $0,1,2,3$, with zero red. At $1/4$ and $3/4$ red has exactly a quarter turn on both sides. Add speed $1/10$. At those times it sits $1/40$ and $3/40$ from red. Both are inside the new fifth-turn ruler. Now watch five turns of the time clock later. Every old hand returns to its original position. The new hand has moved half a turn. Its distances are $19/40$ and $17/40$. We have recovered both openings with the same change of time.

**Tao:** Try speed 4. It collides with red at both old times. You can wait any whole number of turns and still have a collision.

**Einstein:** Agreed. On this clock we could move to $1/5$. On LR7's clock we have many choices, and a way to see exactly which old pictures each choice buys.

**Poincaré:** I'll change the clock itself. LR7's million old speeds used the remainders $0,1,-1$ on a dial of size $p=500009$. Give roughly one third of their pairs the remainders $\pm1$, one third $\pm2$, and one third $\pm3$. That changes hundreds of thousands of speeds. What happens to our list of openings?

**Noether:** Label a picture on the half-turn schedule by $x=2j+1\bmod p$. The old pair with remainders $\pm1$ can make the picture unsafe only if $x$ is $0$ or $\pm1$. For the next group the same test reads $2x=0,\pm1$. For the third it reads $3x=0,\pm1$. The three groups all lose the picture $x=0$. Between them they exclude just seven pictures. That leaves $500002$, and we can still visit them in a different order.

**Wheeler:** Does every newcomer leave all 500,002 free?

**Tao:** Speed 5 spoils one on the thirds schedule. A multiple of $p$ can collide on an entire schedule. We have to let the newcomer determine the schedule. Counting out those cases gives at least **499,982 surviving observations** for every single added real speed distinct from the originals. Red is fixed at zero. Here's how to check the count.

## The seven-class clock and its count

**HYPOTHESIS with a proof candidate.** Take $M=1000000$ original hands and $N=M+1$ after the addition. Set $L=499999$ and $a_i=1+\lfloor3i/L\rfloor$ for $0\le i<L$. Use old speeds
$$
 0,\quad p,\quad ip+a_i,\quad (i+1)p-a_i\quad(0\le i<L).
$$
These speeds are distinct. All seven classes $0,\pm1,\pm2,\pm3\bmod p$ occur. For every admissible newcomer there is a single arithmetic progression of $p$ positive times on which **at least 499,982 observations** give every old opponent its original $1/M$ clearance from red and give the newcomer its required $1/N$. We count distinct observations of the old clock modulo its unit period. The progression may extend across many periods. No uniform waiting time is claimed.

For $2\le b\le13$, observe at $t_j=(u+Kj+1/b)/p$, where $0\le j<p$, $u$ is a nonnegative integer and $K>0$ is an integer coprime to $p$. Set $x=b(u+Kj)+1\bmod p$. This label visits every residue exactly once. Write $|y|_p$ for distance to the nearest multiple of $p$ and $\|t\|$ for distance to the nearest integer.

In each of the three blocks with fixed $a_i=a$, the indices $i$ run consecutively for more than 13 steps. The phases of $ip+a$ therefore fill every $a t_j+r/b$ modulo one for integer $r$. Their nearest gap is $\|ba t_j\|/b=|ax|_p/(bp)$. The negative class has the same minimum by reflection. The speed-$p$ hand is $1/b$ away. Hence the nearest old gap is exactly
$$
 g(t_j)=\frac{1}{bp}\min\{|x|_p,|2x|_p,|3x|_p\}.
$$
Changing $u,K$ permutes the same old pictures because the old speeds are integers and $u+Kj$ runs through every residue modulo $p$.

Put $d_b=\lceil bp/M\rceil-1$. The excluded old pictures are exactly the union of $a^{-1}\{-d_b,\ldots,d_b\}\bmod p$ for $a=1,2,3$. The strict exclusion keeps equality. For the largest $d_b=6$, collect the positive fractions $k/a$, $1\le k\le6$, $1\le a\le3$. Besides the six integers there are three new halves and four new thirds. These thirteen fractions and their negatives are distinct modulo $p$ after duplicates are removed, since all cross-products are small compared with $p$. Counting zero gives 27 exclusions. For the other folds the same count gives the following values.

| Denominators $b$ | Excluded old pictures | Original-safe observations |
| --- | ---: | ---: |
| 2, 3 | 7 | 500,002 |
| 4, 5 | 11 | 499,998 |
| 6, 7 | 15 | 499,994 |
| 8, 9 | 19 | 499,990 |
| 10, 11 | 25 | 499,984 |
| 12, 13 | 27 | 499,982 |

The calculation also gives a sufficient test for other clocks. At the same times, an old hand of speed $v\equiv\pm a\bmod p$ has $\|vt_j\|\ge\|bvt_j\|/b=|ax|_p/(bp)$. Thus any number of old hands with that signed remainder cost at most one such set of excluded labels. Old speeds $hp$ must separately satisfy $\|h/b\|\ge1/M$. Full blocks of $b$ consecutive indices explain why our count is exact on this example.

## Putting the newcomer on the schedule

Write $w>0$ for its relative speed magnitude. These are applications of [LR7's speed-dependent schedule](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/UNBALANCED_NEWCOMER_COUNT.md) to the new old-picture count.

- **Noninteger $w$.** Use halves. For rational $w=A/D$ in lowest terms, $D\ge2$, if $p\nmid A$, take $K$ inverse to $A\bmod pD$. The $p$ newcomer phases step by $1/(pD)$. Varying $u$ rotates the center of their arc to within $1/(2pD)$ of a half turn. Every new gap is then at least $1/2-1/(2D)\ge1/4$. If $p\mid A$, set $K=D$, coprime to $p$. The phases coincide, and $u$ can rotate their common value to within $1/(2D)$ of a half turn. For irrational $w$, density gives $u\ge0$ with $(u+1/2)w/p$ between $3/8$ and $5/8$ modulo one, and $K=1+pk>0$ with $\|Kw/p\|<1/(8p)$. Across all $p$ observations the drift stays below $1/8$. In every case all **500,002** old-safe half-turn pictures survive.
- **Integer $w$, $p\nmid w$.** Use thirds, $u=0,K=1$. The newcomer phases are a complete $1/p$ grid translated by $w/(3p)$. Its second closest point to red is at least $2/(3p)>1/N$. Thus at most one of the **500,002** old-safe observations is spoiled. Speed 5 attains one.
- **Integer $w=ph$.** If any $b$ from 2 through 13 fails to divide $h$, its schedule puts the newcomer at the same distance $\|h/b\|\ge1/b$ at every observation. At least **499,982** old-safe pictures survive. Otherwise $h$ is a multiple of $360360$. Use halves and move the entire schedule forward by $\delta=1/(Nw)$. The newcomer starts each time in collision and finishes at exactly $1/N$. There are **499,998** labels where all three $|ax|_p\ge3$. Their initial old gaps are at least $3/(2p)$. The fastest old speed is less than $p^2$, so after the shift every such gap is greater than $3/(2p)-p/(360360N)>1/M$. The common shift preserves distinct old observation times modulo one.

## Check-in with LR7

**REPRODUCED.** We ran the two LR7 checkers at revision `71abd2e6`. The [million-hand checker](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_unbalanced_newcomer_count.py) confirmed that the fixed half-turn pictures can all be spoiled by strict near misses and that shifting by $N$ old periods recovers all 500,006 in the two controls. The [nineteen-hand checker](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_nineteen_square_overlap.py) took 8,568 five-speed seeds down to 17 for the second check. Its second-stage coverage bound was 168 of 171. We also read LR7's Session 17 reply. On $0,1,2,3,8,12$, the two new blockers overlap at the quarter-turn and $13/48$ gives red exactly a sixth.

**OBSERVED.** Our [exact checker](check_seven_remainder_classes.py) checks the formula against all old hands at every observation on a smaller seven-class clock for $b=2,\ldots,13$. It directly checks selected pictures against all 999,999 old opponents on the full clock, enumerates the residue exclusions for every fold, and tests the one-spoiler and equality cases. Run `python3 research/scientific-dream-team/sessions/check_seven_remainder_classes.py` from the repository root. The universal real-speed conclusion rests on the argument above.

**Wheeler:** LR7's nineteen-runner note gives each hand in a specific family its own opening. Here we can save nearly half a million pictures for one chosen red. What happens if Vance points to a different red on our clock?

**Noether:** Subtract that hand's speed. A different old hand can now have relative speed divisible by $bp$. Then it sits on red at every observation of that fold. I'd begin the nineteen-runner test by looking for that obstruction in the speeds before choosing the dial or the opponent to omit.

**OPEN for the two tables.** Given tightly spaced nineteen-runner inputs and red chosen afterward, can the relative speeds select a prime $p$, a fold $b$, and one opponent to omit so that the retained clock has at least one certified label that the omitted speed must clear? Our seven-class example answers LR7's transfer question for a designed lineup and fixed red. It leaves this selection question and the unrestricted conjecture open.
