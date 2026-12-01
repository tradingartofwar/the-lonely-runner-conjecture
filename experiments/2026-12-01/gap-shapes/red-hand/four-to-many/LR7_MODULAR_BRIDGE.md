# LR7 continuation — an uneven core with one unrestricted speed

Date: 2026-12-01. Parent: bd894f4efcbbf1532f992fa90a668359984080ca. LR6 stopped during work on an announced uneven family with an unrestricted added speed. No completed proof or later commit was recovered from that interrupted turn. This note is an independent reconstruction in that direction, not a recovered agent document. The previous branch head and the four-to-many, parity, relation and connected-window notes remain intact.

## Claim and scope

For every integer n >= 4 and every integer w distinct from all the speeds in C = {0,1,...,n-3,n-1}, the n-hand clock C union {w} has, for every choice of red speed r, a rational time t such that

    n min_{v != r} ||(v-r)t|| >= 1.

Here ||x|| is circular distance to the nearest integer; equality is allowed. The core has a deliberate hole at n-2. The arbitrary speed can be below the core, above it, or fill that hole. The result is unbounded in both n and w. Translation of every speed and common positive scaling preserve the result after the corresponding time change. An affine-core extension allowing w off the scale lattice is proved below. This is a structured family, NOT a proof for arbitrary n distinct speeds. No novelty/priority claim or independent mathematical review.

## Two reusable transfer mechanisms

Let d=w-r and D=max_{v in C, v!=r}|v-r|. Suppose the old core is clear at t0, with each distance at least A>1/n. If d*t0 is an integer, then at t=t0 +/- 1/(n|d|) the newcomer is exactly 1/n away. Circular distance is 1-Lipschitz, so the core remains clear whenever D/(n|d|)<=A-1/n. In particular, a collision-free old modulus q<n gives A>=1/q and the sufficient condition qD <= (n-q)|d|. If d is not divisible by q then t=1/q already works.

A second mechanism needs no slack at the one active boundary. If the n-1 core speeds occupy distinct residues modulo n and the missing residue h satisfies gcd(h-r,n)=1, choose a unit k modulo n with k(h-r)=+1 or -1 modulo n. At k/n, one of the two nearest boundary phases is missing, leaving exactly one old opponent at distance 1/n; every other old opponent has distance at least 2/n. If n divides d and |d|>=D, shift by +/-1/(n|d|), choosing the sign to move the single active old boundary into the safe arc. All other old distances change by at most 1/n. The active phase moves inward by at most 1/n and is still safe for n>=3. The newcomer reaches exactly 1/n. The same argument retains core clearance at every intermediate time. These are sufficient mechanisms, not a universal deletion theorem.

## Explicit all-red witness formula

All times below are positive and at most one; negative speeds are legitimate and a translation makes all speeds positive if desired.

### Red belongs to the fixed core

Let d=w-r, a nonzero signed integer.

* If n does not divide d, use t=1/n. All fixed speeds are distinct residues modulo n and w does not share red's residue, so all relative residues are nonzero.
* If n divides d and r=0, put q=n-2. Every fixed opponent is nonzero modulo q: the speeds are 1,...,n-3,n-1. If q does not divide d, use t=1/q. Otherwise use t=1/q+1/(n|d|). The divisibilities imply |d|>=lcm(n,q)>=nq/2. Thus the core displacement is at most (n-1)/(n|d|)<=2(n-1)/(n^2 q)<2/(nq)=1/q-1/n. The new distance is exactly 1/n.
* If n divides d and 1<=r<=n-3, put q=n-1. No fixed opponent shares red's residue modulo q; the only duplicate pair is the two endpoints, not red. If q does not divide d, use t=1/q. Otherwise use t=1/q+1/(n|d|). Now |d|>=n(n-1), so the core displacement is at most 1/n^2<1/[n(n-1)]=1/q-1/n. Again the new distance is exactly 1/n.
* If n divides d and r=n-1, use t=1/n-1/(n|d|). At 1/n the fixed opponents' clockwise phases relative to red are 1/n,2/n,...,(n-2)/n. The missing phase is (n-1)/n. All relative fixed speeds are negative, so decreasing t moves all phases clockwise by at most (n-1)/(n|d|)<1/n. Every old phase remains in the safe closed arc [1/n,1-1/n]. The new distance is exactly 1/n.

