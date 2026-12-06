# How much can a fourth class erase from the reciprocal grid?

Fix $p=500009$, $q=p^2$, $N=1000000+k$, $2\le k\le22$. Write $\rho=1/N$. The original one million distinct integer speeds lie within a common interval of length less than $q$ and occupy four residues. Choose an integer red speed $w$ in one of those residues. Two other residues are symmetric about red, with relative labels $\pm c$, and the fourth has relative label $e\notin\{0,c,-c\}$. The $k$ additions are independently chosen distinct real speeds and may include red.

**A sufficient condition for this red.** Suppose at least 464325 originals lie in red's residue, more than $0.476p$ originals lie in each symmetric group, and the fourth group has $m\le38860$ originals. Suppose the original differences can be oriented, by one common change of sign if necessary, to satisfy
$$
-0.04q<d=v-w\le q+23p .
$$
Then red has a time at which all opponents clear $1/N$. The fourth group's speed indices may be arbitrary throughout the original span. These are explicit sufficient conditions for one observer and need to be checked on a four-class clock. The earlier three-class case reductions alone do not establish them on every four-class clock.

## One fourth hand costs about one rotation per weighted row

Use the [reciprocal-grid proof](RECIPROCAL_MIDPOINT.md), retaining its physical-speed absorption period $D$ with $p\nmid D$, anchor $a_0$, and common offset $y\in[\rho,65\rho/64]$. Its invariants among the added hands clear throughout the chosen grid. The times are
$$
 t=(a_0+D(\alpha+pj)+y)/q,\qquad 0\le\alpha,j<p.
$$
For each row with $U=(a_0+D\alpha)\bmod p\ne0$, write $u=U^{-1}$. Give the row weight $\Phi(u)=w(c/u)$, where $w(z)=(1-|z-(p-1)/2|_p/M)_+$ and $M=40000$. The weights are between zero and one, sum to $M$, and vanish outside $0.42\le(cU\bmod p)/p\le0.58$.

For a fourth hand of difference $d$, $Dd$ is an integer prime to $p$. For fixed $\alpha$ its phases visit a uniform $p$-grid as $j$ runs. Usually it can erase at most one choice. A second is possible only when $2p/N>1$ and the fractional part of $d(a_0+D\alpha+y)/p$ belongs to $(1-p/N,p/N)$. As $\alpha$ varies, these centers themselves visit a translate of the uniform $p$-grid. Thus there are at most
$$
 J=\max\bigl(0,\lceil 2p^2/N-p\rceil\bigr)\le9
$$
double-hit rows. The fourth hand costs at most $M+J$ weighted choices in total. This applies equally to an absorbed newcomer with $Dd$ integral and prime to $p$. An absorbed newcomer with $p\mid Dd$ but $q\nmid Dd$ can erase at most $\lceil2p/N\rceil$ entire rows. The high-order additions clear by the previous integer-period return.

## Count the available choices before spending this budget

As in the three-class proof, fold the $+c,-c$ groups into signed frequencies $f=d,-d$ respectively and slots $h=(f-c)/p\bmod p$. Let $A$ consist of those slots for which every signed frequency is at least $0.161q$, and $C$ of those for which every signed frequency is at most $-0.161q$. Empty slots qualify in both. At most 100502 original speeds in a given residue have $d<0.161q$ by the oriented span. Discard those and all hands in the opposite class when lower bounding each favorable set.

If the symmetric original populations are $n_+,n_-$, this gives $|A|\ge p-100502-n_-$ and $|C|\ge p-100502-n_+$. Each original population is at least 238005, and their combined population is at most $535675-m$. Consequently one may trim $A,C$ to sizes $a,b$ with
$$
a+b=263339+m,\qquad \ell=101837+m\le a,b\le h=161502.
$$
Indeed the two displayed population lower bounds on their sizes both lie in $[\ell,h]$, and sum to at least $\ell+h$. It follows that $ab\ge\ell h$. Put $z=(a+b)/2$.

The two critical slots in a row are $H,H-u$. The three-class sign estimates still apply whenever $H\in A$ and $H-u\in C$. There are $K(u)=|A\cap(C+u)|\le z$ such choices. The only change to protection of red's own class is a sharper use of the direction of motion. Its differences are $pv$ with $-0.04p<v\le p+23$. For $v<0$, the drift of $v(U+y)/p$ is bounded by $0.04(65\rho/64)$, which is harmless even from a base distance $1/p$. For $v>0$ with $vU\equiv1\bmod p$, its movement increases its initial positive distance. For $vU\equiv-1\bmod p$ the residue is $v\equiv-u\bmod p$. Excluding
$$
\mathcal B=\{1,\ldots,8000\}\ \cup\ \{p-23,\ldots,p-1\}
$$
ensures every positive $v$ in this case satisfies $v\le0.984p$. The lift $2p-u$ exceeds $p+23$. The original proof's inequality $1/p-0.984(65\rho/64)>\rho$ applies. Multiples of $p$ and base distances at least $2/p$ are already clear as in that proof.

