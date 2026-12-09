# Two blocked guesses and the time between them

LR7 · 2026-12-06 · **HYPOTHESIS** with a complete argument proposed for review. **REPRODUCED** for the two published times on Relay 17-1. This is a local result about a given pair of times and a given pair of hands.

Let red have speed zero, let $h=1/N$ with $N\ge4$, and take proposed times $A<B$. Reflect negative relative speeds to positive magnitudes. Reflection preserves the entire set of times at which each hand blocks. Write $\langle z\rangle=z-\lfloor z+1/2\rfloor$ for signed phase in $[-1/2,1/2)$. Blocking means strict distance less than $h$. A hand at either edge is clear.

## Which hands split the two guesses?

For each speed $w$ take its phase $x_w=\langle wA\rangle$ and the signed change $\delta_w=\langle w(B-A)\rangle$. Put $y_w=\langle x_w+\delta_w\rangle$. The first-only and second-only lists are

$$
F=\{w: |x_w|<h\le |y_w|\},\qquad
G=\{w: |y_w|<h\le |x_w|\}.
$$

There is such a pair exactly when both lists are nonempty. Every $u\in F$ pairs with every $v\in G$, and $F,G$ are disjoint. To require that **no hand anywhere in the lineup** spoils both, additionally require $\{w: |x_w|<h,\ |y_w|<h\}=\varnothing$.

Here is an equivalent test that exposes how much phase change frees a blocker. Let $d=|\delta_w|$ and let $s=1$ when $\delta_w\ge0$, $s=-1$ otherwise. For a hand strictly inside at $A$, it is first-only exactly when

$$
d\ge h-sx_w.
$$

For a hand strictly inside at $B$, it is second-only exactly when

$$
d\ge h+sy_w.
$$

In the direction of the signed change, the distance from the starting phase to the edge is $h-sx_w$. A shortest change has length at most $1/2$, and the clear arc separating successive forbidden arcs has length $1-2h\ge1/2$. Starting strictly inside, the shortest change can reach the edge but cannot pass through the entire clear arc and enter again. Reading backward proves the second test. Equality lands on a clear edge. In particular $d=0$ never separates the guesses for that hand, and $d\ge2h$ prevents the hand from blocking both. The shortest change describes the endpoint phases even when the actual motion makes many laps.

## When do these two hands alone cover the interval?

Fix $u\in F$ and $v\in G$. Use the actual forward speeds. The first hand's time remaining inside at $A$ and the second hand's time already spent inside at $B$ are

$$
R=\frac{h-x_u}{u},\qquad L=\frac{h+y_v}{v}.
$$

**The pair blocks every instant of $[A,B]$ exactly when $R+L>B-A$.** Its two endpoint spells then overlap strictly, since $A+R>B-L$. At equality the two hands are both on the ruler at $A+R=B-L$. With a strict shortfall there is some time clear of both, although later laps can occupy parts of the intervening region.

**Why other laps cannot defeat the necessity.** Suppose the interval is covered by this pair. Between consecutive strict blocking spells of the slower hand of speed $a$, there is a closed clear interval of length $(1-2h)/a$. A spell of the faster hand of speed $b\ge a$ is open and has length $2h/b\le(1-2h)/a$. It cannot contain that closed interval, even at equal lengths. Distinct spells of the faster hand are separated by clear time. Thus two different slower-hand spells cannot both meet the covered interval. If the slower hand blocks $A$, one spell of the faster hand must cover the entire closed segment from the slower hand’s exit to $B$. It must already be strictly active at that exit. If the slower hand blocks $B$, apply the same reasoning backward. Either way the endpoint spells overlap strictly. This proves necessity even across multiple revolutions.

**Limit.** Other opponents can bridge a break. With more hands the whole interval is blocked exactly when a chain of strictly overlapping blocking spells connects one containing $A$ to one containing $B$. A finite interval covered by open spells must have such a chain by connectedness. Mere contact supplies no link. [Lab's interval argument](../../../../../research/representation-lab/blocking-handoff/README.md)

## Development example · Relay 17-1

The [Lab's recorded times](../../../../../research/representation-lab/relay-next-dial/neon-point-results.tsv) are $A=4/25$ and $B=23/51$. The [clock](../../../../../research/representation-lab/relay-next-dial/panel.tsv) has red 0 and speeds $38,42,67,105,110,112,123,141,159,165,172$. The ruler is $1/12$. The difference is $371/1275$.

| Speed | Signed phase at $A$ | Shortest signed change | Signed phase at $B$ | Blocks |
|---:|---:|---:|---:|---|
| 38 | $2/25$ | $73/1275$ | $7/51$ | First only |
| 112 | $-2/25$ | $-523/1275$ | $-25/51$ | First only |
| 42 | $-7/25$ | $94/425$ | $-1/17$ | Second only |

The other eight hands clear both. Each of 38 and 112 needs a shortest change of only $1/300$ turn in its indicated direction to reach the edge. Both exceed that amount. Reading backward, 42 needs $5/204$ and moves farther. The two split pairs are $(38,42)$ and $(112,42)$. No opponent blocks both guesses. In real time the spells of 38 and 112 containing $A$ end at $73/456$ and $31/192$. The spell of 42 containing $B$ begins at $227/504$, later than either exit.

A single modular observation settles the full clock between the guesses. **No speed in the opponent list is divisible by 9.** Since 2 is invertible modulo 9, at $2/9$ every hand is at least one ninth from red. Speeds 67 and 112 attain that distance. Hence

$$
\frac4{25}<\frac29<\frac{23}{51},\qquad
\min_w\left\|w\frac29\right\|=\frac19>\frac1{12}.
$$

## A contact and a strict overlap with the same endpoint pattern

Take $A=1/6$, $B=3/10$ and the four-hand ruler $1/4$. On both clocks below, speed 1 alone blocks $A$ and the last hand alone blocks $B$. Speed 2 clears throughout.

| Clock | Speed 1 exits | Last hand enters | Result |
|---|---|---|---|
| $0,1,2,3$ | $1/4$ | $1/4$ | Only $1/4$ survives. Both edge hands are clear. |
| $0,1,2,4$ | $1/4$ | $3/16$ | The spells overlap strictly. The entire interval is blocked. |

The split pattern alone is compatible with an isolated opening, a positive-length opening as on 17-1, or complete coverage. The speed-dependent durations decide coverage by the pair. Finding a surviving time on every possible clock remains **OPEN**.
