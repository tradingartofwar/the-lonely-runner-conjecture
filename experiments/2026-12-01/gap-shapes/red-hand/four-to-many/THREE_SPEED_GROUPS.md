# A third original speed group

Mission Control proposed splitting one million original hands into three compact groups. The four-ninths estimate works. All 22 independent real additions from the [two-group result](MANY_ARBITRARY_ADDITIONS.md) can be retained, and every hand can be red. A second argument covers widely dispersed groups when their three remainders have no modular midpoint.

## The million-hand statements

Let $p=500{,}009$. The original speeds are one million distinct integers in a common physical interval of length strictly less than $p^2$. They occupy three different residue classes modulo $p$. Within a class the available places have spacing $p$ in speed. Add $k$ distinct real speeds, all different from the originals, with $2\le k\le22$, and set $N=1{,}000{,}000+k$.

Under **either** of the following conditions, every red speed $w$ has a positive time $t$ at which $\|(v-w)t\|\ge1/N$ for every other speed $v$.

1. The three groups occupy consecutive places within their respective classes, with sizes 333,334, 333,333 and 333,333 in any order. Any three remainders work. Their starting places may differ subject to the common physical span.
2. None of the three remainders is the midpoint of the other two modulo $p$. The places occupied inside each class and the group sizes may then be arbitrary subject to the overall count and span. In particular all three groups can extend across the entire available range and have internal holes.

The first condition is a convenient example of the width inequality below. The second condition concerns only the three remainders. For labels $c,b,d$, the midpoint test is $b+d\equiv2c\pmod p$. An arithmetic-progression triple has exactly one midpoint when $p>3$, so the second argument still applies to its two outer classes. For three uniformly chosen distinct labels the fraction of unordered triples having a midpoint is $3/(p-2)$, by counting $p(p-1)/2$ distinct progressions.

At the alternative prime $p=350{,}003$, the same million originals and up to 22 additions qualify for **all** choices of three labels and occupied places within the common span $<p^2$. The greater number of original speeds relative to the available places per group suffices here. The hypotheses depend on the modulus used for the original speeds.

## How much room two opposing groups can cover

Use the original proof's coordinates $t=(a+Bj+x)/p$. For an original-class red near the original interval, the choice of $x$ sets the relative spacing within red's class. Varying $j$ then rotates every other group on a $p$-point grid. Its positions move together, with a rotation step depending on its remainder. Let
$$h_c=(\max S_c-\min S_c)/p$$
be the number of steps between the extreme occupied places of class $c$. Interior vacancies are allowed. For $1/N\le x\le X$, that group's phases lie in a circular arc of width at most $h_cX$: the terms from integral $a$ and $Bj$ agree modulo one across the group. Enlarge this arc by one ruler at each end. A nonzero step on the prime grid gives at most
$$D_c=\left\lceil p h_c X+2p/N\right\rceil$$
forbidden choices of $j$. The blocking sets are open, so equality at one ruler is safe. Each low-order newcomer that rotates with $j$ excludes at most $\lceil2p/N\rceil$ choices. Thus red in class $r$ has at least
$$p-\sum_{c\ne r}D_c-k\lceil2p/N\rceil$$
choices after these exclusions, once a suitable $x$ is chosen. The final integer-period shifts used for high-order real additions preserve the other clearances. The rotation count describes surviving choices at this stage of the construction.

For the balanced three groups, $h_c$ is 333,332 or 333,333. With the old cutoff $X=2/(3p)$ each opposing arc has width at most $2h_c/(3p)$, about **four ninths**. At $k=22$, each group excludes at most 222,223 rotations. Before reserving any for newcomers at least 55,563 remain. Since $2p/N<1$, each of the at most 22 rotating newcomers costs at most one choice. This gives **at least 55,541**. Narrowing the range to $X=8/(15p)$ also passes the offset test below and raises this bound to **144,429**.

**A clock that nearly attains one ninth at the wide offset.** Start the three consecutive groups at $0,1,p-1$, respectively, giving the largest group to residue 0. Take red at 0, $N=1{,}000{,}022$, $a=B=1$ and $x=2/(3p)$. Residue 1 erases precisely $j=277787,\ldots,500008$ and residue $p-1$ erases $j=0,\ldots,222221$. Neither set overlaps the other. Each has 222,222 elements, and **55,565** choices of $j$ actually survive the original groups. These are exact phase counts at the specified offset, rather than bounds from replacing a sparse set by its full span. Here adjacent original phases are spaced $x<2/N$, so the forbidden intervals from successive hands overlap and their union fills the enlarged arc. The checker also inspects every original hand at the two transitions between blocked and safe choices.

