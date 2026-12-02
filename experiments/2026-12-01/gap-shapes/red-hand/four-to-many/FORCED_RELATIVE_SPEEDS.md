# Recovering a blocking speed from the moments it has to erase

The [previous 17-hand result](SHARED_BACKUP_TIMES.md) isolated eight exceptional lineups that first appear at magnitude 36. Here two of the remaining clock readings determine the final hand's speed up to sign modulo 289. The same argument predicts 37 from a different pair of readings. There is also a five-reading test for two independent finishing speeds and an all-observer result at every odd prime number of hands.

## What two readings force

Write $\|x\|$ for distance to the nearest integer. A relative speed $w$ blocks time $t$ when $\|wt\|<1/N$. If $h,k$ are coprime positive integers with $h<k$ and $h+k\le N$, then, for **every real** $x$,

$$
\|hx\|<1/N\quad\text{and}\quad\|kx\|<1/N
\quad\Longleftrightarrow\quad \|x\|<1/(Nk).
$$

For the forward direction write $hx=m+e$, $kx=n+f$ with $m,n$ integers and $|e|,|f|<1/N$. The integer $km-hn=hf-ke$ has magnitude strictly less than $(h+k)/N\le1$, so it is zero. Coprimality gives $m=h\ell$ and $n=k\ell$ for one integer $\ell$. Hence $|x-\ell|=|f|/k<1/(Nk)$. The reverse implication follows by multiplying by $h$ and $k$. Strict blocking at the endpoints is essential.

Set $x=dw/N^2$ with integral $w,d$, $d$ invertible modulo $N^2$. When $N/2\le k<N$, simultaneous blocking of the ticks $hd,kd$ means that the centered residue of $dw$ is $0$ or $\pm1$. Indeed its magnitude is strictly less than $N/k$, which lies in $(1,2]$. Reflection of either tick preserves every clearance.

## Why 36 appears

Start with twelve opposing magnitudes $1,4,6,7,10,16,19,22,23,25,26,29$. Take one further magnitude from each of $\{14,28\}$, $\{15,30\}$ and $\{17,34\}$. For every one of these eight 15-opponent lineups, the surviving ticks in the first half of the 289-time grid are exactly $24,32,64,112,128$. The second half gives their reflections.

Two readings suffice to identify *every* integral finishing speed $w$ that closes the grid. Ticks 24 and 112 are $3\cdot8$ and $14\cdot8$. Since $3+14=17$, blocking both forces $8w\equiv0,\pm1\pmod{289}$. Since $8\cdot36=288$, this is equivalent to

$$w\equiv0,36,-36\pmod{289}.$$

Conversely, all five ticks are $8$ times an integer from 1 through 16. Each of those three residue classes erases all five. The least positive finishing speed is therefore 36, with no trial of speeds 1 through 35. We obtained the eight retained lineups from the previous classification. This calculation predicts the remaining speed once those hands are fixed.

The divisibility requirement behind one of those readings can be worked out before choosing any lineup. At tick 24, $12\cdot24\equiv-1\pmod{289}$. Its complete blocker list through 35 is $\{12,24\}$, which changes to $\{12,24,36\}$ at 36. Thus 36 is the first new way to block this time while omitting both 12 and 24.

**Actual motion with an arbitrary last speed.** Every nonzero integer $w$ gives this specified red hand a moment. Outside the three residue classes, take a surviving one of the two readings. For $w=\pm36$, take $11/24$. There all fifteen retained opponents are at least $1/12$ away and the added hand is half a turn away. The other exceptional magnitudes are at least 253. Starting at $11/24$, one can move at most $1/(17|w|)$ to bring $w$ to clearance at least $1/17$. The old clearance drops by at most $34/(17|w|)$, since the largest old magnitude is 34. Already for $|w|\ge82$ this leaves at least $1/17$. The motion argument depends on the bound on the retained magnitudes.

**Transfer to a different retained lineup.** Take $2,3,8,10,14,17,18,20,22,23,24,25,26,30,32$. Its only surviving reflected tick pairs are represented by 31 and 47. These equal $9\cdot164$ and $-5\cdot164$ modulo 289. The same rule forces $164w\equiv0,\pm1$ and $164\cdot37\equiv-1$, so precisely $0,\pm37$ can erase both. Here the first positive finishing speed is 37. For the smallest such choice, $1/28$ provides an actual qualifying time off the grid. As a separate transfer check, we started with the three earlier grid-blocking patterns through magnitude 33 and allowed at most two substitutions among their speed classes coprime to 17. That restricted rule produces a pattern at 37 and one at 38. It misses the entire new family at 36. The two-reading criterion identifies a final hand once the right old openings are available. A small change to a previously successful lineup need not produce those openings. [Exact two-reading checks](two_moment_speeds.py)

