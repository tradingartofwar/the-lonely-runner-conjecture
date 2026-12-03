# What can a fourth group erase?

**Follow-up.** The [two-prime construction](TWO_PRIME_OPENINGS.md) now covers all four remainder labels, populations, and occupied places at these parameters, including four large consecutive classes.

Take one million distinct original integer speeds in a common interval of length strictly less than $p^2$, with $p=500009$. Three original residue labels modulo $p$ are $r-c,r,r+c$, with $c\ne0$. The fourth is $r+\tau c$, where $\tau\notin\{0,1,-1\}$. Between 2 and 22 new speeds can be any distinct real numbers different from the originals. Set $N=1000000+k$. Each observer is entitled to its own time.

**All-red result.** If the middle class $r$ contains at most 352,324 originals, **499,918 of the 500,006 possible fourth remainders** work with every distribution and placement of the other originals in these four classes. For each red hand $w$, old or added, there is a positive time $t$ with $\|(v-w)t\|\ge1/N$ for every other hand. In particular four groups of 250,000 work, with holes anywhere in all four groups. The fourth class can also fill all $p$ of its available places. The middle limit applies to the distinguished class $r$, not to the fourth class. All four original classes are nonempty.

The exact label rule is short. Form the three residues $\tau-1,\tau,\tau+1$. If **none** is zero or of the form
$$
 \pm a/b\pmod p,\qquad a,b\ge1,\quad \gcd(a,b)=1,\quad a+b\le9,
$$
the result applies. The 88 remaining fourth remainders do not pass this particular test. This is a sufficient condition for the clock theorem. The count is exact for the test and the denominator is the number of choices of the **fourth label** once the symmetric triple is fixed.

Even for a fourth remainder outside this test, a [separate all-red argument](SPARSE_FOURTH.md) covers all four-label patterns when any one class has at most 236 originals, with no spread or population condition on the other three.

There are two further results. A [matched pair of clocks](FOURTH_GRID_ERASURE.md) shows that a fourth group can erase the entire earlier reciprocal grid, yet the same hand can have exactly one ruler on a different time grid. A [finite Fourier test](FINITE_FOURIER_GROUPS.md) handles four general residue labels with arbitrary populations and placements when certain short integer relations are absent. Its fraction of qualifying label sets has a different denominator.

## A reusable two-interval test

On a circle with $p$ grid points, consider the pair of positions $(j,sj)\bmod p$, for $j=0,\ldots,p-1$. Require both positions to land in specified circular intervals, each of length $0.11$ turns. The starts may be arbitrary and unrelated. Each interval contains $L=\lfloor0.11p\rfloor=55000$ consecutive grid points. We require at least 45 joint choices because at most 44 will be spent on individually rotating newcomers.

Translations of the first interval just translate the second-coordinate positions. It suffices to test the circular distribution of
$$
 V_s=\{0,s,2s,\ldots,(L-1)s\}\pmod p
$$
against every block of $L$ consecutive points. For nonzero $s$, write these $L$ distinct values in increasing cyclic order $v_i$, extending by $v_{i+L}=v_i+p$. The exact test is $v_{i+45}-v_i\le L$ for every $i$. Indeed, a block starting just after $v_i$ then contains at least 45 values; any other start is either such a start or can be moved back to one without gaining points. Conversely an excessive gap exhibits a block with fewer than 45. Slope zero fails.

The [checker](check_fourth_openings.py) covers all 500,009 slopes in two steps. For $a=1,\ldots,11$, divide the first interval into progressions of step $a$. Set $d=|as|_p$, the smaller circular distance to zero, and skip $d=0$ or $d>L$. A run of $u=\lceil p/d\rceil$ successive terms in one progression has cyclic gaps at most $d$ in the second coordinate, so any block of length $L$ contains at least $\lfloor L/d\rfloor$ of them. Using disjoint runs gives the sufficient count
$$
 a\left\lfloor L/(au)\right\rfloor\left\lfloor L/d\right\rfloor.
$$
This proves 499,504 slopes directly. For the remaining 505 the checker sorts $V_s$ and checks all the cyclic gaps above. The 55 failing slopes are exactly zero and the signed fractions with $a+b\le9$. Testing this finite list against $\tau-1,\tau,\tau+1$ gives the reported 499,918. This is a finite, reproducible part of the proof at the specified prime. It ranges over slopes and grid slots, independently of any runner speeds or sample clocks. Reversing a coordinate or multiplying both steps by a common nonzero residue preserves the count.

## How the observer uses the two intervals

Write $q=p^2$, $\rho=1/N$. A newcomer at least $q/4$ beyond the original interval is covered by the [far-observer proof](MANY_ARBITRARY_ADDITIONS.md). A nearby red outside all original classes, including a noninteger red, is covered by the [nearby exterior calculation](THREE_SPEED_GROUPS.md) with four class representatives. For the latter, for $s=0,\ldots,k-1$ the checker verifies $z=\eta(4+s)/H(2p,s)-\rho>0$ and $2(k-1-s)(1+1/z)<N$. This leaves integer red in an occupied class within distance $q/4$ of the original interval.

As before, apply absorption to the added physical differences $v-w$. This yields a period $B$ prime to $p$. Dilation by $B$ makes the low-order differences integral. A final shift of physical time by an integer multiple of $B$ clears the remaining high-order differences, including irrational ones, while preserving every original and low-order phase. The [finite-return proof](MANY_ARBITRARY_ADDITIONS.md) also supplies the common initial integer $a$ and offset windows below. For any fixed admissible offset, each low addition that still rotates with $j$ blocks at most $\lceil2p/N\rceil$ choices. Thus at most $k\lceil2p/N\rceil\le44$ of the 45 guaranteed choices are needed.

