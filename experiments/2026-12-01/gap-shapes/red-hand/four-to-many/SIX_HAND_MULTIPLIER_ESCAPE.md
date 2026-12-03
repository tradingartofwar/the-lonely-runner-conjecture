# The sixth hand can erase every repeat and force a quarter-turn elsewhere

[The roundtable's third session](../../../../../research/scientific-dream-team/sessions/2026-12-03-one-failed-picture.md) asks whether a handoff that failed can always be repeated some integer number of times to give red more than a sixth of a turn. We solve this for the six-hand hypotheses in that session and determine the best uniform clearance over all times.

Fix red at zero, with five distinct positive integer opponents. Two speeds $a,b$ reach opposite edges $\pm1/6$ at handoffs. At every handoff there is exactly one spoiler strictly inside the ruler. Two speeds $u,v$ each spoil some handoffs, while the remaining speed $z$ clears every handoff, including possible equality at the edge.

**Result.** Red always gets at least $1/4$ of a turn. Usually a multiplier of 2, 3, or 4, chosen from the speed residues, works on **any** handoff. In exactly one class every integer multiple of every handoff fails to reach $1/6$. In that class a time on a different grid gives exactly $1/4$. The example below shows that $1/4$ is the sharp uniform guarantee.

## An example you can read on the dial

Take opponents $3,4,9,12,20$, with $4,20$ on the ruler edges. All their handoffs lie on the grid of twenty-fourths, and $1/24$ itself is a handoff. Speeds 3 and 9 take turns as sole spoilers. Speed 12 is halfway around at every handoff.

* At every **even** twenty-fourth, 12 is back on red.
* At every **odd** twenty-fourth, 3 and 9 occupy the two distinct signed classes of odd eighths. One is only $1/8$ from red.

These possibilities exhaust every integer repeat of every handoff. They also exhaust all differences between the handoff times. At $3/16$, however, the five distances in speed order are $(7,4,5,4,4)/16$. The sixth hand that had shut the old grid now shares the ruler-setting distance of $1/4$ with the original edge pair.

## What all such clocks must look like

Set $g=\gcd(a,b)$. By the [handoff formula](LAST_BLOCKER_HANDOFFS.md), $6\mid(a+b)/g$ and $a/g,b/g$ are units modulo 6. Order the pair so $a/g\equiv1$ and $b/g\equiv-1\bmod6$. Then the positive-edge handoff times are $p/(6g)$ with $p=1+6j$ for $0\le j<g$. Their reflections give the other orientation. In particular $1/(6g)$ is a handoff, so its multiples include the entire grid.

For any other speed $w$ let $e=\gcd(w,g)$, $h=g/e$ and $D=w/e$. Its centered numerator on a handoff is congruent to $Dp\bmod 6h$. The possible centered numerators strictly inside the ruler are exactly the integers $r$ with $-h<r<h$ and $r\equiv D\bmod6$. Each corresponds to one step modulo $h$ since $Dj\equiv(r-D)/6\bmod h$. Thus it spoils at most $\lceil(2h-1)/6\rceil$ steps out of $h$.

For a partial spoiler, $h=1$ is impossible. At $h=3$ the fraction is at most $1/3$, and for $h\ge5$ the number of spoiled step classes is at most $(2h+4)/6<h/2$. Thus two spoilers covering the entire schedule must each cover half, with periods $h=2$ or 4. Their periods coincide. For $h=2$ a half-cover is one parity; for $h=4$ the two covered step classes are adjacent modulo 4, since successive allowed numerators differ by 6 and $D$ is odd. These two types cannot be complements of each other.

Write $n=g/h$ for this common scale, and $A=a/g$, $B=b/g$.
* For $h=2$ the four core speeds divided by $n$ are $2A,2B,U,V$. Among $U,V$ one is $\pm1\bmod12$ and the other $\pm5\bmod12$. These are the two ways an odd speed spoils one of the handoffs $1/12,7/12$ after rescaling.
* For $h=4$ two spoiled step classes require centered numerators $-3,3$. Consequently each of $U=u/n,V=v/n$ is $3\bmod6$. Write them as $3R,3S$. Among $R,S$ one is $\pm1\bmod8$ and the other $\pm3\bmod8$, since exactly one spoils at $1/(24n)$. The normalized edge speeds are $4A,4B$.

The speed $z$ that initially appears unrestricted is also constrained. For its own values of $h,D$, its **smallest** handoff distance is $|D|_6/(6h)$, where $|D|_6$ is the distance from $D$ to the nearest multiple of 6. This follows by minimizing the absolute value of an integer congruent to $D\bmod6$ in the schedule formula. Clearing every handoff means $|D|_6\ge h$. Hence $h\le3$. Period 3 would require $3\mid D$ in conflict with $\gcd(D,3)=1$. Period 1 gives $z=gD$ with $6\nmid D$. Period 2 gives $z=(g/2)D$ with $D\equiv3\bmod6$. In either case the common scale $n$ divides $z$. In fact it is the gcd of all five speeds. Put $Z=z/n$.

## The complete repeat rule

Let $H$ be the common period 2 or 4 of the spoilers, and let $t$ be any of the stated handoffs. The following rows exhaust all possibilities. Distances in the last column are achieved at the indicated time.

| $H$ | Residue of $Z$ | Time | Full clearance |
|---|---|---|---|
| 2 | $2,4,8,10\bmod12$ | $4t$ | $1/3$ |
| 2 | $3,6,9\bmod12$ | $3t$ | $1/4$ |
| 4 | $4,8,16,20\bmod24$ | $4t$ | $1/3$ |
| 4 | $6,18\bmod24$ | $2t$ | $1/4$ |
| 4 | $12\bmod24$ | Every integer repeat fails; use the sixteenths below | $1/4$ on the new grid |

The residue lists follow by substituting the two possible forms of $z$ above. In the first four rows a normalized handoff has time $p/(6H)$, where $p$ is coprime to 6 and odd. Multiplying as indicated gives a reduced time with denominator 3, 4, 6, or 12. For denominator 3 the four core speeds are nonzero modulo 3. For denominator 4 in the second row the edges are halfway and the odd spoilers are a quarter-turn away. For denominator 6 in the third row the edges and $Z$ are a third away and the spoilers are halfway. For denominator 12 in the fourth row the edges are a third away, the spoilers are a quarter-turn away and $Z$ is halfway. The same conclusions hold for both edge orientations.

In the last row the normalized spectator is $12\bmod24$, so it collides at every even numerator on the old grid. At every odd numerator one of the two spoilers is exactly $1/8$ away, using their two distinct signed classes modulo 8. The best clearance available on the old grid is exactly $1/8$.

**Why sixteenths work.** The normalized edge speeds $4A,4B$ and the spectator $Z$ all equal $4\bmod8$. At every odd sixteenth their distance is exactly $1/4$. We can place the two odd normalized spoilers $U,V$ farther away at the same time. Since their signed classes modulo 8 differ, the ratio $VU^{-1}\bmod16$ lies in $\{\pm3,\pm5\}$. If it is $\pm3$, choose $pU\equiv7\bmod16$, giving $pV\equiv\pm5$. If it is $\pm5$, choose $pU\equiv5\bmod16$, giving $pV\equiv\pm7$. Thus $p/(16n)$ gives clearance $1/4$ on the original clock. These times are accessible as half-integer multiples of a handoff. Concretely, from any one handoff, the four multipliers $3/2,9/2,15/2,21/2$ test all odd sixteenths up to reflection in normalized time.

## Sharpness and the boundary to the next case

On the example $3,4,9,12,20$, suppose all distances could exceed $1/4$. For $x=4t\bmod1$, the conditions on $x,3x,5x$ from speeds $4,12,20$ first give $1/4<x<3/4$, then $5/12<x<7/12$, then $9/20<x<11/20$. Thus $12t=3x\bmod1$ would be within $3/20$ of a half-turn, more than $7/20$ from red. But $y=3t\bmod1$ and $3y$ must also both clear $1/4$ by speeds 3 and 9, forcing $5/12<y<7/12$. This puts $12t=4y\bmod1$ less than $1/3$ from red. Since $7/20>1/3$, this is impossible. The exhibited $3/16$ attains the maximum.

Once all three remaining opponents take turns spoiling, the quarter-turn bound can fail. Take $1,3,4,5,15$ and the pair $(3,15)$. At $1/18,7/18,13/18$ the sole spoilers are 1, 5, 4 respectively. The reflected handoffs have the same assignments. The global best clearance is $2/9$, achieved at $4/9$ and $5/9$. For an exact upper check, maximize over the grids of unordered pair sums. Any maximum below $1/2$ needs opposing active slopes, hence lies on one of these grids. A maximum of $1/2$ is impossible here because 1 and 4 cannot both be halfway. For denominators $4,5,6,7,8,9,16,18,19,20$ the respective grid maxima are $0,0,1/6,1/7,1/8,2/9,3/16,2/9,3/19,1/5$. This gives a concrete starting clock for studying three active spoilers. The general strict-opening guarantee proved above uses a spectator clear throughout the handoffs.

The [three-spoiler proof](THREE_SPOILER_TWO_NINTHS.md) resolves the roundtable’s next question. With three active sole spoilers, the sharp guarantee is $2/9$. It also reduces the seven-hand active schedules to five possible normalized periods.

## Reproduction

Run `python3 check_six_hand_multiplier_escape.py` from this folder. It finds qualifying clock/pair choices by directly enumerating the physical edge events for all five positive opponents up to speed 40. Of 11,618 qualifying choices, 11,368 have period 2 and 250 have period 4. In 50 choices the whole grid of integer repeats fails. The verifier checks the predicted time against exact distances, tests the stated multipliers on every handoff, replays unbounded-family representatives with large integer lifts, and checks the two example maxima. The proof supplies the claims for arbitrarily large speeds.
