# Predicting the next meeting from the speeds

This protocol is fixed before scoring the following new batch. The earlier nine-runner lineup (2,8,9,17,18,19,20,21) and its answers informed the design and are excluded from scoring. All runners start together on the unit circle. Use a stationary reference, positive integer speeds, N total runners, and inclusive clearance δ=1/N.

## Inputs

For each N in 7,8,9,10,11, start Python random.Random(2911000+N). Draw sorted samples of N−1 distinct integers without replacement from 1 through 10N. Accept the first 1,024 distinct tuples with gcd one, maximum above 2N+3, and a multiple of every q from 2 through N somewhere in the tuple. This is a sampled benchmark of grid-obstructed lineups. The larger maximum makes every tuple disjoint from the previous confined-speed benchmark. Separately score the subset where the previously published pipeline abstains: the smallest prime above N has no successful numerator, and no cell adjacent to any primitive meeting of denominator 1 through N is feasible. That subset is determined entirely by the older rule. Do not replenish it or change the predictors after observing its size.

## Fixed predictions

Let m and M be the minimum and maximum moving speeds and g=1/(Nm). No time earlier than g can work.

1. **Blocking-runner jumps (primary).** Start at g and test its clearance. If t fails, for each speed with distance strictly below δ let k be the nearest integer to vt. Move to the largest of (k+δ)/v across those speeds, breaking ties by smaller v. The meeting k/v responsible for the step is the selected clock. Test after each jump, stopping on success. Score cumulative success at zero, one, two and three jumps. A return is a prediction of the globally earliest witness and of its containing meeting interval. The three-jump cutoff is fixed.
2. **Two meeting intervals from the same starting time.** Use the cell containing g, taking its right-hand cell if g is a meeting. Also use the immediately following cell. Their dividing meeting is min_v (floor(vg)+1)/v. Use the lap inequalities to find the first witness in those two cells, retaining equality; report cumulative success in one and two cells. A success likewise predicts the globally first witness.
3. **A time from the two extreme speeds.** Use t=2/(m+M), accepting it exactly when its clearance is at least δ. This predicts a qualifying time and generally carries no earliest-time or global-maximum guarantee. Record its hits and the union with the three-jump predictor.

Report all and old-abstention denominators for each percentage, plus per-N counts, incremental recovery beyond the prior pipeline and a concrete complete miss on the new rules if one occurs. Record, for each N, the first sampled old-pipeline miss which all three new approaches also miss, if any, with its independently computed earliest time and the meeting responsible. On the calibration example, show the selected meeting and exact time explicitly. Verify predictions against a separately organized whole-period exact computation including singleton windows; any unsafe output, incorrect first witness, or false cell or abstention count invalidates the audit. Distinguish finite findings, the logical skip argument and future hypotheses.