### Red is the freely chosen speed w

* w=n-2 fills the hole; use t=1/n.
* w=-1 gives relative magnitudes 1,...,n-2,n. None is divisible by n-1, so use t=1/(n-1).
* w=n gives relative magnitudes 1,3,4,...,n. Put Q=2n-1 and t=n/Q. Since 2n=1 modulo Q, multiplication by n is a unit permutation. The only magnitudes in the range 1,...,Q-1 that map to +/-1 are 2 and Q-2=2n-3. The first is absent; the second is greater than n for n>=4. None maps to zero. Therefore every distance is at least 2/Q>1/n.
* In all remaining cases w<=-2 or w>=n+1. Let a be the distance in speed to the closest core endpoint, so a>=2. All relative magnitudes lie in [a,a+n-1]. At t=1/(2a+n-1) all phases (after a possible common sign reversal) belong to [a/(2a+n-1),1-a/(2a+n-1)]. The lower distance is at least 1/n because (n-2)a>=n-1.

These cases exhaust all reds and all admissible integers w. They prove the result without any finite speed bound or computational assumption.

## Affine-core extension

For integers c and D>=1, take fixed speeds c+Dv for v in C and an arbitrary distinct integer w. If w-c is divisible by D, normalize by subtracting c and dividing by D, apply the theorem, and divide its time by D.

Otherwise put q=D/gcd(D,w-c)>=2. For any fixed red, use the core time 1/(nD), then the D shifts by j/D (j=0,...,D-1). The core relative phases are unchanged. The newcomer's relative phases among these shifts are a translate of a regular q-point grid. One of them lies within 1/(2q) of the antipode, so its distance is at least 1/2-1/(2q)>=1/4>=1/n. If the newcomer is red, use shifts j/D from zero: all fixed hands coincide in its frame, and the furthest relative position has distance floor(q/2)/q>=1/3. This proves the affine extension, including w off the fixed lattice.

## Reproducible checks

Run python lr7_bridge_check.py. The verifier uses exact integer residues of the rational time, not floating point and not a search for a witness. It independently checks every opponent of each red.

Panel: n=4,...,64; each admissible w in [-80,80], plus prescribed large, negative and collision-forcing values listed in the script. 8,343 clocks, 266,234 red roles, 250,964 selected witnesses attain equality. All verified. Seven prescribed red roles each at n=1,000 and n=1,000,000 also verified, including huge speeds. Large-clock checks are selected roles, not an exhaustive all-red scan; the proof, not those checks, covers every red. The affine extension is proved but is not part of this numerical panel.

## Research handoff

1. Recover LR6 from the parent commit and README/WINDOWS/PARITY/RELATIONS, not from the last interrupted progress narration.
2. The movable-component census (3,221 primitive fixed-observer cases, zero failures under some deletion) remains a candidate induction, not a theorem. In particular, the present family proof uses some rational seeds at the full threshold and does not prove that the universal component condition follows.
3. The useful next problem is to take externally supplied clocks rather than construct favorable ones: characterize when either transfer mechanism applies after deleting an opponent. Search for a counterexample to the broader connected-component rule, preserving singleton witnesses, and freeze candidate rules before testing new lineups.
4. The prior parity and Fourier/short-relation work provides alternate sufficient routes. Do not infer generality from a large number of constructed runners.
5. Existing arithmetic-progression and insertion results are relevant: Pandey (2010), On the Lonely Runner Conjecture, and the public two-insertion result at https://itsdavis.com/solved-conjectures/results/lonely-runner-two-insertions/. A short literature search found related results, not a priority determination or complete comparison.

Research direction supplied by Vance: one average division as the invariant, every hand may become red, preserve exact equality and seek a formula rather than merely a million-runner scan. Proof and exact checks in this note were developed by ChatGPT on continuation.
