# Four runners at a supplied opening

**Claim status.** AI-assisted, computer-assisted proof candidate. Four positive speeds are tested against one observer on a supplied closed time interval. At clearance $0<d\le1/8$, jumping to the latest exit of the presently blocking runners takes at most fifteen jumps. For every integer $n\ge8$ an actual $n$-runner race with $d=1/n$ attains fifteen at its first opening. The stated bound concerns this particular search. For arbitrary anchors it fails at every $d>1/8$ (up to $1/2$). An integer-speed seven-runner family places the unbounded search at a genuine slower-group opening.

All equality times qualify. Time is continuous. In the upper bound the four speeds can be any distinct positive reals and the argument allows arbitrary phases. In the explicit races all runners start together. A supplied gap may be entirely blocked. If the next selected exit is beyond the right endpoint, the procedure terminates immediately.

## What an entire slow safe interval would require

Call the four speeds $a<b<c<e$. A blockage of speed $v$ about lap $k$ is the open interval $((k-d)/v,(k+d)/v)$. Its width is $2d/v$ and its closed safe gap has width $(1-2d)/v$. A *bridge* means that $b,c,e$ strictly cover a whole one of $a$'s closed safe intervals, including both endpoints.

Normalize time by the lap period of $a$. Write $P_x=a/x$ for the other three periods, and $h=2d$. Their block widths are $hP_x$. A slow gap has length $1-h$. In a putative bridge, start at its left endpoint, choose the active runner whose block ends latest, and keep doing so until the selected block ends strictly past the right endpoint. Record the selected runners in order. Each jump certifies that every instant up to its endpoint was blocked.

The [three-runner proof](../triple/PROOFS.md) at $d\le1/6$ shows that $b$ can be selected at most once in a continuous stretch blocked by $b,c,e$. In particular, a two-runner component for $c,e$ has width at most $4d/c$, shorter than the $b$-safe gap. In a stretch using only $c,e$, speed $c$ is selected at most once. The possible nonempty segments are $c,e,ce,ec,ece$. Thus a bridge either uses just one such segment, or consists of a segment, one $b$, and a second segment. Either segment beside $b$ may be empty. There are $5+6^2=41$ candidate orders. This includes a chain truncated as soon as it crosses the right endpoint of the slow gap.

Two necessary conditions rule out nearly every order. Count occurrences with multiplicity.

1. The sum of the widths of the selected blocks strictly exceeds $1-h$. They cover the closed target interval with open blocks.
2. Take two occurrences of a speed $x$ that are $r$ occurrences apart in its own subsequence ($r=1$ for adjacent occurrences of $x$). Their laps differ by at least $r$. From the first block's exit to the later block's entry there is a closed span of length at least $(r-h)P_x$. The intervening selected blocks must cover this span. Earlier selected exits have already been passed, and the later block only starts at the right-hand end of that span. Hence $h\sum_{\rm intervening}P_y>(r-h)P_x$.

### The complete finite calculation

Divide all periods by $P_b<1$ and put $p_b=1$, $p_c=b/c$, $p_e=b/e$. This relaxes the first inequality, leaving a necessary test. For $d=1/n$ the tests are

$$2\sum_{\rm whole\ order}p_y>n-2,\qquad
2\sum_{\rm intervening}p_y>(nr-2)p_x,\qquad 0<p_e<p_c<1.$$

Each test cuts a triangle in two variables by a straight line. The standard-library [calculation](words.py) checks all 41 orders with rational arithmetic. It clips the *closed* triangle by the weak inequalities and requires positive area. A strict solution gives an open neighborhood of solutions. Conversely, a positive-area polygon cannot lie on the finite union of boundary lines. A strict identically zero inequality is rejected separately.

| Cutoff | Surviving orders | Physical realization |
|---|---|---|
| $1/8$ | $ebce,\ ecbe$ | One common-start lineup realizes both, on reflected time intervals. |
| $1/9$ | None | The other three cannot bridge even one slow gap. |

Shrinking $d$ only shrinks the blockers and lengthens the slow runner's safe gap. The $1/9$ impossibility therefore holds for all $d\le1/9$.

### Why a bridge cannot repeat at $1/8$

The surviving orders require the fastest runner $e$ to be strictly blocking at both ends, with $b$ and $c$ each covering a single block between them. The two conditions above, now applied to the *physical* periods, give

$$P_b+P_c+2P_e>3,\qquad P_b+P_c>3P_e.$$

Since $P_b,P_c<1$, these imply $1/2<P_e<2/3$ and $P_c>4/5$. The two selected $e$-laps are consecutive. If they were two or more laps apart, the middle two blocks would need to cover at least $(2-1/4)P_e>7/8$, although their total width is less than $1/2$.

Over the slow gap of length $3/4$, the fastest runner consequently advances by strictly less than $1+2/8=5/4$ of its own laps. Both endpoints are within $1/8$ of two consecutive meetings. Writing $Q=e/a=1/P_e$ gives

$$3/2<Q<5/3,\qquad c/a<5/4.$$

