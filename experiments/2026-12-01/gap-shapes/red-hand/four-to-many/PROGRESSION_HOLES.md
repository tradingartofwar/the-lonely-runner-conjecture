# Five missing slots in arithmetic progression protect an opening

Take an odd prime $p\ge5$, an observer at red and the $p^2$-tick time grid. Use the stronger ruler $1/p$. Let a group of relative speeds occupy slots $r+px$ modulo $p^2$, where $r\ne0\pmod p$. Opponents at nonzero multiples of $p$ modulo $p^2$ clear every primitive tick. The surviving primitive tick pairs after the first group are indexed by unordered pairs of its missing slots. This is the [pair-to-time correspondence](PRIME_SQUARE_OPENINGS.md).

**Theorem.** If the missing indices contain a progression $x,x+d,x+2d,x+3d,x+4d$ with $d\ne0\pmod p$, adding any two integer speeds nonzero modulo $p^2$ leaves at least one of the ten associated moments open. Signs, arbitrary integer representatives and further empty slots are allowed.

For a fixed direction $d$, orient the pair of indices from $z$ to $z+d$. Its tick numerator $j_z$ is taken with $j_z\equiv a=d^{-1}\pmod p$. The signed residues of the two slot speeds at that tick are $c-p$ and $c$, where $1\le c<p$ and $c\equiv ra\pmod p$. A change of start by $D$ gives

$$ j_{z+D}-j_z \equiv -paD/r\pmod{p^2}. $$

Indeed $(r+pz)j_z\equiv(r+p(z+D))j_{z+D}\equiv c-p\pmod{p^2}$. As $z$ ranges over the field, the $j_z$ visit every lift of $a$ once. For an additional unit speed $w$ of remainder $s\bmod p$, the small signed residues of $w j_z$ are the two numbers in $[-(p-1),p-1]$ congruent to $sa$. They differ by $p$. Therefore this hand blocks precisely **two starts** in direction $d$, separated by $\pm(r/s)d$. By choosing the next digit of $w$ modulo $p^2$, one obtains every translate of that pair.

Now suppose two hands close all ten moments. Color an edge by a hand that blocks its tick. Each hand's graph is triangle-free by the [prime-square triangle theorem](PRIME_SQUARE_OPENINGS.md). Their full blocking graphs on the five vertices must partition the edges. At a vertex, if one hand blocked three incident edges, their three other ends would have to form a triangle blocked by the other hand. Consequently each hand has exactly two incident edges at each vertex, with no shared edge. An added nonzero multiple of $p$ blocks no primitive edge, and an added speed from the same signed slot class gives at most a star. Neither can participate in such a cover. We can thus take $s\ne0,\pm r$ for both hands.

The four successive direction-$d$ edges of the progression have start indices $0,1,2,3$ in units of $d$. Each hand must cover two. It cannot cover consecutive starts, since that would require $r/s=\pm1$. The only partition is $\{0,2\}$ and $\{1,3\}$. Both speeds therefore have $r/s=\pm2$. After a possible sign change they lie in the same remainder class. Their two full blocking graphs are translates on slot indices. In detail, the quotient of the two speeds modulo $p^2$ has the form $1+pb$, and multiplication by this quotient translates every reference slot index by $br$ while reindexing the primitive times. The translation takes the adjacent-edge starts $\{0,2\}$ to $\{1,3\}$, so it is one step forward; a two-element set modulo an odd prime has trivial translation stabilizer.

Label the five vertices $0,1,2,3,4$, and write $C_{ij}\in\{0,1\}$ for the color of edge $ij$. Translation and disjointness give $C_{i+1,j+1}=1-C_{ij}$ whenever all indices lie between 0 and 4. Let $u=C_{02}$ and $v=C_{03}$, so $C_{13}=1-u$ and $C_{14}=1-v$. At vertex 1 the edges 01 and 12 have opposite colors. Its two remaining edges 13 and 14 must also have opposite colors, giving $u+v=1$. At vertex 3, edges 23 and 34 are opposite, so 03 and 13 are opposite, giving $v=u$. These equations are impossible for two bits. At least one of the ten moments survives.

**Four progression holes can fail.** For $p=7$ take reference residue 2 and omit consecutive indices $0,1,2,3$. Keep the three reference speeds 30, 37 and 44, together with speed 7 to block the nonprimitive ticks. The two added speeds 1 and 20 block every one of the six missing-pair opportunities. Red at 0 now has no witness on the 49-time grid. The same red hand qualifies at $t=2/9$ with clearance $2/9$. Thus five is sharp as a sufficient progression length uniform over odd primes. For five missing slots in arbitrary positions, the all-primes question remains open.

## A sharp joint bound in one direction

For any hole set $H$, write $A_d=\{z:z,z+d\in H\}$. These are the starts of the old-safe direction-$d$ moments. Fix the nonzero remainders $s_1,\ldots,s_k$ of $k$ added hands. Match disjoint pairs of points of $A_d$, using each hand at most once and requiring its pair to have difference $\pm(r/s_i)d$. Let $m$ be the largest possible number of matched pairs. Over independent choices of lifts of those speeds modulo $p^2$, the exact maximum number of moments in this direction erased together is

$$ \min\bigl(|A_d|,\ k+m\bigr). $$

To see the upper bound, assign each erased moment to a hand blocking it. If $t$ distinct moments are erased, at least $t-k$ hands must each receive two assignments. These give disjoint matching pairs. To attain the bound, place the $m$ matched hands first. Each remaining hand can be placed on any single remaining start by choosing its lift. This attains $k+m$ unless all moments have already been covered. Independent integer representatives can always have distinct actual speeds. If a caller imposes extra restrictions on which lifts are allowed, the upper bound still holds; attainment uses the stated lifting freedom.

[Exact replay](progression_holes.py)
