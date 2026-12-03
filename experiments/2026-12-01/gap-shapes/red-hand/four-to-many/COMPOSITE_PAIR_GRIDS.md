# What can erase a composite pair-sum grid?

Fix one red hand in an integer clock with $N\ge2$ hands. Let $D$ be the positive absolute speed differences of its opponents, counting multiplicities if helpful. For a proposed denominator $q$, the time $a/q$ qualifies exactly when
$$
 N\min_{d\in D}|ad|_q\ge q,
 \qquad |z|_q=\min(z\bmod q,(-z)\bmod q).
$$
The weak inequality keeps isolated times at one ruler. A pair with $d+e=q$ has identical forbidden numerator sets because $e\equiv-d\pmod q$. The results below quantify how much coverage the other speeds can supply. The grid can also be applied to an independently chosen denominator; that use does not require an actual speed pair.

## An exact count through twice the number of hands

Reducing $a/q$ to lowest terms partitions its numerators into disjoint layers indexed by $s\mid q$. On layer $s$ the new numerators form the units $U(s)$ modulo $s$. The layer $s=1$ is always blocked. If $s\le N$, layer $s$ succeeds in its entirety when no speed difference is divisible by $s$, since each nonzero tick is at least $1/s$. A divisible difference blocks all of it.

For $N<s\le2N$, absence of zeros leaves just two obstructing ticks, $+1,-1$. At $s=2N$, tick 2 is exactly one ruler and is safe. Only a unit difference $d$ can hit either bad tick on this layer, spoiling exactly $a\equiv\pm d^{-1}\pmod s$. Two unit differences have equal forbidden pairs precisely if they agree up to sign modulo $s$, and otherwise their pairs are disjoint. Consequently the number of good numerators on layer $s$ is
$$
 G(s)=\begin{cases}
 0 & \text{if some }s\mid d,\\
 \varphi(s)&\text{if no }s\mid d\text{ and }s\le N,\\
 \varphi(s)-2\#\{\{\pm d\}\bmod s: d\in D,\ \gcd(d,s)=1\}
  &\text{if no }s\mid d\text{ and }N<s\le 2N.
 \end{cases}
$$
Hence for $q\le2N$ the exact number of surviving choices among $0\le a<q$ is $\sum_{s\mid q}G(s)$.

For any larger $s$ there is also a per-opponent formula. Set $t=s/\gcd(d,s)$. The reduction $U(s)\to U(t)$ is surjective, with uniform fibers, and multiplication by $d/\gcd(d,s)$ permutes $U(t)$. A speed of reduced period $t=1$ blocks every numerator. For $t>1$ it blocks a fraction $2\#\{1\le h<t/N:\gcd(h,t)=1\}/\varphi(t)$. Adding those fractions gives an upper bound; overlap between different opponents then depends on the positions of their forbidden residues.

## Exactly what closes a short composite denominator

Suppose $q$ is composite, $N<q\le2N$, and no $q\mid d$. Then the whole $q$-grid fails **if and only if** both conditions hold.

1. All $\varphi(q)/2$ signed unit classes modulo $q$ occur among the differences.
2. For *each* prime $P\mid q$, some difference is divisible by $q/P$.

Indeed each proper divisor of $q$ is at most $N$ and divides one of the maximal proper divisors $q/P$. Two different maximal divisors have least common multiple $q$. Thus no opponent can cover two of these required divisibility conditions. The corresponding opponents are nonunits; the first condition needs at least $\varphi(q)/2$ other opponents. This lower bound of $\varphi(q)/2+\omega(q)$ distinct opponents is attained as a covering problem at the given radius by taking signed unit representatives and one speed $q/P$ per prime factor. Here $\omega(q)$ counts distinct prime factors. If the clock has fewer opponents, a numerator must escape.

When two **distinct** opponents of positive magnitudes $d,e$ satisfy $d+e=q$, at least one additional opponent beyond that bound is required to close the grid. Their signed unit class, if any, is duplicated, and for a nonunit pair each divisibility test has the same outcome on both. This extra requirement is sharp over possible generating pairs, by adjoining $q-1$ to the representatives containing 1. For a particular prescribed nonunit pair the waste can exceed one.

## The generating pair can coexist with complete coverage