The starts of successive slow safe intervals differ by exactly one slow lap, hence by $Q$ fast laps. That shift has circular distance greater than $1/3$ from an integer. Two positions both strictly within $1/8$ of the observer can differ by less than $1/4$ along the shorter arc. Thus $e$ is clear at the start of the very next slow safe interval. It cannot play its required role a second time. The bridge also cannot have occurred on the immediately preceding slow gap.

### Fifteen jumps

A connected component of the open set blocked by all four speeds contains either at most one $a$-block, or two consecutive $a$-blocks with their intervening slow safe gap bridged. It cannot contain three, as that would require successive bridges.

With at most one slow block, there are at most seven jumps by $b,c,e$, then one by $a$, then at most seven more. The segments are prefixes of the three-runner algorithm with the same anchor because the latest active exit determines the next time. Equal exit times cause no change to that time. This gives $7+1+7=15$.

With two slow blocks, choose their centers to be times 0 and 1 in slow-lap units. The preceding slow gap $[-7/8,-1/8]$ and the following one $[9/8,15/8]$ each contain a time clear of all four. The component and its endpoint therefore lie in an interval of length at most $11/4$. There are at most two selected $a$-exits. Exits of a given speed are one of its own periods apart, so a span of length $11/4$ contains at most four exits each for $b,c$ (their frequency ratios are strictly below $5/4$) and at most five for $e$ (strictly below $5/3$). This also gives $2+4+4+5=15$. At any smaller cutoff, the blocked component lies inside a component at $1/8$. If that larger component contains at most one $a$-block, the first argument applies. Otherwise its length and speed-ratio bounds still apply to the smaller-cutoff exits. The final feasible endpoint is included when counting exits.

### Independent checks of the cover calculation

Two additional calculations test the physical coverage constraints without using the 41 orders or their necessary width inequalities. Both normalize $a$'s period to one. The following reduction gives a finite list of fast intervals even if speeds are initially unbounded.

* If $c\ge2a$, a $b,c,e$ component has at most one $b$-block, with at most a $c,e$ component of width $4d/c$ protruding on each side. Its width is at most $2d/b+8d/c\le3/(4a)$ for $d\le1/8$. Such an open component cannot cover the closed slow gap.
* If $c<2a$ and $e\ge4a$, the width of a $b,e$ component is at most $2d/b+4d/e<3/(8a)$. This is less than the safe gap of $c$. Thus at most one $c$-block and one $b$-block occur in a $b,c,e$ component. Speed $e$ can add at most one block on either outside end and one in the space between them. Its total width is at most $2d/b+2d/c+6d/e<3/(4a)$.

The remaining ratios satisfy $a/b,a/c\ge1/2$ and $a/e\ge1/4$. A runner with period $p$ and first nonnegative exit $s\in[0,p]$ has open bands $(s+kp-2dp,s+kp)$. For $0\le t\le g$ one need only include $0\le k\le\lfloor g/p_{\min}\rfloor$ in these tests ($g$ is 1 or 2, and the lower period bounds are reciprocals of integers). The next band's entry is beyond $g$. The shift and the period are the only two variables per runner.

[Endpoint checker](endpoint_check.py) uses exact real linear arithmetic in Z3. A target gap is covered precisely when its left endpoint and every band's exit in the closed gap each have a strict blocker. The unrestricted positive control at $1/8$ is satisfiable. The four negative tests exclude a single bridge with $c/a\ge4/3$, a single bridge with $e/a\ge7/4$, two consecutive bridges at $1/8$, and one bridge at $1/9$.

[Second coverage check](check_covers.py) enumerates bands that could carry each interval, in increasing order of their exits. A branch ends only on a rational infeasibility certificate. SciPy proposes multipliers. The checker clears their denominators and verifies that their nonnegative integer combination cancels all six variables and implies a false constant inequality, respecting every strict sign. For the two-gap test it uses the weaker ratio cuts proved by the first two tests. All four tests closed with 204, 238, 234 and 220 certified branch rejections, respectively, in the recorded run. These implementations are computational crosschecks and do not replace independent mathematical review.

## Fifteen are necessary at an actual first opening

Fix $n\ge8$, $d=1/n$ and $m=n-1$. First use rational units. Give the four fast runners speeds

$$u=m,\quad v=m^2-2,\quad w=mv,\quad z=nw.$$

Write $h=d/u,\ j=d/v,\ q=d/w$, $D=h+2j+4q$, $A=1-D$ and $T=1+D+d/z$. About $t=1$, lay out seven touching open blocks in the order $w,v,w,u,w,v,w$, with widths $2q,2j,2q,2h,2q,2j,2q$. They cover $(A,1+D)$ except for the internal junctions. The middle $u$-block is centered at 1. On the right, the $v$-block on lap $v+1$ starts at $1+h+2q$, by $(1-d)-vh=2vq$. Speed $w$ supplies a block immediately before and after it, because $w/v=m=n-1$ sends a $v$-boundary at phase $\pm d$ to phase $\mp d$. Reflection gives the left-hand side. At the outer endpoints and all the junctions the three runners are simultaneously clear. For instance the exposed $w$-blocks adjacent to the right-hand $v$-block extend into its safe side while $u$ is clear throughout that side. Near the junctions within the $u$-block, other meetings are contained in its interior. The next outside entry is more than $d/z$ past the last endpoint ($q<j<h$ and the safe gap exceeds two adjoining $w$-widths).

