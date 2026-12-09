# A marked hand at every size through 1,000

Use every count from 2 to 1,000 inclusive, with speed 1 designated first. Check all other observer labels at the same counts, allowing different witness times and equality. Test four panels separately.

1. Speeds 1 through n. Predict every label passes at 1/n.
2. Speeds 1 through n-1 plus n+1. For n at least 3 predict red 1 passes at 1/(n-1), speeds 2 through n-1 at 1/n and the fastest at 1/(n+2).
3. One irregular lineup per count, speed 1 plus n-1 distinct integers drawn from 2 through 16n² using Python Random(202612010000+n). At t=1/q with 2<=q<=n, predict that precisely the labels unique modulo q qualify. Scan q downward from n, stopping on full coverage. Preserve any misses. Then try reduced fractions p/q with n<q<=3n and 1<=p<=q/2 in increasing denominator/numerator order. If a label remains, try the exact interval checker within its implementation limit.
4. Speeds 1 through n-1 plus 1+lcm(1,...,n). Predict no reduced rational with denominator at most n can witness speed 1. All observers should nevertheless pass the three-time construction for an arbitrary integer replacement of the fastest speed. Treat two hands separately using their relative speed.

Use integer comparisons at closed gap boundaries. Store enough information to reconstruct the witnesses for each observer, with a plain individual ledger at n=1,000. Count outcomes per selected panel. The all-speed result sought here assumes that n-1 consecutive speeds are retained; the irregular panel is a finite experiment.
