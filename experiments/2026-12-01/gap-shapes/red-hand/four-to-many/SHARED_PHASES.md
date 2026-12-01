# Which relative speeds can share the same opening?

Start with N hands, distinct constant speeds and a common starting point. Fix a red label r. The aim is a single time when all opponents are at least 1/N of a turn away. The [preceding note](ALL_RELATIVE_SPEEDS.md) handled rows with few independent bounded equations and retained isolated instants separately. Here the number of independent equations may grow without bound. The test asks whether those equations admit a common assignment of phases separated from red. The transfer and its applications are research derivations pending external review. Their sufficient conditions leave the general conjecture open.

## A compatible assignment gives a physical opening

Use signed relative speeds uⱼ=vⱼ−vᵣ for j≠r, and m=N−1. Choose c in (1/N,1/2] and a positive integer K satisfying

$$
 [1-4(c-1/N)^2]^K < (2K+1)^{-m}.
$$

Such a K depends only on N and c. Let H be all integer vectors h with |hⱼ|≤K for which h·u=0. A sufficient condition for a **strict** opening is a phase assignment x in the m-dimensional torus such that

$$
 \min_j\|x_j\|\ge c,\qquad h\cdot x=0\pmod 1\quad\text{for every } h\in H.
$$

The time obtained need only give the required clearance. It need not reproduce x exactly. The assertion holds for real speeds. To see it, average the product of cos²ᴷ(π(tuⱼ−xⱼ)) over a long time. Each factor has nonnegative unshifted Fourier coefficients supported from −K to K. Its central coefficient is the largest, at least 1/(2K+1). A term survives averaging precisely when h·u=0. Its phase multiplier is 1 by the test. The average is thus at least (2K+1)⁻ᵐ. If some opponent were always within 1/N, at least one coordinate would always differ from its target by at least c−1/N. The product would be bounded above by the left side of the strict inequality, using sin(πs)≥2s for 0≤s≤1/2. This is a contradiction. This proof needs compatibility with the individual surviving frequencies. It permits disconnected groups of target phases and imposes no rank limit.

In particular, use a dial with q<N marks and let xⱼ=bⱼ/q. It suffices to assign every opponent a **nonzero** bⱼ modulo q with h·b≡0 for every bounded relation. Use c=1/q. For a composite q the same statement uses the ring of residues. On larger dials one must check the actual minimum distance of the assigned marks from zero.

The same balanced records work for changing red. Choose integer labels bᵢ on the full lineup. If bᵣ occurs only once and every balanced speed identity a with |aⱼ|≤K away from red has ∑aⱼbⱼ≡0 modulo q, subtract bᵣ to get the required assignment. Taking the union of the finite lists over red gives one common set of identities. Different red hands may use different assignments. Finding the relations can be expensive on arbitrary inputs.

## What can block a prime dial?

For a prime p<N, write V for the vector space of compatible opponent assignments over the field of p elements. Fix K for c=1/p as above. Each coordinate j vanishes on a linear subspace Hⱼ of V. The dial fails exactly when these Hⱼ cover V. A coordinate that vanishes on all of V is a forced collision with red on this dial. Otherwise Hⱼ is a proper hyperplane. This classification refers to the finite dial alone.

* If p=N−1, failure requires a forced collision. A union of at most p proper linear hyperplanes cannot cover V.
* If p=N−2, failure requires either a forced collision or a specific two-dimensional pattern. In the latter case V is a plane, and the p+1 opponents have distinct zero lines through its origin, one per direction. Every nonzero assignment collides with exactly one opponent. The identity of that opponent changes with the assignment.

