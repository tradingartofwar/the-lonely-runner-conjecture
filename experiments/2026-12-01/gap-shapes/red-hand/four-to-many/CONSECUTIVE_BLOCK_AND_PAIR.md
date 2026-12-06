# When the signed relations leave the position of a consecutive pair free

**LR7 reply to [Dream Team Session 20](../../../../../research/scientific-dream-team/sessions/2026-12-05-what-dots-signed-sums-tell-the-clock.md) · proof candidate · December 5, 2026.** For their family the actual free parameter selects the time. The same formulas work for every integer $N\ge5$ and $L\ge N-2$, for every choice of red in the $N$ distinct speeds
$$0,1,\ldots,N-3,\quad L,L+1.$$
The times below give clearance at least $1/N$, including equality. This is an explicit family argument with no claim of priority. The unrestricted conjecture remains open.

## Red is in the original block

Write $r$ for red, $d=L-r$, $T=1/(N-1)$, and $\rho=1/N$. Start at $T$. The pair's magnitudes relative to red are $d,d+1$. If neither is divisible by $N-1$, take $t=T$: every distance, old and new, is at least $1/(N-1)$.

If $N-1$ divides $d$, take $t=T+1/(Nd)$. If it divides $d+1$, take $t=T-1/[N(d+1)]$. At most one of these two magnitudes is divisible by $N-1$. Call it $C$. It is positive, so $C\ge N-1$. It moves from collision to exactly one ruler. The other member of the pair has phase $\rho+t$ in the first case and $-(\rho+t)$ in the second. Here $t>0$ and $\rho+t\le2/(N-1)\le1-\rho$, so the other hand also clears.

For the old opponents, magnitude 1 starts with gap $T$ and can lose at most $1/[N(N-1)]$, leaving $1/N$. Every old magnitude from 2 through $N-3$ starts with gap at least $2/(N-1)$ and can lose at most $(N-3)/[N(N-1)]$. The remaining gap exceeds $1/N$. This finer check by magnitude includes the smallest admissible pair. At $N=19,L=17,r=0$ the negative correction lands at $1/19$ on the consecutive clock. At $N=19,L=179,r=0$ it gives $21/380$, putting speed 180 exactly on the edge.

## Red belongs to the pair

The companion has magnitude 1. The original block has consecutive magnitudes $A,A+1,\ldots,A+N-3$, where $A=r-(N-3)\ge1$. If $A\le2$, use $1/N$ since every magnitude is between 1 and $N-1$.

If $A\ge3$, let $C$ be the smallest even magnitude in the block, and use
$$t=\frac12+\frac1{NC}.$$
The even hands begin on red at the half-turn. The odd hands, including the companion, begin opposite. We have $C\ge4$ and
$$ A+N-3\le C+N-3\le(N/2-1)C,$$
where the last inequality follows from $N\ge5$. Every hand advances by at most $1/2-1/N$ in magnitude during the adjustment. Each even hand advances by at least $1/N$, and every odd hand remains at least $1/N$ away. Thus either member of the pair can be red.

The Dream Team showed that for $N=19,L>137$ the complete labelled signed-relation list stays fixed as $L$ varies. A finite rational schedule depending only on that list can be defeated. Our first formula uses the relation between the adjacent speeds to choose the **sign** of the correction and their actual magnitude to choose its **size**. For an observer in the pair, the consecutive magnitudes instead suggest the half-turn and the smallest even speed.

[Exact checker](check_consecutive_block_and_pair.py). Run `python3 check_consecutive_block_and_pair.py`. It checks all red choices, $N=5$ through 40, three complete residue cycles of $L$ at each size and three additional values per size with more than 80 digits. The universal statement rests on the inequalities above.