For any odd prime $R\ge5$, take $q=3R$, $N=(q+1)/2$, stationary red and
$$
 D=\bigl(\{1,\dots,N-1\}\setminus\{6\}\bigr)\cup\{q-1\}.
$$
Here $1+(q-1)=q$ and no opponent has a difference divisible by $q$. Every signed unit class is represented by an integer up to $N-1$. The deleted 6 is a nonunit. The speeds 3 and $R$ block all proper layers. Thus the pair's entire grid fails. On the *same clock*, the pair $1+(N-1)=N$ provides $t=1/N$, with nearest clearance exactly one ruler. The example gives a fixed-red obstruction to choosing a single pair by its own duplication.

For $R=5$, this is red zero and differences $1,2,3,4,5,7,14$. Change just 5 to 8. All primitive fifteenths remain blocked, but the four numerators $3,6,9,12$ survive because the order-5 layer opens. Counting only coprime numerators would miss this escape.

## A residue construction for all red hands with unbounded speed spread

Let $q=PR$ be a product of two different odd primes. Take $N\ge\lceil q/2\rceil$ distinct unit residues modulo $q$. Each speed may be an arbitrary independent integer lift of its residue, subject only to the chosen labels; a common real translation is also harmless. Choose the unit $x$ by $x\equiv1\pmod P$ and $x\equiv-1\pmod R$. At $a/q$ with $a\equiv xw^{-1}\pmod q$, the red label $w$ lands at tick $x$, and all other hands occupy distinct unit ticks. Both $x-1$ and $x+1$ are nonunit ticks. Every red therefore gets clearance at least $2/q\ge1/N$, independently of the magnitudes of the speeds. For $q=35$ one can choose $x=6$. Its neighboring ticks are 5 and 7. Using all 24 unit labels gives every observer a gap of exactly $2/35$ at its chosen time.

More generally pick $2L$ distinct primes greater than $L$, put $q$ equal to their product and assign a different prime $P_h$ to each nonzero integer $-L\le h\le L$. The Chinese remainder theorem supplies $x\equiv-h\pmod {P_h}$ for every $h$. Then $x$ is a unit, and $x+h$ a nonunit for all these offsets. Any $N$ distinct unit labels with $N\ge\lceil q/(L+1)\rceil$ now get at least $(L+1)/q$ at their respective times. Choosing primes larger than $4L$ ensures that $\varphi(q)>q/2$, so this provides nonempty families for every $L$. The chosen $q$ serves as a sufficient grid and need not itself divide a speed-pair sum for every observer. The result reuses elementary CRT and unit-group facts; it establishes a structured family and carries no claim of priority.

## Choosing an actual generating pair for every observer in a lift family

For an explicit subfamily the CRT time belongs to an identifiable speed-pair grid. Let $Q=7P$, where $P$ is any odd prime other than 7. Choose $W$ among the units modulo $P$. Occupy all six nonzero residues modulo 7 above every label in $W$, so $N=6|W|$. Require $N\ge\lceil Q/2\rceil$; the full $W=U(P)$ always works. Choose all speeds in residues $1,2,4$ modulo 7 below all speeds in residues $3,5,6$. For instance, all the first speeds can be negative and all the others positive, with independent unbounded integer lifts subject to these signs. The two blocks are the squares and nonsquares modulo 7.

For red speed $w$, choose the two opponents $v_1,v_2$ with the same label as $w$ modulo $P$ and labels $3w,6w$ modulo 7. Both cross to the other physical block, since 3 and 6 are nonsquares. Also $v_1+v_2\equiv2w\pmod Q$ because $3+6\equiv2\pmod7$. The differences $v_1-w,v_2-w$ have the same sign, so their absolute magnitudes $d,e$ satisfy $Q\mid(d+e)$. Choose the positive unit $a$ as in the preceding CRT construction. The qualifying time $a/Q$ is exactly $[a(d+e)/Q]/(d+e)$ with integer numerator. This identifies a generating pair before examining any actual speed magnitudes. All $N$ red choices on two such clocks are checked directly, including negative lifts of more than 50 digits.

Run `python3 check_composite_pair_grids.py`. The checker compares the layer formula against 38,929 actual clock/grid counts, replays the erased and rescued denominators, and checks every observer on the stated $q=35$ examples and the $q=1155$, $L=2$ full-unit example.