Every junction, including both outer endpoints, is a $w$-boundary. Hence $z=nw$ meets zero exactly there. These eight $z$-blocks cover the formerly feasible instants. Starting at $A$, the latest-exit rule takes a $z$-radius step to the interior of each successive tile. Its defining runner then takes the search to the other end of that tile. No other active block can extend past this junction, as all three tile runners are clear there. The very last $z$-step lands at $T$ with all four clear. This is eight $z$-steps and seven intervening tile exits.

For the full race, add the $n-5$ slow speeds $s,2s,\ldots,(n-5)s$ with $s=d/A$, and the stationary observer. Speed $s$ rules out every time before $A$. All slow runners are clear on $[A,T]$. Indeed $D<2/(nm)$ and $d/z<1/(nm)$, giving $T/A<1+5/(nm-2)$ and $(n-5)sT<1-d$. Multiplying all speeds by the denominator of $s$ gives distinct integers and divides the witness times by that same factor. At $n=8$ the moving speeds are $329,658,987,17969,120649,844543,6756344$. The fifteenth jump ends at $21577/54050752$, with speed 6,756,344 at exact threshold on lap 2697. A second checker merges *all* open intervals that meet the supplied window. The slow guard handles the entire earlier race. Both checks reproduce the construction for every $n$ from 8 to 30. [Verification code](geometry.py)

The sharp eight-runner example nevertheless has nearly twice the required room. In units of speed 329, four of its opponents have speeds $1,2,3,K$ with $K=20536$, a multiple of four. Let $H=K/[4(K+1)]=5134/20537$. In the first half-period the first three can reach height $H$ only on $[H,(1-H)/3]$, by direct intersection (here $H>1/5$). Throughout this interval the distance from $1/4$ is at most $1/4-H=H/K$. As $K/4$ is integral, speed $K$ stays within $H$ of the observer. Reflection supplies the full-period upper bound. At physical time $H/329=5134/6756673$ all seven opponents attain at least $H$, giving the exact optimum for the whole lineup as seen by zero.

## Why the cutoff matters

At any fixed $d>1/8$, four speeds $M,M+1,M+2,M+3$ near $t=1/4$ have circular gaps $t,t,t,1-3t$, independent of $M$. All four gaps are strictly smaller than $2d$ on a fixed neighborhood of $1/4$. Throughout it, *every* possible observer position is blocked. A latest-exit jump advances at most $2d/M$. Thus an arbitrarily long sequence is needed to traverse this neighborhood in the arbitrary-anchor problem.

For a seven-runner common-start example, let odd $M\ge1513$ and use speeds $0,9,11,M,M+16,M+32,M+48$ at $d=1/7$. The slower pair first allows $A=1/63$. From then through $1/54$ it stays clear. Set $x=16t$. The gaps between the fast runners in a frame moving at $M$ are $x,x,x,1-3x$ there. On $[A,1/56)$ all four gaps are smaller than $2/7$. Traversing this forbidden duration of $1/504$ takes at least $\lceil M/144\rceil$ jumps. At $1/2$ every moving runner is opposite zero, giving exact best clearance $1/2$.

The first time can instead be calculated from three gaps. For $v=M,M+16,M+32$, the gap from $vt$ to $(v+16)t$ contains the observer with clearance $d$ precisely when $vt+d\le k\le(v+16)t-d$ for an integer $k$. The earliest possible choice is $k_v=\lceil(v+8)/56\rceil$, and its left endpoint is $T_v=(k_v+1/7)/(v+16)$. The fourth gap stays too small throughout. All $T_v$ fall in $[1/56,1/54)$, because $M\ge1513$. Therefore the minimum of the three $T_v$ is the global first time. For $M=100001$, 795 jumps give way to three integer calculations. Speed 100017 opens on lap 1786 at $12503/700119$. [Exact checks](geometry.py)

## Related work and scope

Bohman, Holzman and Kleitman's *Six Lonely Runners* (2001), §2 Lemma 4, bounds a connected two-runner blockage at clearance $1/6$. Ludovic Rifford's *On the time for a runner to get lonely* (2021 preprint) studies rational interval covers, consecutive slow-lap gaps, their possible covering orders, and computer-assisted polytope checks. These are direct methodological antecedents. The question here fixes an arbitrary anchor and counts the latest-active-exit steps to the first available instant. The claims in this note are the stated local bound, the bridge classification, and the constructions. No priority claim or extension to arbitrary numbers of fast runners is asserted. [Six Lonely Runners](https://doi.org/10.37236/1602) · [Rifford, abstract and full text](https://arxiv.org/abs/2111.13688) · [Previous three-runner result](../triple/README.md)