## How much can two readings determine at any size?

For any $N\ge3$, take the two ticks $1$ and $N-1$ modulo $N^2$. An integer speed can block both exactly when it is $0,\pm1$ modulo $N^2$. This follows from the identity with $h=1,k=N-1$. Whenever the retained hands already clear at both moments, these two readings protect red against every other finishing-speed class. For a million hands this rules out 999,999,999,997 of the $10^{12}$ residue classes as simultaneous blockers, conditional on those two old-safe readings.

Three exceptional classes are the best possible for any two ticks invertible modulo $N^2$. Normalize the first tick to 1 by multiplying speeds by a unit and call the other tick $r$. The $N$ points $0,r,\ldots,(N-1)r$ are distinct modulo $N^2$. Their cyclic gaps average $N$. If all were $N$, every point would be divisible by $N$, impossible for $r$. Some gap is at most $N-1$. Its nonzero index difference $m$ has $1\le|m|\le N-1$ and blocks both ticks. Reflection gives $-m$, and zero always blocks. Adding the third tick $N+1$ to the displayed pair eliminates $\pm1$, leaving only zero. These are exact limits on what these measurements determine. For physical use, the retained hands must leave the chosen moments open.

## Two finishing hands and larger clocks

Keep fourteen relative magnitudes $1,4,6,7,10,14,15,16,17,19,22,23,25,36$. They leave eleven reflected pairs of times open. Consider just the ticks **33, 89, 110, 130 and 140**. If two further hands block all five, at least one blocks three. Among the 144 nonzero speed classes up to sign modulo 289, only 29 can block three. It blocks 110, 130 and 140. Only 26 blocks both 33 and 89. Conversely 26 and 29 together erase all eleven openings. Every four of the eleven admit some competing pair.

Thus for *arbitrary* integer finishing speeds, either one is a multiple of 289, or the only way to close this grid is one speed congruent to $\pm26$ and one to $\pm29$, in either order. All other pairs leave red one of those five times. With the actual magnitudes 26 and 29, red clears off this grid at $11/24$. The checks use the modular inverse at each tick to recover its single-speed blocker list. [Exact pair proof](forced_pair.py)

There is also a general way to design the readings. For even $N\ge4$ and odd $N\ge9$, put $k=\lceil N/2\rceil$. Given an invertible target speed class $a$ modulo $N^2$, take ticks $a^{-1},ka^{-1},(k+1)a^{-1}$. Among nonzero speed classes only $\pm a$ can block two of them. Consequently, if two hands block all three readings, one must have the target speed class. **Five readings force any prescribed pair** of distinct invertible sign classes $a,b$. Use all three readings for $a$, then pick two from the triple for $b$ that $a$ leaves clear. Such a pair exists because $a$ can spoil at most one of $b$'s triple. The first three force one hand to have class $a$. The two remaining readings force the other to have class $b$. Conversely the specified pair closes all five. To use this test on a given old clock the other hands must clear the readings. The included proof gives the even and odd bounds and checks small odd cases where this particular choice fails. [Designed tick proof and exact tests](designed_ticks.py)

There is a second way to recover information about all exceptional lineups through 36 using only selected grid readings. Checking all ticks with at most four candidate blockers reduces the possibilities to 26 lineups, all containing 6, 19, 22 and 25. Two extra ticks, 88 and 140, eliminate every candidate omitting 10 or 26. The 14 remaining lineups close the full grid. In particular, tick 140 helps force speed 26 even though 26 itself cannot block that tick. The five-reading argument explains how the other hand must pay for that constraint. [Finite deductions and limits of sparse ticks](blocker_counts.py)

On the square of an odd prime the same arithmetic also provides a way to count openings shared by many hands. For every odd prime $p$, all $p$ observers have a qualifying grid time if the speeds are distinct modulo $p^2$ and at least $p-1$ are in at most two residue classes modulo $p$. The remaining speed may be in any residue class modulo $p$. Every speed may be changed independently by any multiple of $p^2$. [Counting the openings, all-observer proof and limits](PRIME_SQUARE_OPENINGS.md)

The statements here are for the stated classes of clocks and times. The next research question is when an arbitrary retained clock must supply two or more openings with enough arithmetic structure to apply these tests. The proofs have been checked within the project. Literature priority and external review remain open.