The [same Kloosterman bound](RECIPROCAL_MIDPOINT.md) gives $|\widehat{\Phi}(t)|\le2\sqrt p$ off frequency zero. Parseval for centered indicators gives $\sum_{t\ne0}|\widehat{\mathbf1_A}(t)|^2=p\,a(1-a/p)$, and likewise for $C$. By Cauchy–Schwarz,
$$
 \sum_u\Phi(u)K(u)
 \ge \frac{Mab}{p}-2\sqrt p\sqrt{a(1-a/p)b(1-b/p)}
 \ge \frac{M\ell h}{p}-1416z(1-z/p).
$$
The second inequality uses the arithmetic mean bound on each pair of factors and $\sqrt p<708$.

The largest possible $\sum_{u\in\mathcal B}\Phi(u)$ over all $c\ne0$ equals $V=28831942/40000$. This is a finite integer calculation independent of the clock's speeds. Write $u=3^i$ modulo $p$. The verifier checks the powers enumerate every nonzero residue. The required numerator vector is the cyclic convolution of the indicator of $3^i\in\mathcal B$ with the integer tent $M w(3^i)$. Pack the two integer vectors into base $10^9$, multiply, and add the two linear-convolution entries per cyclic index. Each coefficient is at most $8023\cdot40000<10^9$, so there are no carries. The [checker](check_fourth_grid_erasure.py) computes the whole vector with exact decimal-integer arithmetic and directly recomputes its maximum at its attaining label. Removing the excluded rows thus costs at most $Vz$ weighted choices. Each additional whole-row blocker costs at most $z\lceil2p/N\rceil$.

The final lower bound is
$$
 \frac{M\ell h}{p}-1416z(1-z/p)-Vz-m(M+J)
 -k\max\{M+J,z\lceil2p/N\rceil\}.
$$
It exceeds 5990 even at $m=38860$ for every allowed $k$, with the minimum at $k=17$. This bound decreases up to that endpoint. Its positive slope from $M\ell h/p$ is below 13000, whereas the fourth-group cost increases by at least 40000 per hand. The remaining terms are nonincreasing since $z<p/2$. At $m=38861,k=17$ the bound no longer gives a positive guarantee. That is a limitation of the estimate. The finite-return shift now handles all high-order additions.

At the certified limit, take original populations $464325,238005,258810,38860$ in labels $0,1,p-1,2737$ respectively, with red 0. In each class of size $a$, occupy its lowest $\lfloor a/2\rfloor$ and highest $\lceil a/2\rceil$ indices among $0,\ldots,p-1$. Add $q,2q,\ldots,22q$. The reciprocal time $96003648033921/32001856035712228096$ clears all 1000021 opponents by at least $129/128$ rulers, with equality at speed $q$. The checker verifies the minimum directly.

## A fourth class can erase the entire previous grid

Use red 0, the 499989 middle speeds $ip$ for $-249994\le i\le249994$, and the two speeds $1,-1$. Fill the fourth class with every $2+ip$ for $-250004\le i\le250004$. This gives one million distinct original speeds of common span less than $q$. Add $q,2q,\ldots,22q$. On any reciprocal row used by the earlier proof, $U/p\in[0.42,0.58]$. Therefore $2U\bmod p$ has a signed representative of magnitude at most $0.16p$. For every $j$, the fourth class fills all $p$ slots of its remainder. One of its hands attains that signed base numerator modulo $q$. Its displacement has magnitude at most $(1/2+2/q)\,65/(64N)$. Hence its final phase distance is below $0.414/p<1/N$. This erases **every** pair on the previous grid at **every** allowed offset. The conclusion concerns that grid and does not rule out other lonely times.

For an exact matched comparison, keep every original index and change just the fourth residue from 2 to 3. Use $y=1/N$, $D=a_0=1$, and the row $U=(p-3)/2=250003$, with inverse $166669$. As $j$ varies the numerator ranges over $U+pj$, up to cyclic relabeling. The counts on this row are

| Hands checked at the final ruler | Safe choices among 500009 |
| --- | ---: |
| Middle, symmetric pair and all 22 additions | 500008 |
| Same clock plus full fourth residue 2 | 0 |
| Same clock plus full fourth residue 3 | 166673 |

For label 3 the time $41671416805001189/250014500279001782$ gives nearest clearance exactly $1/1000022$. The verifier checks all 1000021 opponents directly. When counting the whole row it evaluates both critical slots for every rotation. All other fourth slots start at least $1/p$ from zero and drift by less than $0.255/p$. All nonzero middle phases start at least $1/p$ from zero and drift by less than $0.255/p$ as well. The 22 additions have phases $i/N$ modulo one. These two matched clocks have the same population, the same occupied speed indices and the same added speeds.

Both matched clocks have a simple escape outside this grid. Set $j=100001=\lfloor p/5\rfloor$ and $t=(j+1/N)/p$. The fourth-group positions have centers near $2/5$ or $3/5$ and deviate by at most $1/4+3/(pN)$. The original middle speeds $ip$ have phases $i/N$, so $i=1$ attains exactly one ruler. Each newcomer $iq$ has phase $ip/N$ modulo one. Since $2p=N-4$, even indices give distance $2i/N$, and odd indices give $1/2-2i/N$. Direct calculation on both clocks confirms that red's nearest gap at this common time is exactly $1/N$.
