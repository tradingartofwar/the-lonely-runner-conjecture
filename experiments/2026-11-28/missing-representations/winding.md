# Can the blocked times wrap around the entire clock?

**Scope.** Take one stationary observer, $N\ge3$ total runners and $N-1$ distinct positive integer relative speeds $V$, with common starting position. A safe time has clearance at least $1/N$, including equality. The covering interpretation is established. The directed graph, component bound and arithmetic cycle test below are proposed derivations for review. Their general obstruction remains **OPEN**. Finite counts are **OBSERVED**.

## Make overlap carry direction and lap information

At threshold $h$, the meeting of speed $v$ at $k/v$ blocks the open interval of radius $h/v$ about its center on the time circle. Speeds meeting at the same center give nested arcs. Keep only the smallest speed there, since it blocks the largest arc.

For distinct centers $x=k/u$ and $y=l/v$, choose the lift $x<y<x+1$. The forward displacement is $D/(uv)$ where $D=lu-kv$ is a positive integer (the lap index $l$ refers to this lift). Draw the edge $x\to y$ when

$$
D<h(u+v).
$$

The two arcs then cover the whole forward segment from $x$ to $y$. Include the winding self-edge with displacement one under the same inequality. Its cost is $u/2$ and it is absent at $h=1/N$.

**Cycle criterion.** The open arcs cover the full period exactly when this graph has a directed cycle. Every edge advances a positive distance. A cycle advances a positive integer number of laps and its arcs cover the full traversed segment. Conversely, choose a subcover minimal under deletion. In its periodic lift, no interval is contained in another. Therefore the left endpoints, centers and right endpoints have the same cyclic order. Consecutive intervals overlap strictly, since a gap or mere touch would leave an uncovered point and no other interval in that order can bridge it. Their centers give a winding cycle. A single arc can cover the period only if its winding self-edge is present. For closed arcs, the same argument uses a non-strict edge inequality.

Consequently, defining each edge cost as $D/(u+v)$, the exact maximum clearance equals the minimum, over directed cycles, of the largest cost in the cycle. At that radius the closed arcs cover the circle while the open arcs leave at least one maximizing time. This provides a global optimum check independent of the project's forward jumps to the first witness.

## A sufficient bound using only the speeds

For the threshold $h=1/N$, compute

$$
 M=\sum_{q\mid v\text{ for some }v\in V}\varphi(q),\qquad
 B=2\sum_{u<v}\gcd(u,v)
 \left\lfloor\frac{u+v-1}{N\gcd(u,v)}\right\rfloor .
$$

Here $q$ ranges over distinct positive divisors and $\varphi(1)=1$. $M$ counts the distinct meeting centers, because a reduced fraction of denominator $q$ is a meeting precisely when $q$ divides a speed.

To count possible forward edges from speed $u$ to a different speed $v$, put $b=\gcd(u,v)$. For a given $D>0$, its congruence $kv\equiv-D\pmod u$ has exactly $b$ solutions $k$ modulo $u$ if $b\mid D$, and none otherwise. Each solution gives one forward pair of centers when $ND<u+v$, since then $D<uv$. Thus there are $b\lfloor(u+v-1)/(Nb)\rfloor$ such pairs. Swapping the order doubles this count. Two meetings of the same speed are separated by at least $1/v$, exceeding $2/(Nv)$. Deleting redundant concentric arcs may remove edges. It follows that the retained graph has at most $B$ directed edges. In particular $B<2(N-2)\sum_{v\in V}v/N$.

**If $B<M$, there are at least $M-B$ connected components of safe times**, with isolated points counted. A full cover requires a connected underlying graph, since an intersection between distinct arcs corresponds to at least one of their forward edges. It also requires a directed cycle. A connected graph with a cycle has at least $M$ edges, counting parallel edges or a self-edge separately. Therefore the cover is proper. Each connected component of the underlying graph gives one component of the blocked union. Starting from $M$ isolated vertices, at most $B$ edge additions leave at least $M-B$ components. A nonempty proper finite union of open arcs on a circle has the same number of complementary closed components as open components, including the case where two open arcs meet at a common excluded endpoint. This proves the bound. For a graph with one vertex and no edges the same reasoning gives one complementary component. The sparse-graph bound grows with the magnitudes of the speeds. Its gcd/divisor version only needs pair counts and divisor support, with no time search.

**A decomposition by speed.** Connect two speeds $u,v$ when $N\gcd(u,v)<u+v$. These are exactly the pairs that can hand off at distinct centers. A directed cycle uses speeds in a single component of this speed graph. Hence the full set covers exactly when one component already covers on its own at the same threshold. If the graph disconnects, one can work with smaller speed sets. For instance, assuming the conjecture for all smaller runner counts, any smallest counterexample must have a connected speed graph. This does not say that an arbitrary pair of proper speed subsets shares a safe time; the no-handoff condition supplies the premise.

## What overlap alone loses

