# Every four-class million-hand clock

Let $p=500009$, $q=p^2$. Take one million distinct integer speeds in a common interval of length strictly less than $q$, occupying exactly four residues modulo $p$. Add $2\le k\le22$ distinct real speeds, all different from the originals, and put $N=1000000+k$, $\rho=1/N$. For each red speed $w$ there is a positive time $t$ with $\|(v-w)t\|\ge\rho$ for every opponent $v$. The norm is distance to the nearest integer, in turns.

**All four remainders, populations and choices of occupied places are allowed.** This includes the previously unresolved synchronized labels $-1,0,1,2$ with all four groups large and dispersed. The old [fourth-remainder test](FOURTH_OPENINGS.md) and its 88 exceptions motivated the change of time grid. The same proof below also covers five, six and seven arbitrary classes at this modulus under the population bounds in the table. A [scaling result](ARBITRARILY_MANY_SPREAD_GROUPS.md) allows any fixed number of arbitrarily dispersed classes at sufficiently large primes.

## Why a second prime helps

We can vary time in two discrete directions. The first, with $p$ possible settings, lines up the opposing groups close to zero **after their phases have been multiplied by a second prime $b$**. The second direction tries $b$ positions on the actual clock. Measured in ticks of this $b$-point grid, the forbidden distance is $b/N$, just under one tick. A forbidden interval centered close enough to an integer tick can cover only that tick. Centered halfway between ticks it can cover two. We choose the first setting to make the one-tick count apply simultaneously to each opposing original. Red's own class shares a single exceptional setting of the second index.

On a clock with 250,000 originals in each of $0,-1,1,2\bmod p$, put long holes inside every class, retaining both extreme places. Add $q,2q,\ldots,22q$, and mark zero red. With $b=970027$ one row leaves **450,018 of the 970,027 settings** after the exclusions in this proof. The first surviving index is 7. Direct calculation at its time gives a nearest gap of about 1.031 rulers. The verifier also finds a time on the [specific earlier clock](FOURTH_GRID_ERASURE.md) whose fourth class erased the entire previous reciprocal grid. With that original lineup fixed, the new row retains 470,018 settings.

## Shared ingredients and observer roles

A red at distance at least $q/4$ outside the original interval uses the [distant-observer proof](MANY_ARBITRARY_ADDITIONS.md). A nearby red outside all original classes, including noninteger red, uses the [nearby exterior proof](THREE_SPEED_GROUPS.md) with $g$ original representatives. For $s$ bounded companions its sufficient inequalities are $z_s=\eta(g+s)/H(2p,s)-\rho>0$ and $2(k-1-s)(1+1/z_s)<N$. The checker verifies them at every $k$ and each tabulated $g$. It also verifies the inherited far-observer requirements.

It remains to handle a nearby integer red in an original class. Every old difference $d=v-w$ then has $|d|\le5q/4$. Let $H$ be the number of originals in red's residue, whether red itself is original or new. Write $d=ph$ for old opponents in that class. Here $0<|h|\le5p/4$.

Apply the [finite-return argument](MANY_ARBITRARY_ADDITIONS.md) to the physical differences from the other added hands. It produces an integer $B$ with $1\le B\le k^k$ and all prime factors at most $k$. For the set-aside differences, $Bd$ is integral. Call these the low-order differences. For every remaining difference $Bd$ has order greater than $k$ modulo one, or is irrational. A final addition to physical time by an integer multiple of $B$ clears all these remaining hands while preserving every original and low-order relative phase. Thus their possible dependencies impose no independence assumption on the real speeds.

### A small red class

For $g=4$ and $H\le36000$, some $1\le b\le H+k+1\le36023$ has neither $w+pb$ nor $w-pb$ occupied. Only originals in red's class and the $k$ additions can occupy those distances. Use the [narrow-fold proof](MIDPOINT_FOLDS.md) with this $b$. At time $(a/b+Bj+x)/p$ it uses $1/(2bN)\le x\le X=33/(64bN)$. The prime-factor constraints on $a$ ensure it is coprime to $b$. Same-class original quotients divisible by $b$ have magnitude at least $2b$; all other original quotients start at distance at least $1/b$. The original same-class and low-order offset estimates therefore apply unchanged.

Each of the three opposing classes has physical diameter less than $q$. After multiplication of its phases by $b$, its forbidden rotations number at most $\lceil q bX+2pb/N\rceil$. An individual rotating newcomer costs at most $\lceil2p/N\rceil$ further choices. Subtracting all four costs from $p$ leaves at least **5,194** rotations throughout $2\le k\le22$, by exact arithmetic.

### A large red class

Use the row corresponding to $g$ in the table. The prime $b$ is chosen strictly inside the indicated interval. $J$ is the number of equal subdivisions of each unit-circle coordinate. The population bound applies to the class containing red.

| Classes $g$ | Lower bound on $H$ for this construction | Prime interval | Primes inside | $J$ |
|---:|---:|---|---:|---:|
| 4 | 36,000 | $(970000,975000)$ | 376 | 51 |
| 5 | 45,000 | $(955100,960000)$ | 342 | 26 |
| 6 | 84,000 | $(916100,921000)$ | 362 | 13 |
| 7 | 129,000 | $(871100,874000)$ | 194 | 8 |

