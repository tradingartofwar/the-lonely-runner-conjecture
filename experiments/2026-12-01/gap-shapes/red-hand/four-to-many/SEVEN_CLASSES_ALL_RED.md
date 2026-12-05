# The seven-class million-hand clock with red chosen afterward

**HYPOTHESIS with a computer-assisted proof candidate · December 5, 2026.** On the [Dream Team's seven-class lineup](../../../../../research/scientific-dream-team/sessions/2026-12-05-seven-remainder-classes.md), add any one real speed distinct from the originals. Any one of the resulting 1,000,001 hands can be red, including the newcomer. Each has a positive time at which its nearest opponent is at least one new ruler away. Times may depend on the chosen red and entrant. This extends the designated-red result on this specific lineup. The universal claim uses the reductions below and two finite integer certificates.

## The original speeds

Put $p=500009$, $M=1000000$, $N=M+1$, $L=499999$. The original speeds are $0,p$ and, for $0\le i<L$, the pair $ip+a_i,(i+1)p-a_i$, where $a_i=1+\lfloor3i/L\rfloor$. Write each speed as $hp+c$, with $c\in\{0,\pm1,\pm2,\pm3\}$. For each $c$ the possible indices $h$ form one consecutive block. All old speeds lie in $[0,R]$, $R=250003999988<p^2$. We write $|x|_p$ for integer distance to a multiple of $p$ and $\|t\|$ for distance to the nearest integer.

## Red is an original hand

Choose red $Hp+c$. Use $t_j=(pj-1)/p^2$ and just 101 labels $j=1+\lfloor ip/101\rfloor$, $0\le i<101$. Call a label good for this red if, for every other **class** $a\ne c$ and every old index $h$ in that class,
$$ |H-h+(a-c)j|_p\ge2. $$
The relative phase of $hp+a$ at this time, multiplied by $p^2$, is congruent to $p[H-h+(a-c)j]-(a-c)$ modulo $p^2$. At a good label the gap to every different-class hand is therefore at least $(2p-6)/p^2>1/M+1/N$. Within red's own class the nonzero relative speeds are $kp$ with $|k|<p$. Their gaps are at least $1/p>1/M$.

**Finite certificate.** For a fixed $c,a,j$, the indices $H$ that fail the test comprise the old index block for $a$ shifted by $-(a-c)j$, extended by one index on each end, and reduced modulo $p$. The verifier clips the union of these intervals to red's block, takes the complement, and adds one on each good interval. Scanning the interval endpoints gives the following minimum over **all** red indices in each block.

| Red class | 0 | +1 | −1 | +2 | −2 | +3 | −3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Minimum good labels out of 101 | 12 | 8 | 8 | 9 | 9 | 10 | 10 |

Let $w>0$ be the magnitude of the newcomer's speed relative to red.

- **Integer, $p\nmid w$.** On all $p$ distinct labels modulo $p$ the newcomer phases are one translated grid of spacing $1/p$. The open arc of length $2/N$ contains at most $\lceil2p/N\rceil=2$ positions. At least six of the eight certified labels survive.
- **Integer, $p\mid w$ and $p^2\nmid w$.** Every newcomer gap on these labels is at least $1/p$. All the certified labels survive.
- **Integer, $p^2\mid w$.** Advance each observation by $\delta=1/(Nw)$. The newcomer lies exactly on the ruler's edge. Every different-class old gap loses at most $R\delta<1/N$, preserving its original $1/M$. For a same-class difference $kp$, the new gap is $\||k|(1/p-p\delta)\|$. The quantity inside the distance runs between $(1-1/N)/p>1/M$ and $1-1/p$. Thus every same-class opponent also preserves the old ruler.
- **Noninteger.** Put $\alpha=\|w\|>0$ and $n=\lceil1/(4\alpha)\rceil$. Then $\|nw\|\ge1/4$. Use the original schedule and its translate by the single integer $n$. Every original position repeats. If the newcomer spoils $t_j$, its distance at $t_j+n$ is at least $1/4-1/N>1/N$. Every certified original picture survives on at least one of the two schedules.

## Red is the newcomer

Write $z$ for the newcomer's actual signed speed. If $z$ is nonintegral, at the integer time $n$ from the preceding argument applied to $|z|$, all originals are together and red is at least a quarter of a turn away. For an integer $z$ whose residue modulo $p$ differs from all seven occupied classes, use $1/p$.

For any remaining integer $z$ outside the original range, let $D$ be its distance from $[0,R]$. The smallest and largest opponent magnitudes are $D,D+R$. At $t=1/(2D+R)$ every gap is at least $D/(2D+R)$. This suffices when $D\ge B=\lceil R/(N-2)\rceil=250005$.

That leaves the integers strictly between $-B$ and $R+B$ in the seven old classes, excluding the old speeds themselves. There are exactly 2,500,000. For each odd $q$ from 999999 down to 999973, mark the occupied old residues modulo $q$. Whenever $z$ has an unoccupied residue, every original differs from it at $1/q$ by at least $1/q>1/N$. This calculation can keep entire index intervals. Write $z=Hp+c$. Since $p$ is invertible modulo each of these $q$, a collision with the block $hp+a$ occurs precisely when
$$H\equiv h+(a-c)p^{-1}\pmod q.$$
Intersect the still-unresolved intervals with the union of these seven shifted blocks. This examines the whole range without testing the 2,500,000 speeds one by one. An independent direct enumeration reproduced the same counts. The successive unresolved counts are

```
2500000 (start)
1596488  1378441  918273  576670  196677  196677  90174
  40254    40254   23273   23273   23273   15730      0
```

The empty remainder completes the integer case. Fourteen dials are sufficient for this certificate. No optimality is claimed.

[Run the exact standard-library checker](check_seven_classes_all_red.py) with `python3 check_seven_classes_all_red.py`. It checks primality, the population, the class minima, independent full-opponent scans on three selected red hands, integer inequalities, and every remaining integer newcomer. The argument for noninteger speeds is analytic. The [nineteen-hand test](NINETEEN_EDGE_SCHEDULE.md) records what transfers when the old speeds are freely chosen.
