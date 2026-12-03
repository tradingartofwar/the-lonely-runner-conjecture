# Five hands: the difference of two spoiled snapshots

The [Dream Team's first session](../../../../../research/scientific-dream-team/sessions/2026-12-03-two-spoiled-snapshots.md) proposed subtracting snapshots in which a specified pair exchanges ruler edges. [Session 2](../../../../../research/scientific-dream-team/sessions/2026-12-03-predicting-the-sevenths.md) asked whether that rule and the spoilers' prime grids could both fail. Under the sessions' sole-spoiler assumptions, the answer is **no**. The identity of the hand doing the spoiling tells us which snapshots to subtract.

**Theorem.** Fix red at zero and four distinct positive integer opponent speeds. Fix a pair $a,b$ which can reach opposite edges of red's $1/5$ ruler. Suppose that every handoff of this pair has exactly one of the other two hands strictly inside the ruler, and that each of those two hands spoils some handoff. Take two handoffs with the edge orientations reversed. At their time difference (modulo one):

| Who spoiled the two snapshots? | Clearance at the difference time |
|---|---|
| Different hands | Exactly $3/10$. The edge hands are each $2/5$ away and the spoilers are $3/10$ and $1/2$ away. |
| The same hand | Zero. One of the two spoilers collides with red. |

Both choices of spoiler occur in each orientation by reflection, so a different-spoiler pair of snapshots always exists. This proves a strict opening of one and a half rulers for the specified red hand. The result does not require either prime grid to work and does not address clocks without the stated handoffs.

## Why only an alternating assignment can occur

Write $g=\gcd(a,b)$. The [pair-schedule formula](LAST_BLOCKER_HANDOFFS.md) says $5\mid(a+b)/g$ and gives the times in one orientation:
$$
 t_j=\frac{c+5j}{5g},\qquad c=(a/g)^{-1}\pmod5,\quad 0\le j<g .
$$
The reversed orientation consists of the negatives of these times. Reflection preserves every distance and every spoiler label.

For each spoiler $w$, let $e=\gcd(w,g)$, $h=g/e$, and $D=w/e$. The phase is $D(c+5j)/(5h)$ modulo one, with $\gcd(D,h)=1$ (the displayed denominator need not itself be reduced). Its bad steps are in one-to-one correspondence, modulo $h$, with the integers
$$
 -h<z<h,\qquad z\equiv cD\pmod5.
$$
In fact $D j\equiv(z-cD)/5\pmod h$. Thus there are at most $\lceil(2h-1)/5\rceil$ bad steps per $h$, forming a consecutive block after the invertible change of step coordinate $j\mapsto Dj$. Strict inequalities are essential because touching the edge is allowed.

Period $h=1$ would spoil all or none, excluded here. Periods $3$ and $5$ give at most one and two bad steps respectively. For $h\ge7$, the bound is at most $(2h+3)/5<h/2$. Each of $h=2,4,6$ allows at most half. Therefore both spoilers must cover exactly half the steps, with complementary bad sets, and their possible periods are $2,4,6$.

Those two periods must agree. For any proper nonempty consecutive block on a cycle of length $h$, there is exactly one transition from outside to inside in cyclic order. No nonzero translation fixes such a block. Multiplication by a unit preserves this property, so each bad set has smallest step period exactly $h$. Complementary sets have the same smallest period.

Since $h$ is coprime to 5, some $j$ makes $c+5j$ divisible by $h$. There the two phases are on the five-tick dial and the only tick strictly inside the ruler is zero. Since $(c+5j)/h$ is a unit modulo 5, exactly one of the reduced spoiler speeds $D$ is divisible by 5.

* If $h=4$, that multiple of 5 visits ordinary quarter-turn positions. Only one in four is inside the ruler.
* If $h=6$, the spoiler whose $D$ is **not** divisible by 5 has $cD\not\equiv0\pmod5$. Among the integers from $-5$ to $5$, only residue zero occurs three times. This hand therefore covers at most two in six.

Neither can supply the required half. We are left with $h=2$ for both hands: $g$ is even, both spoiler speeds are $(g/2)D$ with $D$ odd, and they alternate. Exactly one reduced spoiler speed is $5\bmod 10$. In a primitive clock (the four speeds have gcd one), $g=2$, because the gcd of all four is $g/2$. After a common rescaling of time these five-hand clocks can therefore be read on ten ticks.

## Read the difference on ten ticks

Let $p_j=c+5j$. On this scale the spoiler phases at $t_j$ have numerators $D p_j\bmod 10$. The spoiler with $D\equiv5\bmod10$ collides at even $p_j$ and is half a turn away at odd $p_j$. The other spoiler must be at tick $r=+1$ or $-1$ at odd $p_j$: it is the sole spoiler there and its phase numerator is odd. At an even $p_i$ its phase is $r+5\bmod 10$, since $p_i-p_j\equiv5\bmod10$ and its reduced speed is odd.

Take $t_i$ in one orientation and $-t_j$ in the other. Their difference is $t_i+t_j$ modulo one. The edge hands thus have phases $\pm2/5$. For different spoiler labels one numerator $p_i,p_j$ is even and the other odd. The collision spoiler has distance $1/2$ at the difference time. The other spoiler's phase has numerator $2r+5\equiv3$ or $7\bmod10$, so its distance is $3/10$. For equal labels the numerators have the same parity and the collision spoiler lands on red. This proves both rows of the theorem.

An explicit choice without searching for snapshots is $t_0-(-t_1)=(2c+5)/(5g)$ modulo one. Consecutive steps have distinct spoiler labels. In the clock $1,2,88,15$ with pair $(2,88)$ this gives $7/10$, the reflection of the roundtable's $3/10$. The primes from $15-1$ and $15+1$ are 2 and 7; both entire prime grids miss strict clearance on this clock. The snapshot rule still gives the stated four distances.

The [six-hand extension](SIX_HAND_MULTIPLIER_ESCAPE.md) adds one opponent who clears every handoff of the selected pair, using the new sixth-turn ruler. It classifies when every integer repeat fails and gives a sharp quarter-turn guarantee across that class.

## Reproduction

Run `python3 check_five_hand_differences.py` from this folder. The verifier computes physical phases directly on denominators $a+b$. Across all opponents of speeds at most 40 it checks 758 qualifying choices of clock and designated pair, including all 4,372 differences with the first orientation fixed. Reversing the order negates the time and preserves clearance. A second check exhausts all reduced residue classes for the three possible half-cover periods, including mixed periods. The proof above covers unbounded speeds.