For four classes this overlaps the small-class result. For five through seven this gives an all-red result whenever **every** class meets its displayed population bound. Evenly divided million-hand clocks meet all three bounds.

**Choose a prime after seeing the newcomers.** Let $b_{\max}$ be the upper endpoint in the table and $K=400000$. Consider every low-order $d$ of magnitude at most $K b_{\max}p$. Its reduced denominator divides $B$, so its nonzero reduced numerator has magnitude at most $22^{22}K b_{\max}p$. In each row this is less than the eighth power of the lower prime bound. Consequently at most seven candidate primes can divide that numerator. Across all newcomers, at most 154 primes are removed. Select any remaining prime $b$. We have $p,b>k$, $p\ne b$ and both are coprime to $B$. In particular, if $b\mid Bd$ then $|d|/(bp)>K$: otherwise this would be a low-order difference in the excluded magnitude range and its numerator would be divisible by $b$.

Use the time grid
$$
 t=\frac{1+B b j+B p i+y}{bp},\qquad
 0\le j<p,\quad 0\le i<b,\quad 0\le y\le Y=\frac1{5000p}.
$$

**Choose a nonzero simultaneous return.** For the $g-1$ opposing relative remainders $c_s$, consider the $p$ points $(c_s v/p\bmod1)_s$ with $v=0,\ldots,p-1$. Partition each coordinate into $J$ equal half-open intervals. In every row of the table $J^{g-1}<p$, so two points share a box. Subtract their indices to get $u\ne0\bmod p$ with $|c_s u|_p\le\lceil p/J\rceil-1$ for every $s$. Here $|\cdot|_p$ is circular distance to zero in integer ticks. Choose the unique $j$ with $1+B b j\equiv u\pmod p$. The checker can find this $u$ by a one-dimensional search over the allowed first coordinate. No condition on relations among the remainders enters this step.

**Choose the continuous offset.** The low-order additions with $b\mid Bd$ are independent of $i$. Their offset frequencies $f=|d|/(bp)$ are greater than $K$. On a width-$Y$ interval, each such frequency can forbid at most a fraction $2\rho(1+1/(fY))$, for any starting phase. Split into complete periods and a remaining fraction of one period. For all these additions the total is less than $2k\rho(1+5000p/K)<0.276$. Choose one common permitted $y$.

**Charge opponents against the $b$ final indices.** Each charge is for the single fixed row $j$ and offset $y$ chosen above.

1. An old opponent in red's class has difference $ph$ with $0<|h|\le5p/4<b$. Except at the single index $1+Bpi\equiv0\pmod b$, its phase at $y=0$ has distance at least $1/b$. Its displacement at nonzero $y$ is at most $1/(4000b)$. The remaining gap exceeds $1/N$ even at the largest permitted $b$.
2. For an opposing original with $b\mid d$, write $d=bv$. Its phase at $y=0$ is $vu/p$ modulo one. Since $p\nmid d$ and $u\ne0$, its distance is at least $1/p$. Its drift is at most $1/(4000b)$. It clears for every $i$.
3. Every other opposing original moves through all $b$ physical grid positions as $i$ varies. In units of one grid tick its phase modulo an integer is $d(1+Bbj+y)/p$. Its distance to an integer is at most
$$
  (\lceil p/J\rceil-1)/p+1/4000 < 1-b/N .
$$
An open interval of radius $b/N<1$ centered this close to an integer contains at most one integer. Thus this original costs at most one $i$. There are at most $1000000-H$ such opponents.
4. Each remaining low-order addition has $b\nmid Bd$, hence also visits all $b$ positions, and costs at most $\lceil2b/N\rceil\le2$ indices.

Altogether at least $b-(1000000-H)-1-2k$ choices of $i$ survive these exclusions. At the smallest usable prime and the displayed population thresholds the lower bounds are 5,982 choices for four classes and 58 for each of five, six and seven classes. Shifting time as in the finite-return argument clears the remaining additions. This proves the all-observer statements.

## Reproduction and scope

Run `python3 check_two_prime_openings.py` with assertions enabled. It checks the prime counts, every uniform numerical inequality for $k=2,\ldots,22$, and 73 witness times by computing each opponent's true phase on an integer dial. In one stress test 22 rational newcomers jointly eliminate the first 66 candidate primes. The algorithm finds and verifies a time using the 67th. Cases include the formerly blocked grid, balanced dispersed AP4 classes, the 36,000/36,001 switch, arbitrary labels, a full class with reversed speeds, and five through seven groups. Finite replays use integer and rational speeds. Irrational additions are included by the proof. The results await external mathematical review.

[Exact witness algorithm](two_prime_openings.py) · [Numerical bounds and direct replay](check_two_prime_openings.py) · [Extension to any fixed group count](ARBITRARILY_MANY_SPREAD_GROUPS.md)