## When spread can be arbitrary

Sometimes even the largest possible opposing arcs have to leave a common safe rotation. We give the elementary overlap calculation explicitly.

In the cyclic group of $p$ residues let $A$ be an interval of $L$ consecutive points and $B$ the inverse image of another such interval under multiplication by $r$, with arbitrary translations. Suppose $p/3\le L\le p/2$ and $r\ne0,1,-1$. Take $s$ equal to the least absolute representative's magnitude of $r$, so $2\le s\le p/2$. Set $h=\lceil p/(3s)\rceil\le\lceil p/6\rceil$. The circular length of $rh$ is at least $\lceil p/3\rceil$: for $s\ge p/3$ use $h=1$, and otherwise $p/3\le hs<2p/3$.

Now $A\cap(A+h)$ contains at least $L-h$ points. The set $B\cup(B+h)$ contains at least $L+\lceil p/3\rceil$ because the shift of the second interval in its own coordinates is $rh$. A point in both sets lies in $A\cap B$ or in $(A+h)\cap(B+h)$. Counting inside the $p$-point circle gives
$$2|A\cap B|\ge2L+\lceil p/3\rceil-\lceil p/6\rceil-p.$$

For the clock, normalize the rotation step of one opposing class to 1. The relative step of the other is $(d-w)/(b-w)$ in the field modulo $p$, where $b,d$ are the opposing remainders. Distinct classes make this ratio different from 0 and 1. It is $-1$ exactly when red's remainder is the modular midpoint. Each group permits a consecutive interval of at least $p-D_c$ choices in its own rotation coordinates, even if it has holes. Trim both safe intervals to the smaller guaranteed size or to $\lfloor p/2\rfloor$, whichever is less. Their common choices are counted by the lemma.

At $p=500{,}009$, $k=22$, take $X=8/(15p)$. Even a maximal width $h_c=p-1$ leaves at least $L=233{,}337$ safe choices in each of the two coordinates. The lemma leaves at least **25,000 common rotations**. At most 22 further choices go to rotating newcomers, leaving **24,978**. This bound covers each original class when the three remainders have no midpoint. It uses no occupancy or independence assumption about where the two groups block.

For comparison, at $p=350{,}003$ set $X=2/(5p)$. The separate width bounds alone leave at least **69,977** choices after the same reservation at $k=22$, even taking $h_c=p-1$ in both opposing classes. This covers the midpoint as well.

## Choosing the offset and covering a newcomer when it is red

Retain the simultaneous-clearance constant $E_r$, low-order period $B$, and modulus bound $H(C,s)$ from the [preceding proof](MANY_ARBITRARY_ADDITIONS.md). An original-class red up to $p^2/4$ outside the old interval is included in the near-class argument. Original same-class opponents have differences $pc$ with $1\le|c|\le5p/4$, so all are clear throughout $[1/N,X]$ whenever $X\le2/(3p)$.

For added opponents whose phase is independent of $j$, write $c=|v-w|/p$. Integral $c$ is already safe for all offsets when $cX\le1-1/N$. The choice of integer $a$ guarantees $\|ac\|\ge E_k$ for every nonintegral such $c$. Those with $cX\le E_k-1/N$ stay safe. Thus **every** remaining obstacle has $c>(E_k-1/N)/X$. In a positive-width interval $W=X-1/N$, the excluded fraction of offsets from all these obstacles is at most
$$\frac{2k}{N}\left(1+\frac{X}{W(E_k-1/N)}\right).$$
Take this strictly below 1. There is then an $x$ eligible for the rotation arguments above. The high-order phases clear by the same final integer shifts as in the preceding proof. All steps require $p>k$.

For a nearby added red outside every original class, let $g$ denote the number of original groups. Sort the $k-1$ other additions by whether their speed difference from red is at most $T=2p^2$ in magnitude, and call the number in that range $s$. The old argument at time $a/(bp)$ now simultaneously clears **$g+s$** folded class representatives and bounded companion phases, with $b\le H(2p,s)$. Its starting physical clearance for each old hand is at least $E_{g+s}/b$. Taking a third original group costs one additional constraint in this step.

Reserve one ruler and use the remaining physical clearance. With $h_s=H(2p,s)$, write $z_s=E_{g+s}/h_s-1/N$. If $z_s>0$, all bounded and old hands stay safe for a forward interval of width at least $z_s/T$. Each faster companion excludes at most a fraction $(2/N)(1+1/z_s)$. Hence it suffices that for every $0\le s\le k-1$,
$$2(k-1-s)(1+1/z_s)<N.$$
At $p=500{,}009,k=22,g=3$, the maximum left side is below 531,174 and occurs at $s=16$. Simply keeping the old half-clearance window and changing the number of representatives to three gives a bound above $N$ for one split. Using the actual spare clearance closes this gap.