For a proof of the second statement, there must be p+1 distinct hyperplanes. Outside the first hyperplane, each further distinct hyperplane covers exactly (p−1)p^(d−2) vectors in dimension d≥2. All p of the others must cover the complement without overlap there. Their pairwise intersections lie inside the first hyperplane. Fixing one other hyperplane shows that all p+1 contain the same codimension-two subspace. The common zero set of all the coordinate functions on V is just the zero vector. Hence d=2. The same count proves the first statement, with dimensions zero and one immediate. This uses the classical finite-field covering theorem. [Finite-field covers and the equality case](https://arxiv.org/abs/2610.07051)

## A clock with arbitrarily many short equations, all red hands covered

Take N=2b+1, b≥2, with speeds

$$
 0,\quad w_0,2w_0,\quad w_1,2w_1,\quad\ldots,\quad w_{b-1},2w_{b-1}.
$$

Choose any positive integers wᵢ with wᵢ>3C times the sum of their predecessors for i≥1, where C=(N−1)K and K is chosen for c=1/3. The b equations v(2wᵢ)−2v(wᵢ)+v(0)=0 are independent. Here v(s) denotes the hand of speed s in a balanced identity. Every bounded balanced identity, for any red, is generated over the integers by those b equations. Indeed its speed sum is ∑(a(wᵢ)+2a(2wᵢ))wᵢ=0, with coefficients of magnitude at most 3C. The highest nonzero term would dominate all lower ones. Thus each coefficient vanishes, and balance fixes a(0).

On the three-mark dial give the stationary hand label 0 and assign each pair labels zᵢ,2zᵢ modulo 3. This satisfies every bounded equation. For red zero choose all zᵢ=1. For red in pair i set only that zᵢ to 1. In each case red occupies its mark alone. The transfer gives every red a strict opening. The choices of wᵢ may vary independently subject to the displayed separation.

**A test designed to defeat small physical dials.** Specialize to wᵢ=Bⁱ. Choose B>1+3C and divisible by 2·lcm(1,…,Q), 3 and 2N, for any preassigned limit Q. Every physical rational time of denominator at most Q puts the hand B on red zero. Each pair supplies a short odd relation. For b≥10 there are at least ten independent bounded relations. The isolated-instant test also gives none for red zero. Every pair of distinct magnitudes has one dividing the other. Within one block the reduced pair sum is 3. Across blocks the larger divided by the smaller is a multiple of N, so the reduced sum is 1 modulo N. Neither is divisible by N. [Isolated-time criterion](ALL_RELATIVE_SPEEDS.md)

The exact best time for red zero can be taken to be

$$
 t_0=\frac{B}{3(B+1)},\qquad \max_t\min_{u}\|ut\|=t_0 .
$$

Indeed B≡−1 modulo B+1 and B/3 is integral, so the phases of every pair at t₀ are ±t₀ and ±2t₀. Their minimum distance is t₀. For the upper bound reflect time into [0,1/2]. If the minimum distance for the whole row is L, the speeds 1 and 2 give t∈[L,(1−L)/2], so L≤1/3 and |t−1/3|≤1/3−L. The speed B then gives L≤‖Bt‖≤B(1/3−L). This proves optimality, independently of the number of blocks.

If either member of pair i is red, take t=1/(3Bⁱ). The two hands of that pair are at 1/3 and 2/3, every faster pair is at zero, and every slower pair lies between 0 and 2/(3B). The nearest gap is at least 1/3−2/(3B)>1/N under the chosen bound on B. These explicit witnesses check the phase-transfer conclusion independently.

## A real clock that blocks every assignment on one prime dial

Let p≥5 be prime, N=p+2 and take red zero with opponents 1 and B+j for 0≤j<p. Use a K large enough for c=1/p and K≥3. Choose B>K(1+p(p−1)/2), divisible by N·lcm(1,…,2N) and 4. In a bounded relation the coefficient of B must vanish separately from the constant term by the displayed size bound. The relations (B+j)+1=B+(j+1) for 0≤j<p−1 force labels of the form

$$
 \beta,\quad \alpha,\ \alpha+\beta,\ldots,\ \alpha+(p-1)\beta .
$$

Conversely these labels satisfy every bounded relation over any modulus. On the p-mark dial, if β=0 the first opponent collides. Otherwise α+jβ runs through every mark, and exactly one band member collides. No opponent is forced to collide on every assignment. This realizes the two-dimensional case above. The bounded relations have rank p−1. An odd relation of length three is present. For any two distinct magnitudes the gcd g is 1 or divides a positive difference ≤p−1. Since Ng divides B, every possible opposite-boundary contact time a/(Ng) puts B on red. There is no qualifying isolated instant.

On **four** marks take β=2 and α=1. The band alternates between 1 and 3, while the first opponent is at 2. This satisfies all the same equations and leaves red alone. For transfer, choose K for both dials (the p cutoff already suffices since p≥5). The physical time t=1/2+1/(4B) checks the result directly. The band positions are a quarter or three quarters plus j/(4B), with minimum distance at least 1/4−(p−1)/(4B)>1/N under the chosen B. When p=19 this gives a 21-hand clock with 18 independent bounded identities. A 19-mark assignment necessarily collides, and a four-mark assignment gives the strict opening.

## When every smaller dial fails

For every N≥5 take red zero and the N−1 magnitudes 2,3,…,N. A compatible labeling y on any dial with cutoff K≥3 has yⱼ=jz for a single label z. Indeed 3y₂=2y₃, so z=y₃−y₂ gives y₂=2z and y₃=3z. The equations y₄=2y₂ and yⱼ=yⱼ₋₂+y₂ then give all labels. For each modulus 2≤q≤N the opponent q has label zero in every compatible assignment. Thus even allowing a fresh assignment on every smaller dial fails.

There is also no isolated qualifying instant. An opposing pair u<v would require N to divide (u+v)/g, with g=gcd(u,v). Since u+v<2N, this forces g=1, and a candidate time has denominator dividing N. At that time the opponent N is on red. Yet t=1/(N+2) gives all opponents clearance at least 2/(N+2)>1/N. A proof relying entirely on nonzero labels on dials smaller than N, plus the previous isolated-time test, would miss this whole family.

## Exact comparisons

Run [shared_phases.py](shared_phases.py) with Python 3.9+ from this folder. It uses the preceding [all_rows.py](all_rows.py). Physical checks use exact fractions or integer residues. Normalizing a red row by its common gcd just rescales its times.

The earlier census left 2,402 rows without a certificate from its odd-identity and isolated-instant tests. All get an explicit strict witness in the following disjoint accounting. The first two lines are ordinary physical dials. They do not measure any advantage of a virtual assignment.

| First explanation in this order | Rows |
|---|---:|
| Some denominator q<N divides no normalized magnitude, so 1/q works | 1,711 |
| A reduced time a/q with N≤q≤2N clears all hands strictly | 635 |
| All magnitudes lie between s and L with L<(N−1)s, so 1/(s+L) works | 46 |
| A denominator u+v folds two opponents onto opposite positions and clears the rest | 10 |

The last ten labels reduce to four distinct (N, magnitudes) rows. In the same order, the witnesses are (4, {1,9,10}) at 3/11, (4, {3,7,10}) at 3/13, (5, {1,4,5,9}) at 4/13, and (5, {1,8,9,10}) at 8/17. These are short-grid checks of known rational-witness mechanisms. The small census uses only sizes already solved in general.

A separate panel fixed 48 deterministic lineups at each size, including 0 and the N−1 smallest hash-ranked labels from 1,…,5N. All labels were tested. The signed relation rank on each row is already N−2 at coefficient cutoff 5N: for any nonzero pivot speed difference u₁, use the N−2 independent two-coordinate relations uⱼe₁−u₁eⱼ. This rank calculation retains repeated magnitudes as distinct labeled opponents. Rational phase checks can fold repeated magnitudes.

| N | Red roles | Short odd identity and no isolated opening | Certified on q<N | Additional on N≤q≤2N |
|---|---:|---:|---:|---:|
| 17 | 816 | 250 | 246 | 4 |
| 21 | 1,008 | 330 | 324 | 6 |
| 31 | 1,488 | 269 | 269 | 0 |

All 849 filtered red roles pass a physical dial on this bounded panel. The adversarial blocks explain why that observation cannot give a universal denominator limit depending only on N, even if one only asks for strict openings. The replay also checks exact physical times for every red in the 21-, 31- and 49-hand paired clocks, and exhausts the prime assignments in the 7-, 9-, 13- and 21-hand second construction.

The general gap is now explicit. High rank alone cannot prevent a shared opening. A failed assignment on one dial can be forced by a particular opponent or, in the prime case analyzed above, distributed across different opponents. The pencil example shows that changing the dial can repair a distributed failure. The consecutive band shows why the choice must also admit larger dials with several empty marks by red. What would force some compatible assignment with positive clearance margin, or a true boundary-only opening, for every red remains open.
