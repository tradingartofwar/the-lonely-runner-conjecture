# Reading eventual edit preferences from ideal formations

Fix the stationary observer, a finite nonempty core of positive distinct integer speeds containing 1, and distinct additional positive integers $u,v$ outside the core. All runners start together. For integer $q\ge2$, the two guards move at $u+1/q$ and $v+s/q$, with $s=+1$ or $-1$. Write $P_s(q)$ for the maximum over the entire physical period of length $q$. The class rule below concerns that selected observer and these two edit directions. The computational panel specializes to five core speeds and two freely phased ceilings equal to the core maximum. The geometric argument also describes what to do if a ceiling is lower or has several maximizing times.

## Two coordinates and one clock condition

Use $t$ for original core time modulo 1, and $p$ for the phase of guard 1 modulo 1. Reflect guard 2 if $s=-1$. Its distance to the observer is then the distance of $p+(sv-u)t$ to an integer. The actual forward drift at time $k+t$ is $(k+t)/q$ modulo 1. Thus a pair $(t,p)$ is physically reachable exactly when

$$q(p-ut)-t\in\mathbb Z.$$

Given an integer on the left, take its representative $k$ modulo $q$. Then $k+t$ realizes the prescribed pair. This also translates an isolated contact back to physical time.

First free $p$ to move independently of $t$. At a fixed time the two guard positions have shortest separation $\|(sv-u)t\|$. An allowable arc of length $1-2h$ can fit them both exactly when their separation is at most that length. With $C(t)$ the smallest core distance, the freely phased ceiling is
$$U_s=\max_t\min\{C(t),(1-\|(sv-u)t\|)/2\}.$$
All relevant slopes are nonzero because the core speeds are positive and $sv-u\ne0$. Consequently the piecewise-affine maximum has a finite set of rational attaining times. At those times the feasible $p$ values form closed rational intervals or singletons. If any interval has width $w>0$, a grid with spacing $1/q\le w$ hits it at every such $q$. In this case $P_s(q)=U_s$ eventually. For either type of maximum, rounding an optimal $p$ to the nearest reachable phase at the same $t$ proves $U_s-1/(2q)\le P_s(q)\le U_s$. Unequal ceilings therefore give a permanent strict preference once $1/(2q)$ is smaller than their difference.

## How much clearance must be given up at an isolated ideal point?

Suppose all ideal points for one sign are singletons. Fix one, $(t_0,p_0)$. Its lap numbers are unambiguous because the ceiling is positive. On these laps write every side of every safe arc as $g_i\cdot(t,p)+c_i\ge h$. The core gradients are $(\pm w,0)$, the first guard's are $(0,\pm1)$ and the second guard's are $\pm(sv-u,1)$. The sides at equality at the ideal are the active sides.

If we give up clearance $d$, the active sides allow displacements in $dK$, where
$$K=\{z:g_i\cdot z\ge-1\quad\text{for all active }i\}.$$
The origin is interior. The polygon is bounded: a nonzero recession direction would, for a short motion from the ideal, keep every active inequality satisfied at the ceiling, while the inactive constraints have strictly positive slack. That would contradict isolation. The vertices follow by intersecting pairs of boundary lines.

For a vertex $(dt,dp)$ put $X=dp-u\,dt$ and $B=-dt$. Its change in the clock expression per unit of clearance lost is $qX+B$. Put $f=\{q(p_0-ut_0)-t_0\}$. If $f=0$, the ideal itself is reachable. Otherwise the two neighboring integer clock lines lie at distances $f$ and $1-f$ in this coordinate. Convexity fills every intermediate projected value. The reciprocal of the least clearance loss is the largest of
$$\frac{-qX-B}{f},\qquad \frac{qX+B}{1-f}$$
over all polygon vertices. Take the largest across all ideal points, since any one of them can attain the peak. This explains both pieces of information the forecast needs: the miss to the next real clock and the directions in which the runners can repair that miss.

## A computable large-q cutoff

The polygon is exact locally. To certify the size of its neighborhood, start with $\rho=U_s/2$. Each inactive inequality has slack $\sigma_i>0$ at the ideal. If $-1-\min_{z\in K}g_i\cdot z>0$, reduce $\rho$ to at most $\sigma_i/(-1-\min g_i\cdot z)$. Repeat over all points and inequalities. Then, throughout $0\le d\le\rho$, the active polygon fits every inactive inequality in its assigned lap cell. The core includes speed 1 and the first guard phase is restricted to its single lap, so the positive clearance bounds also stay inside the chosen unit squares.

It remains to rule out a different cell just below the top. At $U_s-\rho$, enumerate all core-safe intervals, preserving singletons. In a core interval $[a,b]$, the second-guard relative lap $j$ is feasible exactly if some $t$ in that interval satisfies $|(sv-u)t-j|\le1-2(U_s-\rho)$. Reduce $\rho$ by halving until all feasible combinations of core laps and $j$ are represented among the ideal cells. This terminates: there are finitely many compact lap cells, and those missing the ceiling have a strictly lower maximum. Within one convex cell two distinct maximizers would imply a segment of maximizers, excluded in the isolated case. Now $q\ge\lceil1/(2\rho)\rceil$ guarantees that the true peak lies in the certified band. The local polygons and the adjacent clock lines then give its exact value.

## Why a finite classification suffices

On a residue class of $q$ modulo the least common multiple of the denominators of $p_0-ut_0$, every fractional miss $f$ is constant. The reciprocal loss is therefore the maximum of finitely many affine expressions $Aq+B$ with rational coefficients. Eventually the term with greatest slope and then greatest intercept wins. For each strictly smaller slope, the winning term strictly exceeds it once $q>(B_{\rm other}-B_{\rm win})/(A_{\rm win}-A_{\rm other})$. Equal slopes are settled by intercept. A common period for both edits is obtained by taking their least common multiple; this period can be larger than the smallest possible winner period.

When the heights agree, zero loss wins over positive loss. With two positive losses, the larger reciprocal wins, and identical leading coefficients give an eventual tie. Using the greater model cutoff and the line intersections gives the class-specific cutoff for the **ordering**. Leading coefficients for each sign individually are asymptotic; their validity at any specific trial can also be checked separately. The exhaustive class audit in this experiment checks both particular peak values by closed interval intersection at the representative it uses.

## Relationship to prior work

Vanshika Jain and Noah Kravitz give a general relative-spectrum treatment in two-dimensional subtori. Section 2.1 partitions integer directions by residue and sector and obtains reciprocal linear corrections to the ideal distance. Their distance convention obeys $D=1/2-P$. After scaling speeds to integers, each edit here follows directions $q(\mathrm{core},u,v)+(0,\ldots,0,1,s)$ in such a subtorus. Our eventual residue law is a specialization of that published structure. The local polygons, the paired edit comparison and its independently scored ledgers make the structure operational for the present question. [Jain and Kravitz, *Relative Lonely Runner spectra*](https://arxiv.org/pdf/2411.12684) · [Published article](https://escholarship.org/uc/item/3mx8w3js)