For red at least $p^2/4$ outside the old interval, the [distant-observer proof](MANY_ARBITRARY_ADDITIONS.md) uses only the common physical span and integrality of the old speeds. It applies without change. The exact checker verifies all the numerical conditions across $2\le k\le22$. Thus the conclusions cover red in any original group, red among added hands in those groups, and every other added red. Irrational newcomers are covered by the finite-return lemma in the preceding proof.

## More than three compact groups

There is an asymptotic consequence of the width count. Take $g\ge2$ nonempty, balanced compact groups, meaning sizes differing by at most one, within the same global span and with $N\ge7p/4$. Their labels are arbitrary. Put $n_0=N-k$ and $X=(1+1/(6g))/N$. Each height satisfies $h_c< n_0/g$, and $X\le2/(3p)$. The leading part of the opposing groups' forbidden count is at most
$$pX\sum_{c\ne r}h_c\le p(1+1/(6g))(1-1/g).$$
This leaves more than $5p/(6g)$ rotations before the boundary corrections and rotating newcomers, which together cost $O(g+k)$.

In the offset estimate $X/W=6g+1$. Since $1/E_k=O(k^2)$, the offset loss times $N$ is $O(k+k^3g)$ for sufficiently large $N$ compared with $1/E_k$. For nearby exterior red, $H(2p,s)=O(1+k\log p)$ and $1/E_{g+s}=O((g+k)^2)$, by the estimates in the preceding proof. Writing $D=\max(g,k)$, if $D^4\log p=o(p)$ then $1/z_s=O((1+k\log p)(g+k)^2)$ and the exterior loss times $N$ is $O(D^4\log p)=o(p)$. The far conditions follow from the previous result. The rotation boundary corrections are then also smaller than the available $5p/(6g)$.

Consequently **any prescribed finite number of compact balanced groups and any prescribed finite number of unrestricted real additions work for sufficiently large primes** under the stated density and span. Both counts may also increase slowly with $p$ under the displayed sufficient condition, for example $g=k=\lfloor p^{1/5}\rfloor$. Consecutive places are used here only to bound the heights. Any occupied sets satisfying the same width inequalities receive the same guarantee.

## Replay and remaining boundary

Run `python3 check_three_groups.py` from this directory with assertions enabled. It verifies the uniform inequalities, checks 18,934 translated interval configurations exhaustively for the small primes in its panel, and tests 406 small-clock observer witnesses. Its million-hand replay checks 37 witnesses against all 1,000,021 opponents each, including every one of 22 newcomers in a repeated-slot example. It also checks numerical certificates for four, six and ten compact groups. The earlier two-group verification still passes. These exact rational replays test the implementation; the real-speed claims depend on the proofs.

At the original modulus $500{,}009$, give class 0 just the speeds $0,p$ and put 499,999 consecutive speeds in each of the opposing classes, starting at 1 and $p-1$. For red 0 at $x=8/(15p)$, $a=B=1$, the opponents erase 266,667 and 266,666 rotations respectively, with 33,324 shared. They cover all 500,009 choices. This is an exact failure of that offset; loneliness allows other times.

For a matched small control, use $p=101$ with 67 indices $i$ per group, $0\le i<p$, $i\not\equiv1\pmod3$. At the 201-hand ruler and offset $8/(15p)$ the labels $0,1,100$ leave red 0 **zero** rotations. Keeping every occupied index and changing the labels to $0,1,4$ leaves red 0 **23** rotations. This control illustrates the limits of a fixed offset.

There is a second grid worth testing in the remaining midpoint case. For original red $w$ and opposing labels $w\pm c$, choose $a$ with $ac\equiv(p-1)/2\pmod p$. At $t=(a+pj)/p^2$ all old same-class distances are at least $1/p$, and all old opposite-class distances are at least $(p-1)/(2p^2)$ because their tick numerators have residues $\pm(p-1)/2$ modulo $p$. At the million-plus-22 ruler the latter clears. A newcomer differing from red by $p^2$ erases this whole grid. Establishing an escape for arbitrary newcomers and all original spreads in this midpoint regime remains open in this work. The family results await external mathematical review.

[Exact three-group verification](check_three_groups.py) · [Original-class witness](adaptive_near.py) · [Exterior witness](adaptive_exterior.py)
