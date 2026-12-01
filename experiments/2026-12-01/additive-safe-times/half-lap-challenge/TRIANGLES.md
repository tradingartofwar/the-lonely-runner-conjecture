# A sharp two-time guarantee for two infinite families

When the retained speeds are $(a,b,a+b)$, the lowest possible two-time score is **$9/20$**. When the retained speeds form an arithmetic progression, the lowest possible score is **$16/35$**. Both bounds hold for a stationary observer, positive integer speeds, and every distinct positive integer addition. Both exceed the $2/5$ needed to certify an opening. These are computer-assisted proofs with finite, reproducible checks. The two-time question for arbitrary triples remains open here.

| Retained speeds in an extremal race | Added speed | Two old-safe times | Exact pair score | Actual peak clearance of the full race |
| --- | ---: | --- | --- | --- |
| $(1,4,5)$ | 3 | $7/10,\;9/20$ | $9/20$ | $2/9$ at $4/9$ |
| $(5,6,7)$ | 2 | $4/35,\;4/35$ | $16/35$ | $1/4$ at $1/4$ |

The listed cases and their common positive integer multiples are the only equality cases in their respective families, with the designated added speed fixed as shown. The first pair puts speed 3 at distances $1/10$ and $7/20$ from zero. In the second row, speed 2 is $8/35$ away at $4/35$, when speeds 5, 6 and 7 have distances $3/7$, $11/35$ and exactly $1/5$. This endpoint is a qualifying time.

**What the score tells us.** Let $A$ be the closed set of times when all three retained speeds are at least $1/5$ from zero. Write $\|x\|$ for distance to the nearest integer and
$$M_w=\max_{s,t\in A}\|w(s+t)\|.$$
At least one of $s,t$ puts the added runner at least $M_w/2$ away, by the triangle inequality. Thus the sum family always gives a qualifying instant with the added runner at least $9/40$ away, and progressions give at least $8/35$. The sharpness proved here pertains to $M_w$.

![One safe region consists of two small triangles. Their sums cover 173/192 of the two-phase square at clearance 5/24.](triangle-sums.svg)

## How a planar area bound controls the actual clock

In the sum family take $0<a<b$ with $\gcd(a,b)=1$ and use phase coordinates $(x,y)=(at,bt)$ modulo one. The three runner positions are $x,y,x+y$. For a primitive progression $(b-a,b,b+a)$ use the same coordinates, with runner positions $y-x,y,y+x$. In both models the coefficients of $x$ have magnitude at most one. Let $P_r$ consist of all points in the unit torus where the three distances reach at least $r$. A planar point may be independent of the actual race clock. The following argument relates the two exactly.

1. At any fixed height $y$, the orbit $(at,bt)$ has $b$ horizontal positions spaced exactly $1/b$ apart. Indeed, the $b$ times at that height differ by multiples of $1/b$ and multiplication by $a$ permutes the residues.
2. Choose a point $z$ uniformly on the phase torus. Round it horizontally to its nearest orbit point $z'$. The shift has absolute value at most $1/(2b)$. Uniform $z$ induces uniform time on the orbit because at each height the $b$ points have equal-width horizontal cells.
3. If $z=p+q$ with $p,q\in P_r$, distribute the rounding shift equally between $p$ and $q$. Next put the first summand on the orbit by a further horizontal shift of at most $1/(2b)$, compensating with the opposite shift on the second. The second summand is now also on the orbit, since the orbit is a subgroup and their sum is $z'$. Each original summand has moved horizontally at most $3/(4b)$. Each of the three distances changes by at most that amount.
4. It follows that whenever $r-3/(4b)\ge1/5$, the clock fraction covered by $A+A$ is at least the area of $P_r+P_r$. Primitivity ensures a unique time modulo one for each point of the orbit. For every integer $w>0$, the times with $\|wt\|\le M$ have length $2M$ for $0\le M\le1/2$. Consequently $M_w\ge\mu(A+A)/2$.

Take $r=5/24$. The required inequality holds for **every $b\ge90$**, including equality at $b=90$.

### Calculating the area

For the sum family $P_r$ is the union of a triangle $T$ and its reflection $-T$. The vertices of $T$ are $(r,r)$, $(1-2r,r)$ and $(r,1-2r)$. Thus $P_r+P_r$ comprises $2T,-2T$ and the difference hexagon $T-T$, wrapped around the unit square. Before wrapping the hexagon is given by $\max(|x|,|y|,|x+y|)\le1-3r$. At $r=5/24$ all polygon edges lie on horizontal, vertical or descending diagonal grid lines in units of $1/24$. Split each grid square along its descending diagonal. Membership is constant in each open half-cell; testing the barycentre decides its area exactly. Of the 24 rows, 18 contain 44 covered half-cells each, 4 contain 48 and 2 contain 27. The area is therefore $1038/1152=173/192>9/10$. The clock bound gives $M_w\ge173/384>9/20$ for all normalized $b\ge90$.

