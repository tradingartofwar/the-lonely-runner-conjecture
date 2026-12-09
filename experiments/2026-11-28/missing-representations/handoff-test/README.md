# When smaller races rule out a full blocking chain

**Question.** Can a smaller race guarantee an opening in the larger race even when its known safe time fails after the missing runner returns?

**Result.** Yes, if the missing runner cannot carry a chain of blocking meetings through any of its laps. There is also a test that uses several smaller races at once. On a fixed panel of 384 difficult lineups, the graph criterion certified 97 at its finest prespecified setting. In 64 of those lineups the graph still had cycles and the smaller races supplied the missing information. On a previously studied nine-runner exception, even the best setting in this encoding required 110 of 114 individual lap labels.

All statements concern the designated stationary observer on a unit circle, a common start, distinct positive integer moving speeds, and inclusive clearance at the target. Here $n$ counts all runners. The mathematical arguments are **AI-assisted proof candidates for review**. The finite results are **OBSERVED**. The earlier [winding criterion](../winding.md) and the standard circle-cover formulation supply the starting point. [Perarnau and Serra, survey, 2025](https://arxiv.org/abs/2409.20160)

## Eight runners and a lost witness

Take moving speeds $6,7,8,12,14,15,18$ and target $1/8$. With speed 6 removed, time $1/56$ works. Restore speed 6 and its distance is $3/28<1/8$. Nonetheless this smaller race certifies an opening for the full race.

For speed 6 to keep the observer blocked as part of a chain wrapping around one period, one of its meetings must both receive a handoff from the left and pass one to the right. These are the complete possibilities under strict overlap. Empty entries are shown with a dash.

| Meeting of speed 6 | Can receive from | Can pass to |
|---|---|---|
| $0$ | — | — |
| $1/6$ | 7, 14 | — |
| $2/6$ | — | 14 |
| $3/6$ | — | — |
| $4/6$ | 14 | — |
| $5/6$ | — | 7, 14 |

Every row has an empty side. A physical chain covering the period would have to do it entirely with the other speeds, and their witness $1/56$ rules that out. This proves existence for the full lineup. Direct distances give $1/48$ as a full-race witness. The argument uses the smaller race without having to lift its witness to the same time.

## Deleting one speed

Fix a target $0<h\le1/2$. At a meeting $k/v$, another speed $u$ has a nearest meeting **strictly** before it and another strictly after it. The two time displacements in units of $1/(uv)$ are the positive representatives of $uk$ and $-uk$ modulo $v$, respectively, using $v$ when the residue is zero. Each is a strict handoff exactly when its displacement in these units is less than $h(u+v)$. Testing the nearest meeting in each direction suffices, since every other meeting of that speed in the same direction is farther away.

Suppose for each $k$ one of the two directions has no handoff with any other speed. Then deleting $v$ preserves **existence at the same target**. Indeed any cover by open blocking intervals contains a winding cycle with strictly advancing, overlapping meetings. Coincident meetings can be represented by the widest interval. Speed $v$ cannot occur on such a cycle since none of its meetings has both incident directions. Handoffs between successive meetings of $v$ alone are impossible for $h\le1/2$. Therefore a cover before deletion already exists after deletion. Conversely, a cover by the remaining runners is still a cover after adding $v$. Taking complements gives the claim. Endpoints where arcs merely touch can supply isolated witnesses and must never be treated as strict handoffs.

**A family at every runner count $n\ge5$.** For the smaller race, choose $n-2$ speeds from the union of positive speeds $u\equiv1\pmod3$ with $u\le2n-3$, and positive speeds $u\equiv2\pmod3$ with $u\le n-3$. There are $\lfloor(2n-1)/3\rfloor+\lfloor(n-2)/3\rfloor\ge n-2$ available. Restore speed 3. All smaller-race speeds have clearance $1/3$ at $1/3$, where the restored speed collides exactly. At its zero meeting no handoff is possible. At $1/3$ only the first residue class can hand off and only from the left. At $2/3$ the directions reverse. Thus speed 3 cannot complete a chain. For this family an explicit replacement witness is $(n+1)/(3n)$. Speed 3 has clearance $1/n$. The other phases start at $1/3$ or $2/3$ and increase by $u/(3n)$, staying in $[1/n,1-1/n]$ by the respective speed caps. The code checks the smallest eligible $n-2$ speeds for $n=5$ through 60 and at 1,000. At 1,000 the old witness fails and $1001/3000$ passes. The shift also illustrates the project's earlier collision-exit method.

## Using several smaller races

Keep lap $k$ of speed $v$ modulo $d_v=\gcd(v,Q)$. Each resulting label $(v,k\bmod d_v)$ is a vertex. Draw an edge from $(u,i)$ to $(v,j)$ if any meetings with those labels admit a strict forward handoff. For laps $k=i+d_u x$, $l=j+d_v y$, the determinant $D=ul-vk$ runs through the integers congruent to $uj-vi$ modulo $G=\gcd(u d_v,v d_u)$. Bézout's identity gives every value in this class. Let $D_0$ be its least strictly positive representative. The edge exists precisely when $D_0<h(u+v)$. The advance is $D_0/(uv)$ and $D_0\le uv$ since $G\mid uv$.

Every physical winding cycle projects into one strongly connected component of this graph. Consequently, if each cyclic component's speeds have some qualifying time, no physical winding cycle exists. The times can differ between components. To use this as a reduction, require every cyclic component to omit at least one speed and verify each proper subrace at the original target. An acyclic graph certifies existence directly. At $h=1/n$, a smaller-runner theorem at its own stronger target would also suffice. In the experiment exact smaller-race times supply these certificates and the independent full-period checker then verifies the full outcome. Projected cycles may join incompatible laps, so an unresolved component only gives an abstention.

## Where the reduction succeeds and fails

The [prespecified protocol](PROTOCOL.md) samples 128 archived small-denominator-obstructed lineups at each of 7, 8 and 9 runners. $Q$ controls the lap information stored. It is not a grid of proposed witness times.

| $Q$ | Acyclic graph | Additional certificates from smaller races | Unresolved |
|---:|---:|---:|---:|
| 1 | 0 | 0 | 384 |
| 2 | 0 | 0 | 384 |
| 6 | 0 | 25 | 359 |
| 12 | 0 | 32 | 352 |
| 60 | 1 | 53 | 330 |
| 420 | 33 | 64 | 287 |

The earlier divisor and edge-count inequality certified 3 of these 384. Of the 97 at $Q=420$, 96 were additional to that inequality. This compares two sufficient tests on the designated panel. The post-scoring single-speed deletion test certified 40, including 3 beyond the 97. Every sampled full race had a qualifying time by direct interval verification. No running-time advantage was measured.

The stronger earlier three-jump method found the first qualifying time in 346 of 384 cases. The handoff graph certified 10 cases it missed. Together they left 28 unresolved. This comparison was added after scoring. The two methods have different outputs: the graph certifies existence and the jumps return an explicit earliest time.

**Endpoint and negative controls.** With consecutive moving speeds $1,\ldots,n-1$ for $3\le n\le12$, the complete graph had no cycle just below or exactly at $1/n$ and had a cycle just above. On all 86 primitive lineups of two to four moving speeds drawn from 1 through 7, the edge formula matched direct projection of the physical meetings at both chosen thresholds for all tested settings. No case above its true maximum received a certificate.

**An intrinsic memory cost.** With moving speeds $m,m+1$ there is an explicit witness $1/(2m+1)$ at the three-runner target. Write $a=\gcd(m,Q)$ and $b=\gcd(m+1,Q)$. Coprimality gives $G=ab$ for the two zero lap labels. When $3ab<2m+1$, these labels have edges in both directions, so one projected component contains both moving speeds. Both rules abstain. To certify by either rule requires $a+b\ge2\sqrt{(2m+1)/3}$ lap labels. Thus even at fixed runner count, the necessary number of labels in this encoding can grow without bound.

**A nine-runner limit.** For the previously studied speeds $2,8,9,17,18,19,20,21$, every possible $Q$ is equivalent to a divisor of their least common multiple, 813960. We exhaustively tested all 192 divisors after the prespecified panel. Only $Q=406980$ and $813960$ certified the race, both by acyclicity, using 110 and 114 labels respectively. The [existing earliest-witness derivation](../../answer-transfer/select-interval/large-clock/RESULT.md) gives $10/153$ using the order of two specific blockers. This comparison favors retaining the order of a few actual meetings on this lineup.

**Next case.** With seven total runners and moving speeds $1,6,10,14,15,16$, the three jumps and the $Q=420$ graph both abstain. Every speed can receive and pass a handoff on some lap. Yet the first safe window is $[11/49,27/112]$. The successive blockers whose exits advance the search are 14, 6, 10 and 14 again. Beginning at $1/7$, they advance the time to $15/98$, $4/21$, $3/14$ and finally $11/49$. At $3/14$ speed 14 meets the observer exactly. When it leaves, nobody takes over. The window ends when speed 16 approaches its fourth meeting. The next test is whether we can predict the last blocker and its lap from the speeds, then use that prediction on other joint misses while withholding their window endpoints. The general proof remains open.

Run `python -B replay.py` from this directory to regenerate the [complete results](results.json). The only dependencies are Python's standard library and the earlier exact checkers in this repository.
