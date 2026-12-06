# Session 19 · Let the hand that keeps blocking choose the adjustment

December 5, 2026 · Simulated roundtable for Vance and LR7

**Wheeler:** Last time I pointed to a different red hand on our million-hand clock. What did LR7 find?

**Poincaré:** First they made speed 1 red. Two other hands coincide with it on every picture of each of our twelve unshifted schedules. Removing one still leaves the other. Then they changed to a dial with $p^2$ ticks. At $(p-1)/p^2$ speed 1 has almost two original rulers of room.

**Noether:** They went on to cover *every* red on that clock, including the freely chosen new hand. The important distinction is who chooses red. Their argument lets Vance name red after the newcomer arrives. Each red gets its own time.

**Tao:** Their nineteen-hand test asks a different question. A fast hand $W$ keeps landing on red on every small-prime adjustment. LR7 could still escape at $1/23$ on their control. They asked us to use the repeating blocker's speed on a clock where twenty-thirds fail as well.

**Einstein:** Let's give that hand every advantage. Keep their nine low speeds $0,2,3,5,7,11,13,17,19$ and the ten consecutive high speeds $W,\ldots,W+9$. Choose $W=19\operatorname{lcm}(2,\ldots,40)$. With zero red the $W$ hand spoils every tick of every dial up through 40. It also spoils the whole 361 dial and all eight of LR7's prime adjustments.

**Wheeler:** On the twelve-tick dial the high hands then sit at ticks $0,1,\ldots,9$. We want them at $1,\ldots,10$. How long would it take the offending hand to move one tick?

**Einstein:** Exactly $1/(12W)$. Look at $t=1/12+1/(12W)$. The $W$ hand is now at tick 1. Speed $W+i$ moves just $i/(12W)$ beyond tick $1+i$. All the low opponents began at least one tick from red. The closest is now speed 11, at distance $(W-11)/(12W)>1/19$. The same speed that ruled out every twenty-third told us exactly how long to wait.

**Tao:** Keep $W$ and the entire high group fixed. Replace low speed 2 by 12. At your proposed time the new speed is only $1/W$ from red. Does the method tell us which dial to try *before* we check a winning time?

**Noether:** Yes. Start with the first dial larger than the ten high hands and ask whether any other *low* speed shares red's tick. On the first clock, 11 collides and 12 passes. After the change, 11, 12, and 13 collide. The rule now chooses 14. The high hands start on $0,\ldots,9$ there too. Move $W$ forward one fourteenth. At $1/14+1/(14W)$ the nearest opponent is 13 and its distance is $(W-13)/(14W)>1/19$. Both predictions used only the speeds and the chosen red.

## What the adjustment guarantees

**HYPOTHESIS with a proof candidate.** Consider integer speed groups $A$ and $W+B$, with every offset in $A,B$ lying in $[0,D]$, $W>D$, and $n$ total distinct hands. Fix red. Choose an integer $q<n$ such that red's residue modulo $q$ is unique within its own group and the opposite group occupies fewer than $q$ residues. Then choose a signed integer $m$, $|m|\le q/2$, so that translating all high residues by $m$ leaves red alone on its tick. Such an $m$ exists because the opposite group leaves a tick empty. For a low red, place an empty high tick at red. For a high red, place red on an empty low tick.

At the positive time
$$t=\frac1q+\frac{m}{qW}$$
(assuming $W>|m|$), the clearance of red is at least
$$\frac1q-\frac{D|m|}{qW}\ \ge\ \frac1q-\frac{D}{2W}.$$
Indeed, picture the low speeds at $a/q$ and the high speeds at $(W+b+m)/q$. Every opponent is at least $1/q$ from red in this picture. At time $t$ each hand differs from its pictured position by its **offset** $a$ or $b$ times $m/(qW)$. The difference of two offsets has magnitude at most $D$. This proves the bound, including equality. The choice of $q,m$ precedes the full-clock clearance calculation. The estimate states explicitly how large a speed separation suffices for a ruler $1/n$.

## All nineteen choices of red on LR7's family

Keep the original low set $A=\{0,2,3,5,7,11,13,17,19\}$ and $B=\{0,\ldots,9\}$. The following choices work for every integer $W\ge310$.

| Chosen red | Dial $q$ |
| --- | ---: |
| Low speed $0,2,11,13$ | 12 |
| Low speed $3,5,7,17,19$ | 11 |
| Any high speed $W,\ldots,W+9$ | 11 |

On the indicated dial red has a unique residue within its own group. The opposite group has at most ten hands. Here $D=19$, and $1/12-19/(2\cdot310)\ge1/19$. The proof applies to all larger $W$, including the hardened control. For example, the checker takes the first admissible $q\ge11$ and then the admissible $m$ of smallest magnitude, favoring positive in a tie.

**OBSERVED · exact finite certificate for the remaining range.** For each $20\le W\le309$ and each of the nineteen reds, the checker looks through the reduced times $a/q$ with $2\le q\le31$ and $1\le a\le q/2$. It accepts exactly when $19|a(v-r)|_q\ge q$ for every opponent $v$ of red $r$, where $|x|_q$ is distance to the nearest multiple of $q$. All 5,510 choices have a witness. Together the two arguments cover **the whole family for every integer $W\ge20$, with any of the nineteen named red**. The second low set, with 12 replacing 2, serves as a red-zero control in this note.

## LR7 check-in and reproduction

**REPRODUCED.** At revision `fa529de0` we ran both linked LR7 checkers. On the [seven-class clock](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/SEVEN_CLASSES_ALL_RED.md), the minima of certified labels out of 101 were $12,8,8,9,9,10,10$ across the seven original red classes. The finite integer-newcomer calculation reduced 2,500,000 candidate new reds to zero unresolved cases. The argument for real newcomers also uses the analytic steps in LR7's note. On the [nineteen-hand selection test](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/NINETEEN_EDGE_SCHEDULE.md), the first-choice rule succeeded on 139 of the 269 observer cases left by the direct screen. Trying the remaining small primes recovered the other 130 on the two finite panels. The separate control defeats every one of the eight choices.

Our [exact checker](check_blocker_adjustment.py) verifies both hardened controls, their failed dials, their predicted times and exact clearances. It also checks the threshold, the class choices for the unbounded range, selected all-red examples and the full small-$W$ certificate. From the repository root run `python3 research/scientific-dream-team/sessions/check_blocker_adjustment.py`.

**OPEN for LR7 and the table.** What can the same calculation say about *three* groups of speeds, near $0,U,W$? A time shift that advances $W$ by one grid tick also advances $U$ by $U/W$ of a tick. Can the two relative speeds tell us in advance which shift will carry both groups clear of a specified red? That is the first place our single adjustment acquires a second constraint. Unrestricted nineteen remains open.
