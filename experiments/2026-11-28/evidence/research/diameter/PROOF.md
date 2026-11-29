# Two newcomer roles: a diameter extension and a two-band clock

Research note, November 28, 2026. Proof candidates for common-start integer speeds. Let F be sixteen distinct integers in [0,M] containing 0 and M. Add x<y, with x≥4M. Write d=y−x, choose R in {x,y}, and put δ=1/18. We seek one t for this reference, with ||dt|| and all ||(R−p)t|| at least δ. Different references may use different times. This note gives no assertion about the sixteen old references; it does not settle unrestricted 18-runner LRC. The starting point is the [transfer note](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/741b709186300823e1e8d657b321218d5ede0b1f/experiments/forced-overlap/EIGHTEEN_TRANSFER.md).

## Arbitrary core through M=5016

1. For d>8M/3 the existing duration bound on [0,1/(2M)] is (5/(2M)−7/R−2/d)/18>0. Indeed all old phases are in [0,1/2] on that interval, so the arc [1/2+δ,1−δ] suffices for R. For an arc of length β a speed v spends between β(L−1/v) and β(L+1/v) on an interval of duration L, by splitting full periods and one remainder. Subtract the upper blocked time for d (β=2/18) from the lower safe time for R (β=7/18).
2. For 2M/23≤d≤8M/3, form I=[1/(18d),min(17/(18d),8/(9M))]. Both potential widths are at least 1/(4M): 8/(9d)≥1/(3M), and 8/(9M)−1/(18d)≥1/(4M). Thus I contains a point with Rt≡17/18 mod 1. Explicitly k=ceil(R/(18d)−17/18), t=(k+17/18)/R. All old phases lie in [0,8/9], and dt lies in [1/18,17/18]. This *exact interval test* can work outside the sufficient range.
3. For d<2M/23 with 420 not dividing d, choose q in {2,...,7} not dividing d; their lcm is 420. At t=1/q+1/[q(2R−M)], the relative phase for each old opponent starts on the q-grid and moves by a quantity in [a,1/q−a], with a=(R−M)/[q(2R−M)]≥3/49>δ. The gap starts at clearance at least 1/q and moves by at most d/[q(2R−M)]<2/(161q). These inequalities also cover the smaller gaps when M≤4830, since d<420 there.
4. For remaining small gaps d≡420 mod 840 with R≥5M, use the same formula with q=8. The old margin (R−M)/[8(2R−M)]≥1/18 (including equality at 5M). The gap starts at 1/2 and moves by less than 2/(23·8·9), retaining ample clearance. This works for arbitrary M.
5. To finish 4831≤M≤5016, the sole exceptional gap is d=420, and only 4M≤R<5M needs treatment. Use t=53/(18R) for R≤22260=53d, and t=71/(18R) for R≥22261. In the first range Mt≤53/72<8/9, and dt≥1/18. In the second, 71M/16≤71·5016/16<22261 and hence Mt≤8/9, while R<5·5016<71d implies dt≥1/18. In both ranges dt≤17/18 since R≥4·4831, and Rt≡17/18. Thus both times clear every old core. At M=4831, x=19324, y=19744 the respective times are 53/347832 and 53/355392.

The crude exact interval test plus q≤8 can fail as early as M=5017,d=420,R=22261: the smallest Rt≡17/18 above t=1/(18d) has numerator 71 with denominator 18R, and 71·5017>16·22261. R<5M, so the q=8 uniform margin misses the target. This is an obstruction to the stated tests, not a counterexample to loneliness.

## Two endpoint bands cover arbitrary diameters

Suppose each p is within H of 0 or M. In the small-gap regime d<2M/23, if 2H≤d, start at t₀=1/(2d). Let t₁ be the nearest integer multiple of 1/M, and let t be the nearest time of the form (integer+1/2)/R to t₁. Then

- |t−t₀|≤1/(2M)+1/(2R)≤5/(8M), and ||Mt||≤M/(2R)≤1/8.
- ||dt||≥1/2−5d/(8M)>1/18. The chosen t is positive in this regime.
- For every p, ||pt||≤1/8+Ht≤3/8+5d/(16M)<3/8+5/184<1/2−1/18.
- Rt≡1/2 mod 1. Every old phase therefore clears R by at least 1/18.

Consequently **any sixteen-speed core contained in [0,210] ∪ [M−210,M] has both newcomer roles covered at all diameters, for all gaps, provided x≥4M**. Parts 1–3 above reduce everything to a small multiple of 420; then 2H≤420≤d. The band placement is an explicit structural hypothesis. Beyond the demonstrated cutoff, arbitrary cores with a wide interior and small gaps divisible by 420 can remain open; the q=8 and exact interval tests remove some of those cases.

## A specific obstruction to perturbing eighths

For any multiple M of 8, M≥16, take F={0,...,7}∪{M−7,...,M}, R=4M and d=420. At t=a/8+s with a odd, the old group near 0 has relative phases forming a perturbed eighth-grid offset by 4Ms; the other group has the grid offset by 3Ms. Each point moves from its respective grid by at most 7|s|. Thus some old opponent is within

    (1/8) min(||32Ms||,||24Ms||) + 7|s| ≤ 3/56 + 7|s|

of R. To see the last inequality, min(||4u||,||3u||)≤3/7 for every u: otherwise 3u and 4u would each be within 1/14 of a half-integer and 4(3u)−3(4u)=0 would be strictly within 1/2 of a half-integer, impossible. Use u=8Ms. Every |s|<1/3528 consequently gives clearance below 1/18. For even a, d·a/8 is integral so the gap blocks |s|<1/7560. This excludes every bounded O(1/R) perturbation of an eighth for this unbounded family. It only excludes that choice of centers.

At M=6728 the new two-band rule gives t=65/53824 for R=26912 with full minimum 3/8, and t=65/54664 for R=27332 with full minimum 26877/54664. The selector in this example acts directly on the integer speeds.

## Reproduction and evidence status

Run `python3 check.py` with assertions enabled. It checks constructive witnesses with exact fractions, signs in the duration estimate, both explicit M=4831 witnesses, the exact interval boundary on the 5016 slice, the M=5017 failure, and 804 eighth-neighborhood samples. The algebra supplies the infinite quantifiers. Tests are development controls, not Observatory dispatches or blind confirmation. The base 4830 argument received a separate algebra check; independent review of the sharpened cutoff and endpoint-band result is appropriate.
