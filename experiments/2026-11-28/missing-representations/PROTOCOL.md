# Tests for three representations

The new seeded panels were fixed before scoring. An exploratory census had already covered p=7,11,13,17; those four census rows are reproductions. The project uses N total distinct integer speeds, a common start and inclusive clearance 1/N. Each runner can have its own witness time. The existing nine-runner exception, the earlier four-jump miss and small hand-built controls informed the design. Counts on those examples are illustrative.

## Empty positions and exceptional observers

For p in 5,7,11,13,17,19, set N=(p+1)/2. Enumerate every N-element speed-residue subset of the prime field. For every observer, compare the empty-pair midpoint rule with an independent enumeration of exact p-grid witnesses. Compare the counts with zero, one and two missed observers with the proposed formula, and check that the two misses are exactly the ends of an arithmetic progression in every two-miss case.

For N in 7,10,16,22,1000, put p=2N−1 (prime for these sizes). For each N use Python random.Random(29113000+N) to build 128 rows. For each k in ascending order from 1 to N−1 draw sign from (+1,−1), in that order, via rng.randrange(2), then j=rng.randrange(8); set v=(sign*k mod p)+pj. Reference zero. Each row blocks every primitive p-grid time for that observer by construction. Let M be the largest moving speed and let a be its least positive inverse mod p. Predict the time a/p+(1/N−1/p)/M. The only rival that needs checking is the speed with residue ±2M mod p. Compare the one-rival prediction with exact physical distances at the proposed time for every row. Score per N. As a benchmark also run the previous three-jump rule for the same observer, and report intersection and incremental hits. These are different witness obligations: jumps certify the first time; the shift certifies one time.

## Signed subset-sum energy

On the first 32 rows of the same generator at N=7,10,16,22 evaluate the signed-coefficient certificate at exponents r=1,2, with no fitted weights. For r define E_r(V) as the sum of squared coefficients of the polynomial product of (1−z^v)^r. Issue a qualifying-existence certificate when E_r(V)(7N)^(2r) ≥ 44^(2r) times the sum of the one-speed-deletion energies. The rational cutoff uses π<22/7. Record both hits and abstentions. Preserve a row for which both tests abstain. Crosscheck successful claims against a separately structured exact threshold test. This representation asks for existence without returning a time.

## Chains of blocking meetings

The proposed obstruction is a chain that can be physically realized and continues around the whole time circle. Calibrate on already examined small examples of intervals that overlap locally but require inconsistent lap numbers. Document an exact test for whole-chain phase compatibility, an example rejected only beyond consecutive triples, and the relationship to covering the circle. Existing finite audits are exploratory; no held-out performance claim is attached to this part.

The mathematical papers and prior project work determine provenance. The result sought here is a checkable representation and a specific gap in a proof of the general conjecture.
