# A forced orientation among fast opponents

**Proof candidate.** Fix the observer and use the positive magnitudes of the relative speeds. Assume $p=2N-1$ is prime, $N\ge4$, and the $N-1$ speeds occupy the $N-1$ signed pairs $\{r,-r\}$ modulo $p$ exactly once. This is the obstruction left by the prime grid for a singleton observer in the distinct-residue case. Every nonzero $p$-grid time has exactly one runner at one tick of distance and one at two ticks. The earlier [fastest-runner rule](roles.md) can still fail.

## Choose from the fast speeds

Let $M$ be the maximum speed. For each speed $v$ with $(N+1)v\ge(N-1)M$, choose the numerator $a\equiv v^{-1}\pmod p$ and consider
$$
t=\frac ap+\frac{1/N-1/p}{v}.
$$
Speed $v$ advances from tick $+1$ to the target. Every opponent moves at most $(M/v)(1/N-1/p)\le3/p-1/N$ lap. Since circular distance changes by at most the traveled distance, every opponent initially at least three ticks away stays clear.

This leaves exactly one rival $w$, occupying the signed pair of $2v$ before multiplication by $a$. If $w\equiv2v\pmod p$, it starts at tick $+2$ and advances, with final phase at most $5/p-1/N\le1-1/N$. If $w\equiv-2v\pmod p$, it approaches the reference. The maximum allowed motion is strictly less than $2/p$, so it cannot cross the reference. It still clears the target exactly when
$$
\frac{w}{v}(1/N-1/p)\le2/p-1/N,\qquad\text{equivalently }(N-1)w\le v.
$$
These two residue checks decide the proposed time exactly. Keep the largest passing pivot so that at most one time is returned. For each trial pivot, one rival's speed is enough after the residue table has been built. The outcome certifies a time for this observer.

## When a cycle forces a successful pivot

Doubling permutes the signed pairs modulo $p$. Consider a complete cycle of length $L$ in this permutation, all of whose speed representatives satisfy the fast-speed cutoff above. If $(-2)^L\equiv-1\pmod p$, the cycle must have at least one edge with $w\equiv+2v\pmod p$. Otherwise repeated multiplication by $-2$ would return to the original signed pair with the opposite residue. That is impossible because the input contains only one representative of each pair. Thus one of these pivots gives a time of clearance at least $1/N$.

With 16 runners, $p=31$. One cycle has folded labels 1, 2, 4, 8, 15 and length 5; indeed $(-2)^5\equiv-1\pmod{31}$. Give these five speeds any signs as residues, lifting them to $31K+r$ with $1\le r<31$ and $K\ge16$. Use the smallest positive folded representatives for the other ten speeds. All five qualify as fast pivots, for arbitrarily large $K$, while some other runners remain slow. The control checks the prediction on all 32 sign choices at $K=33$. With 1,000 runners, $p=1999$, the folded cycle containing 1 has length 333 and $(-2)^{333}\equiv-1\pmod{1999}$. A full fast cycle therefore suffices even if the other 666 speeds lie outside that cycle, provided the one-representative and cutoff conditions hold. These statements are restricted to the specified observer and family.

## Fresh forced failures of the fastest pivot

The [follow-up protocol](HEAVY-PROTOCOL.md) fixed the sample after the earlier test. Every row was selected to defeat the prime grid and the fastest pivot, and every row was disjoint from the corresponding earlier panel. The new rule and the earlier three-jump method have different output obligations.

| Total runners | Rows | Another fast pivot succeeds | Prior three jumps succeed | New pivot alone succeeds | Both methods abstain |
|---:|---:|---:|---:|---:|---:|
| 7 | 64 | 36 | 63 | 1 | 0 |
| 10 | 64 | 43 | 59 | 1 | 4 |
| 16 | 64 | 39 | 62 | 0 | 2 |
| 22 | 64 | 48 | 62 | 2 | 0 |
| 1,000 | 64 | 33 | 57 | 3 | 4 |
| **Total** | **320** | **199** | **303** | **7** | **10** |

**OBSERVED.** All 842 individual fast-pivot decisions, including rejections, agreed with direct rational distances. The first seven-runner miss had speeds 38, 41, 57, 69, 94, 98. The eligible pivots 98 and 94 had adverse rivals 38 and 98 respectively. The cycle condition is sufficient; the sampling rate does not estimate the prevalence of this condition or of success in general races. [Replay](heavy.py) · [Output](heavy-results.json)

A symmetry control shows why the different observers can remain hard together. For prime $p=2N-1$, consider the speeds $0,p+1,\ldots,p+N-2,2p+N-1$. The residues form a progression and both endpoints miss the prime grid. Reflection makes their relative speed magnitudes identical. The fastest speed $2p+N-1$ meets an adverse two-tick rival $p+1$ that exceeds its allowed cutoff. Both fastest shifts fail. Both endpoints nevertheless qualify already at $1/[N(p+1)]$, because every relative speed lies between $p+1$ and $(N-1)(p+1)$ for $N\ge4$.