If only speed labels and allowed edge determinants are kept, six alternating steps between speeds 2 and 3, each with $D=1$, appear to wind once at threshold $1/3$. Each step advances $1/6$ and satisfies $3<2+3$. Two steps would take speed 2 from one of its meetings to another after $1/3$ of a period, which is impossible. The actual maximum is $2/5$.

Here is an exact compatibility test for an entire proposed word. With speeds $v_i$ and edge determinants $D_i$, let $s_0=0$ and let $s_i$ be the sum of the preceding advances $D_j/(v_jv_{j+1})$. A common starting phase $x$ must satisfy $v_i(x+s_i)\in\mathbb Z$ for every vertex. Such a phase exists if and only if

$$
\operatorname{lcm}(v_i,v_j)(s_j-s_i)\in\mathbb Z\quad\text{for every pair }i,j.
$$

Indeed these are rational congruences $x\in-s_i+(1/v_i)\mathbb Z$. Multiplying by a common denominator of all shifts and speeds' reciprocal periods gives ordinary integer congruences; the generalized Chinese remainder theorem says pairwise residue agreement suffices. A feasible prefix retains one starting-phase class modulo $1/\gcd(v_0,\ldots,v_i)$. Once a prefix has gcd one its starting phase is determined modulo a full period. To close a winding word one also needs the last speed to equal the first and a positive integer total advance.

Even all consecutive triples need not suffice. With $N=5$, take the formal word $1,5,25,2$ and determinants $1,5,3$. Its first triple occurs at $0,1/5,6/25$; its second triple occurs at $2/5,11/25,1/2$. All three handoffs satisfy their strict local inequalities. In the full word the first and last meetings would differ by $3/10$, which cannot separate a meeting of speed 1 from one of speed 2. The shared labels concealed different laps.

## An exact family with arbitrarily many runners

Let $V=\{1,\ldots,N\}\setminus\{r\}$, so there are $N-1$ moving speeds. The number of closed safe components at $1/N$ is **exactly**

$$
\varphi(r)\bigl(1+\mathbf 1_{\{2r\le N\}}\bigr).
$$

To see this, temporarily include every speed through $N$ while keeping the target $1/N$. With $u,v\le N$ the strict-edge inequality forces $D=1$. This forces both endpoints to be reduced fractions with denominators $u$ and $v$. The Farey neighbor criterion says determinant-one fractions are neighbors in the sequence of order $N$ precisely when $u+v>N$. Thus the whole directed graph is exactly the cyclic Farey sequence of order $N$, with one incoming and one outgoing edge per vertex. The duplicated zero/one endpoint is a single circular vertex.

Removing speed $r$ deletes the two incident edges at every reduced fraction of denominator $r$. No two such fractions are neighbors, so these are $2\varphi(r)$ different edges. If $2r\le N$, each of those $\varphi(r)$ meeting centers remains, now owned by $2r$. Its arc is isolated, since a nonreduced representation of that center cannot give determinant one. Otherwise those centers disappear. All other Farey vertices and strictly overlapping neighboring pairs remain. The resulting graph is an undirected forest of paths and isolated vertices. Its component count is therefore its vertices minus its edges, which gives the formula. Every component of the blocked union corresponds to one complementary safe component.

This count also gives explicit times. When $2r>N$, every reduced $a/r$ is safe: there is no speed divisible by $r$, so its clearance there is at least $1/r$. When $2r\le N$, every denominator through $N$ divides a moving speed and thus gives a collision. Nevertheless the two endpoints $a/r\pm1/(2Nr)$ of each isolated open arc give safe times modulo one. Any other open arc covering such an endpoint would also intersect the interior, contradicting isolation. In particular the graph sees both openings where the small clock itself collides. For nine runners with $r=4$ this gives four components, witnessed on either side of $1/4$ and $3/4$ by offsets $1/72$. For 1,000 runners with $r=499$ it gives **996** components, witnessed at $a/499\pm1/998000$ for $1\le a\le498$. Every rational time with denominator at most 1,000 is a collision in that example. An exact physical sweep of 1,000,002 arc endpoints independently returned 996 components, and direct distances verified all 996 proposed times. These statements concern this specified family and target.

## Two deletions and one fast replacement

Keep the runner count fixed. Remove speeds $N-1,N$ from $1,\ldots,N$ and add a speed $W>N$. If $W$ is divisible by $N\operatorname{lcm}(1,\ldots,N-2)$, the exact number of safe components is

$$
\frac{W}{N}\sum_{\substack{1\le b<N-1\\ \gcd(b,N-1)=1}}
\frac{1}{b(N-1-b)}.
$$

Let $a/b<c/d$ be Farey neighbors of order $N-2$. On their intervening interval the clearance for the core speeds $1,\ldots,N-2$ is $\min(bt-a,c-dt)$. To verify this, write $\alpha=bt-a$, $\beta=c-dt$, both nonnegative. Any $k/v$ for $1\le v\le N-2$ lies at or outside these endpoints. The endpoint vectors $(a,b),(c,d)$ form an integer basis since $bc-ad=1$. If $k/v\le a/b$, its vector is $A(a,b)-B(c,d)$ for integers $A\ge1,B\ge0$. Then $vt-k=A\alpha+B\beta\ge\alpha$. Similarly, $k/v\ge c/d$ gives $k-vt\ge\beta$. Speeds $b,d$ themselves attain the two linear bounds.