### Red in either outer class or in the fourth class

Use times $(a+Bj+x)/p$ with $1/N\le x\le33/(32N)$. An original in red's class has relative speed $ph$ with $1\le|h|\le5p/4$, so $|h|x$ stays between $\rho$ and $1-\rho$. For the low additions independent of $j$, the previous offset argument gives excluded fraction at most $2k\rho(1+33/(\eta(k)-\rho))<1$. Choose a common permitted $x$.

Across the entire original speed interval the physical drift $(v-w)x/p$ ranges over an interval of length less than $px$. Therefore there is one closed circular interval $I$ of length $0.48$ of starting phases safe for **every** original drift: enlarge the drift interval by one ruler at each end and avoid its negative. The available length is at least $1-px-2\rho>0.48$. The interval can depend on the clock and red.

If red is outer, the two other labels of the triple have relative steps $g$ and $2g$, where $g=c$ or $-c$. We need $z=g(a+Bj)/p$ and $2z$ in $I$. The inverse image of $I$ under doubling consists of an interval of length $0.24$ in each half-period. Over any interval of length $0.48$, deleting $0.02$ from a half-period leaves overlap of at least $0.22$. There are at most two pieces of overlap, so one is an interval of length at least $0.11$. For the fourth class independently select a length-$0.11$ subinterval of $I$. The ratio of the two rotation steps is $\tau+1$ or $1-\tau$. The two-interval count applies.

If red is in the fourth class, let $z=-\tau c(a+Bj)/p$ and $s=c(a+Bj)/p$. The three old starting phases are $z,z+s,z-s$. Ask that $z$ be within $0.055$ of the center of $I$ and $s$ within $0.055$ of zero. All three then lie in $I$, whose half-width is $0.24$. The two required intervals each have length $0.11$ and their slope ratio, in the order $(s,z)$, is $-\tau$. Both arguments also cover an added red in the stated class.

### Red in the middle class

Use the [missing-speed denominator proof](MIDPOINT_FOLDS.md), restricting its first range to $1\le b\le185000$ and its second range to $250005\le b\le430000$. For the first range require both $w\pm pb$ to be vacant. For the second exclude multiples of $b$ in the original same-class relative quotients $h=(v-w)/p$, and exclude any added relative magnitude $pmb$ for $1\le m\le4000$. Exactly 364,996 denominators are available before exclusions. Each original middle opponent costs at most one, since $|h|\le5p/4$ and the first range, the second range, and twice the second range are disjoint. Each added opponent costs at most 576 across both ranges by the divisor bound in the preceding proof. An original red has at most $352324-1$ middle opponents and $k$ added opponents; an added red has at most 352324 middle opponents and $k-1$ added opponents. In either case a denominator survives.

Use $t=(Bj+a/b+x)/p$. For a first-range denominator use the smallest admissible $b$, with $1/(2bN)\le x\le X=33/(64bN)$. For a second-range denominator use $0\le x\le X=1/(100bp)$. The earlier proof makes every original in red's class safe and supplies a suitable $x$ for the low additions independent of $j$. Restricting the ranges preserves its same-class drift and offset inequalities.

Reflect the signs of the $-c$ original differences. This leaves their distances to red unchanged. They and the $+c$ originals now give one set of signed speeds in residue $c$. The fourth group gives a second set in residue $\tau c$. For either set of diameter $D$ in physical speed, multiply the phases by $b$. Across the set, the starting phases then agree at $x=0$ and the spread at positive $x$ is at most $Dbx/p$. A sufficient condition for the unfolded phases to clear $\rho$ is for the entire folded arc to clear $b\rho$. The forbidden interval length is at most $DbX/p+2b\rho$.

For the reflected pair, $D\le5q/2$ for a nearby red. In the first range with $b>k+1$, all of the first $k+1$ denominators were occupied. One of those occupants is original. This improves the bound to $D\le2(q+(k+1)p)$. The single fourth group has $D<q$ by the common span. Substituting the three bounds (small first-range $b$, larger first-range $b$, and the second range) leaves each set a closed safe interval of length at least $0.11$ at every allowed $k$. The [exact checker](check_fourth_openings.py) verifies the inequalities. The two folded rotations have nonzero steps in ratio $\tau$ as $j$ varies. Their translations can differ. The witness program checks the two symmetric classes separately; every rotation clearing the reflected combined arc also clears both of those individual arcs. The two-interval test gives at least 45 common choices anyway. Reserving the individual rotating additions and then applying the final period shift completes the proof for this red.

## Reproduction and boundary

Run `python3 check_fourth_openings.py` in this directory. Alongside the uniform proof checks it verifies 43 exact witnesses directly against all opponents. These include every one of 22 newcomers on a balanced fully dispersed clock and a second clock with all 500,009 possible fourth places occupied and the middle population exactly at 352,324. Rational examples exercise the implementation; real speeds are covered by the finite-return argument. The result awaits external mathematical review.

A next test is the fourth remainder $\tau=2$. Its synchronization erases the earlier paired grid in the matched example. A different time works there. The question is which such alternative can be guaranteed across arbitrary placements and observer roles for this short relation. This note does not give a full four-class theorem for those labels.

[All-red witness construction](fourth_openings.py) · [Exact two-interval test and verification](check_fourth_openings.py) · [Earlier three-class result](RECIPROCAL_MIDPOINT.md)