For progressions we used an inner bound. Retain every closed square on a $240\times240$ grid on which $y-x,y,y+x$ are all safe at $5/24$. Linear forms attain their extremes at corners, so the test uses integers only. For every pair of retained squares their sum is a two-by-two block of grid squares modulo one. The union contains **53,756 of 57,600** squares. Its area is at least $13439/14400$, greater than both $9/10$ and $32/35$. This gives $M_w>16/35$ on the large-parameter range. A finer 480-grid gives $215516/230400$ as a cross-check. [Exact area checker](torus_area.py)

## Finite remainder and rescaling

There are 2,455 coprime pairs $1\le a<b<90$ in each family. We generated closed intervals of old-safe times and their sums modulo one. If the coverage exceeded twice the proposed score, every added speed passed immediately. Otherwise we examined each positive integer speed below an explicit cutoff, including speeds already in the core for the rescaling step. If a component of the sum set covers length $L>0$, every $w\ge\lceil1/L\rceil$ reaches a half lap somewhere in it. Endpoints count on either side of the cutoff. [Finite checker](small_cores.py)

A separate implementation determined safety on every open cell and endpoint, counted coverage by sweeping interval differences, and measured separation of the added runner’s phase intervals directly. Symmetry of $A$ makes maximum phase separation equal to $M_w$. Its looser large-speed cutoff uses twice the length of a single old-safe interval. All 2,455 pairs per family were checked again. At the final sharp targets, 20 sum-family cores required individual checks (261 phase diameters), and 13 progression cores required them (90 phase diameters). In both families the only distinct-speed minimizer is the one in the table. Including added speeds equal to a retained speed, the minimum is $2/5$ in both families. [Independent checker and equality tests](verify_triangles.py)

To restore an arbitrary core dilation $d$, write $g=\gcd(d,w)$, $k=w/g$ and $m=d/g$. If $S=A+A$ for the primitive core, the new sum set is exactly the multiplication-by-$d$ preimage of $S$. Any pair of summands can be lifted, and one lift can be shifted by $j/d$ to realize every lift of the sum. The added runner's available phases are precisely the multiplication-by-$m$ preimage of $kS$, since $\gcd(k,m)=1$. For even $m$ they contain $1/2$ because $0\in S$. For odd $m$ the best score is
$$\frac12-\frac{1/2-M_k}{m}.$$
Indeed the lifted phase closest to $1/2$ is $1/m$ times as far from it as the original phase closest to $1/2$. When $m=1$ the original distinct-speed result applies. For odd $m\ge3$, even allowing $k$ to equal a retained speed gives at least $1/2-(1/2-2/5)/3=7/15$. This is strictly above both sharp minima. It proves the equality classification for all speeds.

For example, $(3,6,9)$ with addition 2 has $m=3,k=2$. Its score is exactly $7/15$; old-safe times $1/15$ and $1/5$ attain it. This is why deleting a common factor from the three retained speeds alone would change the question.

## Transfer and the failed stronger guess

The [frozen design](TRIANGLE-TEST.md) predicted a $9/20$ bound on progressions, using the same clearance, cutoff and rounding principle as the sum family. The 240-grid test passed. Its conservative square test on the sum family itself covers only $6419/7200<9/10$; for that family the exact triangle calculation supplies the needed bound. After the transfer we explored the stronger progression target $7/15$ suggested by the rescaling example. The 480-grid clears that target for large primitive parameters. The actual small race $(5,6,7)$ with speed 2 defeats it with $16/35$. The smaller value is the sharp answer. The progression family was chosen before its area and finite remainder were computed in this study. Earlier project panels contain individual examples from both families.

The conventional five-runner existence problem has an established proof, and arithmetic-progression speed families have prior literature. Our quantity is the added runner's maximum displacement at sums of two safe times. The literature check did not identify these two sharp bounds for that quantity, and does not establish priority. [Bienia et al.](https://www.sciencedirect.com/science/article/pii/S0095895697917706) · [Pandey](https://dml.cz/handle/10338.dmlcz/140683) · [Perarnau and Serra survey](https://arxiv.org/abs/2409.20160)

The next target is the first relation that resists this method. Apply the same area-to-clock comparison to triples $(a,b,pa+qb)$ across low integer coefficients. Record which relations have a large enough planar sum set before running the one-clock checker. A planar lower bound below the cutoff leaves a family unresolved; an actual phase diameter below $2/5$ would refute the general two-time rule. The earlier track-order question remains bookmarked in the research handoff.