The core-safe times in this Farey interval run from $(a+1/N)/b$ to $(c-1/N)/d$ whenever the lower endpoint is at most the upper one. Their length is $[1-(b+d)/N]_+/(bd)$, using $bc-ad=1$ and $[x]_+=\max(x,0)$. Every neighbor pair has $b+d\ge N-1$. Positive length therefore occurs exactly for $b+d=N-1$. Each ordered coprime denominator pair $b,N-1-b$ determines one such Farey interval through its determinant-one equation. Summing the lengths gives the displayed formula divided by $W$.

**Endpoint-multiple principle.** More generally, take any nonempty integer-speed core and keep the target $1/N$ fixed. Suppose $W$ times every endpoint of its closed safe components is an integer. A positive-length component $[A,B]$ contains precisely $W(B-A)$ whole laps of speed $W$. Each such lap contributes one separated closed safe interval when the new runner is added. At an isolated core witness $W$ meets the observer, so that component vanishes. Distinct core windows cannot merge. Thus the new component count equals $W$ times the total core-safe duration. The stated divisibility guarantees the endpoint condition because every core window endpoint is of the form $(Nj\pm1)/(Nv)$ for some core speed $v$. The total duration is adequate for this particular counting operation under the endpoint assumption.

| Total runners | Added speed | Core safe duration | Safe components after replacement |
|---:|---:|---:|---:|
| 5 | 60 | $2/15$ | 8 |
| 5 | 420 | $2/15$ | 56 |
| 7 | 420 | $2/35$ | 24 |
| 8 | 3,360 | $7/80$ | 294 |

The replay verifies the four rows by direct full-period interval intersection and separately checks the core duration formula through $N=30$. For $N=5$ the core has two positive windows and two isolated witnesses. The formula counts all 56 surviving windows for the previously studied $W=420$ lineup.

## Positive and negative controls

- With $V=\{1,3,4,6,7,15\}$, every clock of reduced denominator at most seven is a collision. Yet $M=26$ and $B=22$, so the aggregate counts guarantee at least four safe components for the observer. The exact checker finds eight, illustrating the slack in the lower bound.
- With all speeds $1,\ldots,N-1$, $M-B=\varphi(N)$. To see the count, sort the reduced meetings into the cyclic Farey sequence of order $N-1$. Strict edge determinants can only be 1, and a determinant-one pair has reduced endpoints. The Farey neighbor criterion gives a gap between such endpoints exactly when the two denominators sum to at least $N$. The edge is strict exactly when the sum exceeds $N$. The remaining gaps are the ones that gain a reduced denominator-$N$ mediant on passing to Farey order $N$, precisely $\varphi(N)$ gaps. Thus $B$ counts the other gaps, with no duplicate labeling. The safe times are exactly the $\varphi(N)$ reduced fractions of denominator $N$: all $N$ points $jt$ ($0\le j<N$) are pairwise at least $1/N$ apart at any safe time and must therefore form a regular $N$-gon. For $N=16$, $M=72$, $B=64$ and the eight components are singleton points.
- With $V=\{2,8,9,17,18,19,20,21\}$, $M=92$, $B=138$. Counts alone give no positive result; the exact graph changes at $4/23$, the true maximum. A general proof still needs an obstruction to *phase-compatible* winding in dense cases.
- On all 596 primitive speed sets drawn without repetition from 1 through 10, with $N=3,4,5,6$, the forward graph is acyclic with strict edges at the independently calculated maximum and cyclic when equality edges are included. A second exact interval computation checked the singleton maximizers and the component lower bound.
- On the [previously published benchmark](../answer-transfer/select-interval/PROTOCOL.md), the aggregate bound alone succeeds in 44/1,586 seven-runner lineups, 24/5,702 eight-runner lineups and 504/26,934 nine-runner lineups (572/34,222). Every positive component count was cross-checked against the full-period physical intervals. These are retrospective bounded observations.

From the repository root, run `python experiments/2026-11-28/missing-representations/winding_check.py`. The replay checks a finite set of exact peak candidates by physical modular distances, uses a second closed-interval checker, and tests the graph on both sides of the strict/equality distinction.

**Precedents.** The blocked-time covering description appears in [Bohman, Holzman and Kleitman, *Six Lonely Runners* (2001)](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v8i2r3/pdf/). Standard Farey neighbor and mediant identities are given in [Drozd, *Number Theory*, §9](https://imath.kyiv.ua/~drozd/NumTheory.pdf). The graph proof is an elementary specialization of interval coverage and the arithmetic compatibility condition is generalized CRT. We have not established publication novelty.
