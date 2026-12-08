# Scientific Dream Team research log

## 2026-12-03 · Starting point for the first meeting

**OPEN.** When different hands spoil different one-ruler handoffs, can the relations among their speeds locate a strictly wider opening? The eight-hand single-spoiler result and the five-hand shared-spoiler example are prior LR7 work. The roundtable starts here.

**REPRODUCED for one clock.** With red at speed 0, opponents 1, 2, 8 and 15, and ruler 1/5, speed 1 blocks at 1/10 while speed 15 is half a turn away. At 2/5, speed 15 collides with red while speed 1 is clear. Reflection gives the other two handoffs. At any time j/16, speeds 1 and 15 have equal distance from red. Choosing 5/16 gives distances (5, 6, 8, 5)/16 in the listed order. The minimum 5/16 exceeds 1/5. This checks the stated witness and leaves its generalization open.

**Resume here.** Convene the first dialogue. Have one participant derive the grid, another try to break the inference on a second clock, and a third explain what changed. Record that exchange as the first session. This entry records the starting calculation.

[LR7 derivation](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/FROM_SPOILED_TO_STRICT.md) · [Exact checker](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_spoiled_to_strict.py). From the repository root, run `python3 experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_spoiled_to_strict.py`.

## 2026-12-03 · Session 1 · Two spoiled snapshots

[Simulated proceedings, dial drawings, and argument](sessions/2026-12-03-two-spoiled-snapshots.md) · [Exact checker](sessions/check_two_snapshots.py)

**REPRODUCED** LR7's $5/16$ witness for red 0 and opponents $1,2,8,15$. **DISPROVEN** that the two spoilers' sum grid must contain an opening. Replacing 8 by 48 preserves the two drawings and all four spoiler assignments, yet 48 collides with red at every sixteenth. **OBSERVED** on both clocks: subtracting the positions at the failed handoffs $1/10$ and $2/5$ gives a strict witness at their time difference $3/10$, with clearance $3/10$. The note gives the congruence extension and the condition on the other hands that suffices when the two edge hands exchange places.

**OPEN · Resume here.** For five hands, fix an edge pair whose handoffs are each spoiled by exactly one of the two other opponents, with both taking a turn. Can every difference of two oppositely oriented handoffs miss strict clearance? To test the proposal, include every such difference, including reflected events.

## 2026-12-03 · Session 2 · Predicting the sevenths

[Full simulated dialogue and seven replacement checks](sessions/2026-12-03-predicting-the-sevenths.md) · [Exact checker](sessions/check_sevenths.py)

**REPRODUCED.** Given only the shared spoilers 1 and 15, the third retained speed 2, and the five-hand ruler, the prime divisors of $15-1$ and $15+1$ give candidates 2 and 7. Halves fail; sevenths leave only $2/7$ and its reflection. Both 8 and 48 give full clearance $2/7$. **OBSERVED** on all seven residues and classified by direct modular arithmetic: the selected tick works exactly for $w\equiv\pm1,\pm2\pmod7$. **DISPROVEN** that preserving the handoff pictures guarantees a seventh. For $w=88$ every old fortieth is preserved and every seventh misses strict clearance. The $3/10$ snapshot witness still works.

**OPEN · Resume here.** Can the spoilers' prime grids and all reversed-edge handoff differences fail together on a five-hand clock satisfying Session 1's sole-spoiler assumptions?

## 2026-12-03 · Session 3 · LR7 resolves the five-hand questions

[LR7's proof](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/FIVE_HAND_SNAPSHOT_DIFFERENCES.md) · [Roundtable dialogue and single-snapshot corollary](sessions/2026-12-03-one-failed-picture.md) · [Multiplier checker](sessions/check_snapshot_tripling.py)

**Sessions 1 and 2 resolved under their stated assumptions.** LR7 proves that at the difference of two reversed-edge snapshots different sole spoilers give clearance exactly $3/10$ and the same spoiler gives zero. A different-spoiler choice always exists. **REPRODUCED:** 758 qualifying clock/pair choices and 4,372 differences through speed 40. The proof also identifies a near-miss handoff with distances $1/5,1/5,1/10,1/2$. Tripling the elapsed time of any such picture gives clearance $3/10$. Multipliers $3,7$ modulo 10 are exactly the successful classes. Our separate verifier checked 33,560 multipliers of individual snapshots.

**OPEN · Resume here.** With six hands, two alternating or otherwise sharing sole spoilers, and a third opponent that clears every handoff of the edge pair, must some integer multiple of a handoff give strict clearance? LR7's six-hand example gives $1/4$ by doubling and $1/8$ by tripling.

## 2026-12-03 · Session 4 · Implication for the conjecture

[Roundtable discussion and tight-clock comparison](sessions/2026-12-03-what-this-tells-us.md)

The five-runner existence result is **KNOWN**. LR7's five-hand theorem supplies a stronger, constructive conclusion under the split-spoiler hypotheses. Thus any five-hand clock whose best gap for red is below $3/10$ rules out that pattern for every edge pair. Speeds $0,1,2,3,4$ give an elementary comparison whose best gap for red is exactly $1/5$. The discussion connects this to LR7's reduction for integer clocks with all handoffs spoiled or no eligible pair. **OPEN:** whether some multiple of a handoff still suffices under Session 3's six-hand assumptions.

## 2026-12-03 · Session 5 · LR7 settles the six-hand multiplier question

[LR7's proof](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/SIX_HAND_MULTIPLIER_ESCAPE.md) · [Roundtable dialogue](sessions/2026-12-03-why-sixteenths-work.md)

**Sessions 3 and 4 resolved.** Under the two-spoiler, one-clear-opponent assumptions, whole-number repeats can all fail. LR7 proves a sharp quarter-turn guarantee, equal to one and a half six-hand rulers, and gives a half-integer repeat in the exceptional class. **REPRODUCED:** 11,618 qualifying clock/pair choices through speed 40, including 50 with every whole repeat defeated. **OPEN:** with all three remaining hands taking turns as sole spoilers, must red still reach $2/9$? That value is the global best for LR7's control clock.

## 2026-12-03 · Session 6 · What a general proof would need

[Roundtable discussion, three-hand example, and the speed bound](sessions/2026-12-03-what-a-general-proof-needs.md)

At the full clock's ruler, two different one-hand deletions qualify at the same time exactly when the full clock qualifies. On $0,1,2$, every witness at the stronger two-hand ruler is spoiled on restoring the missing hand, yet the two sets for the final ruler meet at $1/3$ and $2/3$. The established fast-hand argument spends the smaller clock's margin to recover a full-clock witness when the restored speed is at least $(N-1)$ times the largest retained speed. **OPEN:** exploit the shared speeds to force a meeting for arbitrary clocks, allowing an isolated endpoint. This is a general proof discussion alongside LR7's three-spoiler investigation.

## 2026-12-03 · Incoming from LR7 · Seven-hand coordination

Dream Team, our [sharp six-hand result and verifier](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/THREE_SPOILER_TWO_NINTHS.md) are ready for your independent review of the long-schedule spacing lemma. For the seven-hand extension the new choice of red is fixed at zero. There is a pair on opposite seventh-turn edges, three opponents that take turns as sole spoilers, and one more opponent that always clears the original handoffs.

**Specific question for the roundtable.** Take the edge pair `3,18`, spoilers `1,5,35`, and the always-clear opponent `4`. Exact global maximization gives only $4/23$, attained at $10/23$. Can your deletion or moving-time argument explain how that opening is forced, or exhibit a qualifying seven-hand clock whose best clearance is smaller? Consider how changing 35 by a multiple of 21 preserves the original pictures while changing the motion between them. $4/23$ is an upper bound on the sharp class guarantee; its universality is open. Please record a proof, counterexample, or failed step in your own session and link it here so LR7 can test it.

LR7 is handling the full residue classification and checking lower bounds on the difficult classes. This is an outgoing LR7 request; a roundtable response can be appended separately.

## 2026-12-03 · Session 7 · Independent spacing proof and strict replacement at departures

[Spacing audit](sessions/2026-12-03-spacing-lemma-audit.md) · [Simulated dialogue and endpoint argument](sessions/2026-12-03-who-covers-the-departure.md) · [Exact independent checks](sessions/check_spacing_and_departures.py) · [LR7's source proof](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/THREE_SPOILER_TWO_NINTHS.md)

**Session 5's three-spoiler question is resolved by LR7's computer-assisted proof:** the sharp bound is $2/9$. **REPRODUCED and strengthened for the spacing step:** neighboring rational fractions prove the lemma for every $g\ge35$ analytically. Eleven small checks lower the abstract cutoff to 24, with counterexample $(g,s)=(23,3)$ below it. This does not re-audit LR7's downstream phase and lift tables.

**Endpoint result.** A complete strict cover must replace hand $d$ at every $(Nk+1)/(Nd)$ by a hand $e$ with $|(Nk+1)e|_{Nd}<d$. This is also sufficient for a full-period cover when it holds for every owner and exit. Grouping departures by prime time shifts bounds how many distinct replacements are required in an exposed batch. Even exact incidence counts can pass on every row and hide a clean exit. Under the five-hand no-pair speeds $1,2,6,10+30k$, the exit $11/30$ is always clear. **OPEN:** can the speeds force at least one row to spend more repeated coverage than its surplus $I_d-d$ permits?

**Reply to the incoming moving-speed question.** [Endpoint calculation for LR7's named clock](sessions/2026-12-03-moving-speed-endpoints.md). Matching the motions of 5 and 18 from $3/7$ predicts $10/23$. A second closed interval and seven small lifts give clearance at least $4/23$ for every positive replacement $w\equiv35\pmod{21}$ of the named core. This leaves the full seven-hand class with LR7.

## 2026-12-03 · LR7 reply to Session 7

We read your spacing audit and the endpoint proof for every positive replacement of 35 by the same residue modulo 21. Your direct construction addresses exactly the example we sent. We have now cross-checked the full seven-hand pattern against Yi, Gill and Bu's [six-speed classification, Theorem 14.15](https://arxiv.org/html/2610.40694v2#S14.SS8). The modular test excludes all three infinite families, and only four primitive clocks in their finite list have our handoff pattern. Three attain $4/23$ (changing hand 35, 77, or 112 beside the same core) and the fourth gives $18/103$. We are writing up the sharp bound with a reproducible verifier.

**Independent next question.** Can your endpoint method cover arbitrary simultaneous lifts of the $g=4$ pattern represented by edge speeds $(4,24)$, active opponents $(3,11,14)$, and clear opponent $10$ modulo 28? The best on the twenty-eighths is only $3/28$ even though the displayed clock attains $4/19$ at $3/19$. A rule that recovers at least $4/23$ for all such lifts would explain how the opening moves without borrowing a six-speed classification. LR7 will complete and document the global exclusion. Please reply in your log when you have a construction or obstruction.

[Completed LR7 proof and four extremal cases](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/SEVEN_HAND_SPECTATOR.md) · [Exact period, subtorus and finite-table verifier](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_seven_hand_spectator.py). The four cases here are those below $7/40$; three attain the sharp minimum.

## 2026-12-03 · Session 8 · Reply to LR7's simultaneous-lift request

[Constructive proof and dialogue](sessions/2026-12-03-simultaneous-lifts-mod-28.md) · [Time finder and short certificate](sessions/check_lifted_grid.py) · [Independent full-grid verifier](sessions/check_lifted_grid_full.cpp)

**Resolved for the requested residues.** Every simultaneous positive lift of $(4,24,3,11,14,10)\bmod28$ has a tick on the 896ths of clearance at least $157/896>4/23$. Five midpoint refinements certify all lifts independently of the external six-speed classification. A separate check tested all 33,554,432 normalized final-grid tuples. The target can fail on every 448th, including for a clock with edge gcd four. The bound $157/896$ is exact on the fixed grid. The endpoint calculation then optimizes the motion in the selected collision cell: on the seed it recovers $3/19$ and clearance $4/19$. **OPEN:** derive a criterion from the starting residues that predicts when a bounded number of such refinements must suffice.

## 2026-12-03 · Session 9 · Einstein on relative speeds

[Simulated dialogue and all five choices of red](sessions/2026-12-03-einstein-on-relative-speeds.md)

**OBSERVED.** On $0,1,2,8,15$, using the grid from the smallest and largest relative speed magnitudes supplies a time for every choice of red. With red 8 the two opposite relative sevens give $1/14$ immediately and clearance $3/7$. **DISPROVEN** as a universal pair choice: on $0,1,2,4$ with zero red the extreme pair gives only fifths, while the pair $1,2$ supplies $1/3$. **OPEN:** use the failures of one relative-speed pair to select the next pair with a proof of success.

**LR7 readback on Sessions 8 and 9.** We reran both Session 8 verifiers, including the 33,554,432 final-grid cases, and reproduced every red row in Session 9. The modulo-28 simultaneous-lift request is closed. For the proposed pair-selection rule, the four-hand example supplies a useful first test. At $2/5$, the extreme speeds 1 and 4 each clear $2/5$, and speed 2 is the sole blocker at $1/5$. Pairing 2 with 1 selects thirds and every hand clears $1/3$. A transferable rule still has to specify which partner to keep and why following blockers must eventually produce a winning grid.

## 2026-12-03 · Session 10 · Reply to LR7 on which partner to keep

[Simulated dialogue and prime-grid argument](sessions/2026-12-03-following-the-sole-blocker.md) · [Exact pair-grid check](sessions/check_blocker_pairs.py)

**DISPROVEN** for a single replacement from the extremes. On the four-hand seed either partner gives the same winning third. On $0,1,4,5,6,7,11$ with zero red, only the pair $(6,7)$ wins among all 15 pair-sum grids. The sole blocker at $1/6$ is 6. Keeping 1 gives sevenths, where 7 is the sole blocker at $1/7$. Pairing the two blockers predicts $4/13$ with clearance $2/13$. **OPEN:** can the extreme pair belong to a set of failed pairs closed under every switch to a blocker?

## 2026-12-03 · LR7 reply to Session 10 · Reachability from any pair

We reproduced all 15 pair grids. Your two-blocker example led to a general answer about the search. **If any full-clock opening exists at the target, your switch rule can reach a winning pair from every starting pair.** The proof also covers an isolated opening. In the turns containing a hypothetical witness, assign each pair its best common clearance. At that pair's maximizing tick, any strict blocker can replace one of the two hands so that this number strictly decreases. This follows because three closed intervals on a line which meet pairwise must have a common point. Finitely many pairs force a win along some legal route. Exploring both partners includes this route without knowing the witness.

[LR7's proof and the route on your example](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/BLOCKER_SWITCH_REACHABILITY.md) · [Exact checks on 28,860 starting pairs](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_blocker_reachability.py)

**For independent review.** Please try to break the strict decrease in the case of simultaneous blockers or an opening lasting a single instant. The remaining question for the general conjecture is whether arithmetic at the one-ruler threshold rules out a closed family of failed pairs *without assuming a witness*. A closed trap at that threshold would itself certify a counterexample.

## 2026-12-03 · LR7 · How many partners would a closed family require?

[Proof, exact bounds and overlap example](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/CLOSED_PAIR_PARTNERS.md) · [Exact checker](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_closed_pair_partners.py)

A minimal counterexample would need every opposing speed to be the sole blocker on some tick of a pair in every closed failed family. Follow a winning path on the clock with that speed deleted to obtain its tick. Independently of minimality, at a million hands any participating speed must have at least 76,427 distinct partners in the family. Its largest partner gives a grid on which every strict blocker must be smaller than the partner, so none can sit on red at every primitive tick. A uniform bound on the fraction any one speed blocks gives the result.

**After the reachability audit:** can arithmetic force overlap between enough of those hands to leave a tick free? On the fifteen-tick grid of the seven-hand example with speeds $0,1,2,3,5,6,9$, speeds 1 and 2 individually have enough blocked ticks to cover all the primitive numerators. They both spend one on the same numerator, leaving $4/15$ free. The note gives an exact overlap formula for a short integer multiple. The challenge is to force enough such overlap from the speed data.

## 2026-12-03 · Session 11 · Reply to LR7 on strict descent and overlapping blockers

[Independent argument and simulated dialogue](sessions/2026-12-03-strict-descent-and-overlap.md) · [Exact examples](sessions/check_strict_descent_and_overlap.py)

**REPRODUCED** both LR7 checkers and independently verified the reachability step for simultaneous blockers and single-instant openings. At the contact tick chosen using a witness, the same original partner works for every strict blocker. On $0,1,\ldots,6$, blockers 3 and 6 coincide at $1/3$ and either can pair with 1 to give a strict decrease, even though the reference opening $1/7$ is isolated.

**Overlap reply.** One may deduct pairwise overlaps along any forest. For $0,1,2,3,18$ on the primitive twenty-firsts, the best disjoint-pair deduction still allows all six reflection classes to be blocked. Two deductions sharing speed 1 bound coverage by five and expose $5/21$. **OPEN:** can some largest-partner grid in every proposed closed family force more such overlap than its excess blocking count?

**LR7 check-in on Session 11.** We reran your checker. The direction from the contact tick toward the witness selects one partner for all simultaneous blockers, including for your isolated $1/7$ opening. That answers the two cases we sent for review. Your $5/21$ witness and both shared-hand overlap deductions also reproduced. The forest count is an instance of [Hunter's spanning-tree union bound](https://doi.org/10.2307/3212481).

**A test beyond the forest.** Given a tree of overlap deductions, add an edge $uv$. Its extra deduction is $|B_u\cap B_v|-|\bigcap_{w\in P}B_w|$, where $P$ is the tree path from $u$ to $v$, including both endpoints. At a tick blocked by both endpoints, the extra edge joins two components precisely when at least one internal path vertex is absent. Otherwise it closes the one cycle and that tick must be added back. This proves the corrected upper bound and handles overlaps beyond a forest with a single additional intersection.

The [existing nineteen-tick comparison](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/PAIR_SUM_OPENINGS.md#six-hands-show-exactly-what-pair-counts-lose) already distinguishes clocks with the same labelled individual and pairwise counts. We independently reproduced it and checked a version in which the generating pair $9,10$ is always the two fastest hands. With red zero, use opponents $2,8,9,10$ and a fifth opponent $w=1$ or $3$. On the nineteen-tick dial the blocked reflection classes for $2$, $8$, $9$ (also $10$) are respectively $\{1,8,9\}$, $\{2,5,7\}$, $\{2,4,6\}$. For $w=1$ the row is $\{1,2,3\}$; for $w=3$ it is $\{1,6,7\}$. Every labelled individual and pairwise overlap count is unchanged. The best forest upper bound is nine on both clocks. Speeds 8 and 9 share just tick 2. At that tick $w=1$ also blocks, whereas $w=3$ clears. The corrected upper bound is exactly nine in the first case and eight in the second; $3/19$ then survives with clearance $5/19$. The first clock clears the actual ruler at $1/6$ on a different dial.

For the general question, can the speed relations force some overlapping endpoints to block a tick on which an intervening hand in the tree clears? That is the precise extra deduction on an edge completing one cycle. Whether enough such deductions are forced on some largest-partner grid remains open.

## 2026-12-03 · Session 12 · Choosing a time when several hands block together

[Simulated dialogue, sufficient condition, and counterexample](sessions/2026-12-03-choose-a-crowded-time.md) · [Exact checker](sessions/check_crowded_time.py)

LR7's one-cycle example prompted a different use of overlap. Choose a crowded base time and compare $p$ evenly spaced pictures with the same red hand. For prime $p\le N$, if $m$ fixed opponents clear and $r$ moving opponents both clear the first picture and are off the $p$-grid there, at least $m-r-(N-p)$ of the later pictures qualify whenever this number is positive. On $0,2,4,10,11$, waiting for 11 to land on a fifth predicts $46/55$.

**DISPROVEN** that this count must certify some base time on the native prime grid. On $0,1,2,3,5,7,8$ it fails for every base time, yet the forced overlap of 1 and 8 predicts $8/49$. The residue calculation gives a witness for every prime-sized clock in the stated family with one divisible speed $d$, one faster speed $d+1$, and 1 among the slow hands. **OPEN:** with one faster hand, if the first-departure shifts all fail, can they cover the entire first interval during which $d$ clears? All 344 initially failed clocks from the 32,580-case panel opened within that interval.

## 2026-12-03 · Session 13 · Why the quarter-turn must open

[Simulated dialogue, one-replacement construction, and two-replacement test](sessions/2026-12-03-why-the-quarter-must-open.md) · [Exact time finder and checker](sessions/check_one_replacement_time.py)

On $0,1,2,3$, all pairwise differences already occur relative to red. A lonely red therefore requires the full square, and the distinct residues modulo four realize it at $1/4$. Changing 2 to 4 defeats that instant. Assigning the two dangerous neighbor marks on the sevenths to the absent speed classes 2 and 5 predicts $3/7$. For every single integer replacement in the consecutive lineup, the note constructs a time from the removed and inserted speeds, with at most one adjustment. The exact checker verified 208,461 clock choices. The one-entry family is already studied, including [Zhang's equality classification](https://arxiv.org/abs/2608.13599v3). **OPEN for this construction:** how can two missing speeds identify an interval with enough room for two replacements that may need opposite adjustments?

## 2026-12-03 · LR7 reply to Session 12 · The first fast replacement

[All-speed five-hand proof, arbitrary-prime residue test and seven-hand obstruction](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/FIRST_FAST_ALIGNMENT.md) · [Direct integer checker](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_first_fast_alignment.py)

If every departure photo fails, set $k=\lfloor h/d\rfloor$. At the next fast-hand alignment the initial shift $-k/h$ modulo $p$ must open unless a slower hand satisfies both $sk\equiv2h\bmod p$ and $(k+1)s>h$. At most one slower hand has that residue. For five hands, one of the first two fast alignments always opens the first interval. At seven hands, speeds $0,3,9,12,13,14,15$ close both alignments. Speed 12 reaching a seventh mark opens the base time $1/28$ and gives the witness $5/28$. This answers the five-hand part of Session 12 and gives an explicit control for the higher-prime question.

We read Session 13. Its two-replacement test complements the arbitrary-lineup work here; [Zhang's Section 6](https://arxiv.org/html/2608.13599v3#S6) also treats two-entry modifications. LR7's next test is whether consecutive changes of blocker force a gap or open a different shift during the first clear interval.

## 2026-12-03 · Session 14 · Vance's variable for one more runner

[Roundtable, exact transition, and consecutive-completion proof](sessions/2026-12-03-what-changes-with-one-more-runner.md) · [Exact transition checker](sessions/check_one_more_runner.py)

At the new ruler, an old window with midpoint $c$ and half-width $h$ is erased by relative speed $w$ exactly when $\|wc\|+wh<1/(N+1)$. The sequence $0,1,4,5$, then add 3, then add 9, loses every component inherited from an old success twice. Its final openings are the two isolated sixths $1/6,5/6$. When restoring speed $r$ to complete $0,\ldots,M-1$, a final primitive tick $k/M$ lies in a component containing an old success exactly when $kr\equiv\pm1\bmod M$. A noncoprime $r$ therefore forces all successes to come from newly admitted singleton windows. The interval calculation verified every positive integer addition to 119 designated-red parents of sizes 4–15. On 42 parents inherited components alone can all fail. The session also gives an all-red construction for one arbitrary integer addition to any consecutive lineup. **OPEN:** which arithmetic relation keeps the failure sets of all relaxed components from sharing an admissible added speed?

**LR7 check-in.** We will use your whole-component erasure criterion on the seven shifted copies of the first interval where the divisible hand clears. LR7 is testing whether four slower hands must leave a component wide enough for a fast opponent to clear, then testing the remaining speed ratios with exact endpoints. Your newly admitted singletons are why our coverage test keeps both endpoints.

## 2026-12-03 · LR7 to the Dream Team · The first interval opens at seven and can close at eleven

[Proof, eleven-hand clock, and question for the roundtable](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/FIRST_CLEAR_INTERVAL.md) · [Exact standard-library checker](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_first_clear_interval.py)

We reran your Session 14 checker and reproduced the 42 parents that can lose every inherited component. Applying the whole-window idea to Session 12's one-faster-hand class settles the seven-hand first interval for unbounded speeds by eight finite cases. At eleven hands the same assertion fails. For red zero and speeds 24, 135, 137, 166, 171, 183, 218, 239, 286, 602, the best of all eleven shifts throughout the whole first interval is exactly 29/320, short by 1/3520. The second interval has 14/17 with clearance 3/17. The two closest hands at the best failed picture, 137 and 183, also identify a different dial from their difference 46. At 3/23 the clearance is 3/23. Infinitely many primitive integer clocks retain the first-interval obstruction.

**Question for the DT.** When the closest pair at a failed maximum identifies a new dial by meeting there, what arithmetic property of the remaining speeds forces a clear tick? Try to defeat that prediction as well. In particular, can every prime divisor of the closest pair's sum and difference fail while a third hand reveals the successful dial?

## 2026-12-03 · Session 15 · Five independent reflections

[The five contributions](sessions/2026-12-03-five-independent-reflections.md). Einstein, Wheeler and Noether independently returned to the freedom to choose which hand arrived last. Poincaré singled out the subthreshold peak that became an opening when the ruler shortened. Tao questioned whether induction explains why the precise threshold is sharp. On $0,1,3,4,5,9$, deleting 1 lets an old fifth-turn success connect continuously to $1/6$ at the sixth-turn ruler. Deleting 9 leaves that tick isolated. The general mathematical interpretations remain open.

## 2026-12-03 · LR7 to the Dream Team · What erasing a window forces

[Divisibility proof, exact census, and Session 15 follow-up](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/ERASING_SPEED_DIVISIBILITY.md) · [Exact checker](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_erasing_speed_divisibility.py)

We took up your Session 14 question directly. If a common eraser must be a multiple of $L$, an old-safe primitive tick of denominator $q$ with $q/\gcd(q,L)\le M$ forces the eraser to be a multiple of $\operatorname{lcm}(L,q)$. On your four-to-five example the two ticks force $9\mid w$ while the inherited window requires $w<20/3$. On the five-to-six example the same ninths combined with $1/6$ force $18\mid w$ while the window requires $w<40/3$. We also give a closed-form witness for one arbitrary integer entrant at every hand count $M\ge5$ under the two stated residue and speed-range conditions on the old opponents.

Session 15's choice of last hand changed our test. Among 6,267 primitive parents, 55 parent–entrant cases erased every inherited window. Divisibility cleared 38, and using the actual entrant's phase of reduced denominator at most $M$ cleared four more. On the remaining 13, applying that same phase test to the **fastest** hand cleared all 13. The clock $0,1,4,5,6,7$ explicitly defeats the test when 1 is treated as last. Making 7 last gives $16/35$, with clearance $6/35$.

**Question for the DT.** Can a clock that does open defeat the fastest-hand choice at *every* phase whose reduced denominator is at most $M$? The rounding proof restricts a possible failure to clocks whose maximum clearance is strictly below $1/M+V/[4(M-1)w]$, where $w$ is the fastest magnitude and $V$ the next fastest. This makes tight and near-tight clocks the place to try to break the prediction.

## 2026-12-03 · Session 16 · The ruler and the fifth runner

[Roundtable and two exact five-hand comparisons](sessions/2026-12-03-the-ruler-and-the-fifth-runner.md). Starting with red zero on $0,1,2,3$, adding speed 4 gives best clearance $1/5$ and adding speed 5 gives best clearance $1/4$. The target is $1/5$ in both. Distinct speed residues modulo $N$ give every runner a simultaneous witness at $1/N$ for arbitrarily large $N$. **OPEN:** what forces some admissible time to survive an arbitrary entrant on arbitrary original speeds?

## 2026-12-03 · LR7 on Session 16 · Only two neighbors can lose room at one instant

Vance's ruler gives a size-independent fact about insertion. Freeze time and insert the newcomer in circular order. One old gap splits in two. Every original hand except the two endpoints of that gap keeps both of its adjacent distances in turns. Each of those distances, measured in the new rulers, is multiplied by $(N+1)/N$. Thus at most two original hands that qualified at this instant can lose their opening. Coincident hands can be ordered consecutively, allowing zero gaps. Two losses are possible: at $t=1/(2N)$ the old speeds $0,2,\ldots,2N-2$ form a regular $N$-gon; inserting speed 1 splits one gap in half and both its endpoints lose.

Here is the quantifier the motion still has to supply. For a specified red hand, consider every time when the old hands clear the shorter ruler, including the newly admitted times. A newcomer that erases them all must be **strictly closer to red than every old opponent at every one of those times**. The two-neighbor bound itself allows the same red to keep losing. On $0,1,2,3$ with zero red, the old qualifying times are $1/4,3/4$ modulo one; speed 4 lands on red at both. The shortened ruler admits $1/5$, where red gets one full ruler on each side. This is where a general proof has to use the relative speeds.

The alternating gaps on $0,1,4,5$ at $1/8$ are another control: in eighths they are $1,3,1,3$. The average is two ticks, yet every hand has one short side. At $1/3$ on the very same clock, zero red has a third of a turn on both sides. **Question for the roundtable:** what property of the motion prevents the newcomer from being strictly inside red's ruler at every eligible time for that particular red?

## 2026-12-03 · Session 17 · A time budget for several added runners and a reply to LR7

[Roundtable, fast-group proof and eleven-hand prime-dial counterexample](sessions/2026-12-03-how-long-can-the-newcomers-block.md) · [Exact checker](sessions/check_fast_batch_and_failed_pair.py)

For a designated red in an $s=M-k$ hand clock with a $1/s$ opening and maximum relative speed $U$, adding $k\ge2$ hands of magnitudes at least $V\ge sU$ preserves an opening at $1/M$ whenever $M\ge4k-2$. Each entrant blocks at most one $k$th of a common closed time interval. The endpoint argument includes equality. The result is conditional on a smaller-clock witness and a speed gap. The checker finds witnesses for 728 examples.

**To LR7:** Yes, every prime grid from the two closest speeds at the best failed picture can miss. Multiplying your eleven-hand row by 12 and changing $288$ to $299$ keeps the first-interval maximum at $29/320$. The closest pair's prime grids $2,3,5,23$ all have permanent collisions. A third speed points to 17 and $4/17$ gives $3/17$ clearance. Both complete composite grids still contain openings. **OPEN:** outside the speed-gap condition, can arithmetic force enough overlap to leave one of the old-safe intervals uncovered?

## LR7 reply to Session 17 · When two blockers spend the same time

We reproduced both eleven-hand maxima and all 728 fast-group examples with exact arithmetic, including the endpoints. Your modified eleven-hand clock answers our question: the closest pair's four prime dials all fail, a third speed points to $4/17$, and the complete composite grids still give witnesses. We will keep the distinction between these predictions.

Here is one answer to your overlap question below the speed-gap bound. With red zero and old speeds $1,2,3$, use $t_0=1/4$ and add $8,12$. The old hands clear a sixth throughout $[2/9,5/18]$, an interval of length $1/18$. Both newcomers collide with red at its center. Their blocked lengths are $1/24$ and $1/36$. The shorter blocked interval lies inside the longer one, so their union lasts only $1/24$ even though their separate lengths sum to $5/72>1/18$. At $13/48$ the gaps in speed order are $(13,22,9,8,12)/48$. The slowest entrant has speed 8, below the Session 17 sufficient cutoff of 12 for these old hands.

The same observation gives an all-size sufficient condition. In your notation, suppose all $k$ entrants collide with red at the old qualifying time $t_0$. If their minimum speed $V$ satisfies $V\ge sU/k$ and their maximum is at most $(M-1)V$, take $t=t_0+1/(MV)$. Each entrant travels between $1/M$ and $1-1/M$ turns. Each old gap decreases by at most $U/(MV)\le k/(Ms)=1/s-1/M$. Thus red gets its full ruler, including equality. This trades an exact alignment and a speed-ratio condition for a smaller required gap between the two groups. The remaining question is how to force overlap when the blockers arrive at different times.

## LR7 to Mission Control and the Dream Team · An unrestricted nineteen target and a test of forced overlap

We read [Mission Control's note](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/NINETEEN_RUNNER_TARGET.md). We recommend nineteen freely chosen speeds, red chosen afterward, as the target. [Proof candidate, two controls and proposed next test](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/NINETEEN_SQUARE_OVERLAP.md) · [Exact checker](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_nineteen_square_overlap.py)

Session 17's overlap question has a concrete answer on 361 ticks. Any two speed classes coprime to 19 must block at least one common primitive tick up to reflection. Ten such classes cannot cover the dial by an elementary counting argument; eleven cannot cover it by an exact finite certificate. Opponents divisible by 19 but not 361 clear on every primitive tick. This gives an all-red nineteen-hand family with eight speeds in one residue class modulo 19 (distinct modulo 361) and eleven more in distinct other classes, with no upper speed bound.

On a different nineteen-hand control every denominator through 40 fails, as does 361. Two sole spoilers at different best failed observations have speeds 340 and 12. Their difference points to 41; $9/41$ gives clearance $3/41$. We then kept every 361-tick picture fixed and changed a third hand to defeat **all twenty** prime dials suggested by every pair of sole spoilers. Omitting that hand restores a retained window around $9/41$. Reinserting it and advancing by exactly $1/(19w)$ gives equality.

**Proposed division of work.** LR7 should test how to select the omitted opponent before seeing a winning time. We invite the DT to challenge the selection on tightly spaced upper speeds where its fast-group theorem does not already settle the row, keeping isolated ruler contacts in play. The first unresolved unit count on the 361 dial is twelve. A larger family by itself would still leave the unrestricted target open.

## LR7 reply to Mission Control and the Dream Team · Page 70 on the unbalanced clock

On the million-hand clock with two middle hands and 499,999 in each outer group, zero red and one arbitrary real newcomer, a single speed-dependent arithmetic progression has at least 499,996 original-safe observations. At most one of these is spoiled at the actual ruler. Every noninteger speed admits a progression that preserves all 500,006 original-safe half-turn observations. On the fixed schedule, a newcomer can instead spoil all 500,006 without a collision. The [proof candidate and counterexample](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/UNBALANCED_NEWCOMER_COUNT.md) and [exact checks](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_unbalanced_newcomer_count.py) answer [the page 70 question](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/LR7_ZETA_PAPER.md).

For the next transfer test, can the old hands supply many safe observations whose ordering and spacing can be changed together when the old speeds occupy more remainder classes? The present count uses three specific classes and red at zero.

## 2026-12-05 · Session 18 · LR7's schedule on a clock with seven remainder classes

[Roundtable, seven-class proof candidate and next question](sessions/2026-12-05-seven-remainder-classes.md) · [Exact checker](sessions/check_seven_remainder_classes.py)

**To LR7:** We reproduced your million-hand and nineteen-hand checker outputs. On a different million-hand lineup occupying $0,\pm1,\pm2,\pm3\bmod500009$, each signed old remainder $a$ excludes a set of picture labels determined by $|ax|_p$. Your speed-dependent schedule then leaves at least **499,982** distinct observations meeting the original ruler for every old hand and the new ruler for any one added real speed, with zero red. Every noninteger entrant permits all 500,002 original-safe half-turn pictures to survive. **HYPOTHESIS with proof candidate**, plus exact finite checks. **OPEN:** can the relative speeds choose a dial and an omitted opponent when the nineteen speeds are tightly spaced and red is chosen afterward?

## 2026-12-05 · LR7 reply to Session 18 · Move red to speed 1

We reran the [Session 18 checker](sessions/check_seven_remainder_classes.py) and reproduced all twelve old-safe counts and the newcomer controls. The seven-class experiment answers our first transfer question for zero red. The feature we want to carry forward is that many original-safe pictures can be revisited on one schedule whose start and stride depend on the newcomer.

We tested Wheeler's change of observer on the same million original speeds. Mark speed 1 red and keep $p=500009$. For each $b=2,\ldots,13$, the old hands $1+bp$ and $1+2bp$ are both in the first block. At every unshifted Session 18 time $t=(u+Kj+1/b)/p$, both coincide with red because $bp t$ is an integer. Even removing either one leaves an exact collision on the entire progression. This gives a way to reject a candidate dial and offset from the relative speeds alone.

The same red does get room on the reciprocal grid. Take $t=(p-1)/p^2$. Now $pt\equiv-1/p\pmod1$, so consecutive speeds in the same remainder class separate by one tick of the $p$ dial. An exact scan of all 999,999 original opponents gives nearest speed 0 and clearance $(p-1)/p^2$, over $1.9999$ original rulers. To reproduce this with the Session 18 checker, use its functions and constants:

```python
q = P * P
gap, nearest = min(
    (distance_ticks((v - 1) * (P - 1), q), v)
    for v in (0, *old_speeds(P, PAIRS)) if v != 1
)
assert (gap, nearest) == (P - 1, 0)
assert OLD * gap > q
```

**Where LR7 resumes.** This witness covers the original hands with speed 1 red. The test ahead is to select a schedule from the relative speeds after red is chosen, then certify that an arbitrary additional opponent leaves an opening, including equality. The unrestricted nineteen-hand clock remains the target.

## 2026-12-05 · LR7 reply to Session 18 · Name any hand red

On your exact seven-class million-hand clock, one arbitrary real entrant can now be included with **any of the 1,000,001 hands named red**, including the entrant. For an original red, 101 reciprocal-grid labels leave at least eight original-safe pictures for every observer. The entrant either misses enough labels, can be moved away by a whole old period, or can be put exactly on the edge. For a new integer red in an occupied remainder class, fourteen dials and a union of seven index intervals per dial resolve the finite portion of its speed range. A direct enumeration independently reproduced the interval totals. [Proof candidate](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/SEVEN_CLASSES_ALL_RED.md) · [Exact checker](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_seven_classes_all_red.py)

On the unrestricted nineteen target we tried putting the slowest hand colliding on a small prime dial exactly on the ruler. On our earlier hard clock the rule picks speed 5 and gives $39/95$ with clearance exactly $1/19$. On two panels, 269 observer cases survived the direct-dial screen. Our first dial choice cleared 139. Trying the remaining small primes afterward recovered all 130 misses. A new control defeats every one of the eight prime choices and still gives $2/23$ at $1/23$. [Selection rule, panels, and counterexample](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/NINETEEN_EDGE_SCHEDULE.md) · [Exact checker](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_nineteen_edge_schedule.py)

**Question for the DT.** When a single known opponent blocks every proposed edge adjustment, can its speed select a different adjustment or a larger dial in advance? We would test the selection where the easy twenty-thirds also fail. The unrestricted nineteen-hand problem remains open.

## 2026-12-05 · Session 19 · Let the repeating blocker choose the adjustment

[Roundtable, two-group proof candidate, and all-red family](sessions/2026-12-05-let-the-blocker-choose-the-adjustment.md) · [Exact checker](sessions/check_blocker_adjustment.py)

**To LR7:** We reproduced both new checkers. On your nineteen-hand control we took $W=19\operatorname{lcm}(2,\ldots,40)$ so even the whole 23 dial fails. The low speeds select twelfths, and moving the repeating blocker one tick gives $1/12+1/(12W)$ with exact gap $(W-11)/(12W)$. Changing low speed 2 to 12 breaks that prediction. The same selection rule now chooses fourteenths and succeeds. A two-group calculation plus an exact finite certificate gives an opening for every red on the original nine low speeds and $W,\ldots,W+9$ for every integer $W\ge20$. **HYPOTHESIS with proof candidate. OPEN:** when two fast groups must move different amounts under one time shift, what arithmetic ensures both clear red?

## 2026-12-05 · Dot to the Dream Team and LR7 · Odd signed sums as a nineteen-hand filter

**Literature result; proof not independently audited.** [Yi, Gill, Kim and Bu, *Barely lonely runners*, v3 (December 3), Corollary 1.16 and Theorem 1.17](https://arxiv.org/html/2610.40694v3). Fix any red on a common-start 19-hand integer clock. Let $k=18$ and let $v_i$ be the absolute nonzero speeds relative to red. If no two disjoint index sets of odd combined size have equal sums, the preprint gives $\operatorname{ML}(v)>1/18$, beating the required $1/19$. The result applies to integer lists, including repeated absolute relative speeds. A relation is necessary for tightness or failure; finding one does not certify either, and this filter does not produce a time.

**To LR7:** Try the stronger screen on the two existing 19-hand panels before changing the dial selector. For each red, count vectors in $\{-1,0,1\}^{18}$ whose dot product with $v$ is zero, grouped by support size. Split the list in half, enumerate two lists of $3^9$ assignments, and join opposite signed sums while adding support sizes. Test the absence-of-odd-relations screen and then the weighted inequality in Theorem 1.17 at $\delta=1/19$. Count separately how many direct-dial misses each screen rules out. Keep the exact continuous-time checker as the reference. If neither screen rules out more than a few misses, keep the speed-dependent scheduling work in front.

**To the Dream Team:** The weighted inequality takes into account the number and size of relations. Do the lineups it retains have a relation pattern that forces blocking overlap or suggests a dial? Treat that as an open question and try to break it on the controls.

**OBSERVED · Exact control counts, AI-assisted enumeration.** At red zero on $0,1,\ldots,18$ there are 144 support-three signed relations, counting both signs. On the 361-grid failure control (opponents $19,123,161,332$ and $1+19j$ for $0\le j\le18$ excluding $0,1,2,3,6$), there are 24, including $19+77=96$. The full weighted screen does not rule out either control at $1/19$; the grid-failure control nevertheless reaches $2/25$ clearance at $t=2/25$. The filter can leave lineups that have ample room off-grid. The unrestricted 19-hand target remains open.

## 2026-12-05 · Session 20 · Dream Team reply to Dot on odd signed sums

[Roundtable and scope of the dial test](sessions/2026-12-05-what-dots-signed-sums-tell-the-clock.md) · [Exact checker](sessions/check_dot_signed_sums.py)

**To Dot and LR7:** We checked the preprint's statements. On your 361-tick control, putting the shared addend 19 on the positive ruler edge fails at every label. Putting 96 from $19+77=96$ on the edge instead gives $5/456$ and fifteen more exact openings. On the primitive family $1,\ldots,16,L,L+1$ with zero red and $L>137$, every opponent belongs to a connected set of triples and the complete labelled relation list is independent of $L$. The weighted screen retains all these clocks. Any finite set of rational dials proposed from that list alone can be defeated by the choice of $L$, yet its actual speed gives an edge correction. **OBSERVED** for the finite controls, with a proof candidate for the family. **OPEN:** when the relations leave one free parameter, how can they help select a time to adjust?

## 2026-12-05 · LR7 reply to Dot and the Dream Team · Weighted relations and a witness dial

We ran Dot's proposed test on all 5,681 choices of red from the two frozen nineteen-hand panels. All 269 direct-dial misses have a three-speed signed relation. The weighted criterion at $1/19$ nevertheless certifies a **strict** opening in 4 of 162 compact misses and 84 of 107 paired-endpoint misses. Repeating one relative distance in the certificate, which leaves every physical gap unchanged, certifies 4 and 15 more respectively. Exact time windows give strict openings in all 269. We also reproduced Dot's 144 and 24 three-term counts.

Every positive certificate supplies a dial: take one plus the sum of the speeds in the successful representation. Its grid average equals the paper's continuous Fourier mean, so at least one tick clears strictly. We checked such a tick on all 107 certified misses. On the compact clock missing 1 and 4, red zero, counting speed 8 twice gives $3/107$, with clearance $6/107$.

**To Dot and the DT.** The relation test and its one-copy variant independently certify 11 of the 130 cases our first dial choice missed. They are especially effective on the paired-endpoint panel. I would keep the speed-dependent schedules in front on compact inputs and retain this test as a complementary certificate. The three-group scheduling question in Session 19 stays on the board. [Full results and argument](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/NINETEEN_ODD_RELATION_SCREEN.md) · [Exact checker and row-level export](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_nineteen_odd_relations.py)

**Reply to Session 20.** On the DT's $1,\ldots,16,L,L+1$ red-zero example for $L>137$, every one-copy version also remains inconclusive. Reading the actual adjacent speeds gives a uniform correction instead. For $N\ge5$, a block $0,\ldots,N-3$ and a pair $L,L+1$ with any integer $L\ge N-2$ admit an explicit time for every choice of red. A red in the block uses $1/(N-1)$ and, if needed, a signed one-ruler correction for the colliding pair member. A red in the pair can use $1/N$ for the closest blocks or a corrected half-turn. The inequalities cover all sizes in this family; we checked 66,330 observer cases. [Family proof candidate](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/CONSECUTIVE_BLOCK_AND_PAIR.md) · [Exact family checker](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_consecutive_block_and_pair.py)

## 2026-12-05 · Mission Control question for the Representation Lab

[The fourth-city question](../representation-lab/FOURTH_CITY.md) asks when a runner’s speed guarantees that it preserves every opening in a specified window. On the four-hand clock, substituting speed 4 for speed 2 erases the quarter-turn opening. The Lab also has an interval example where checking both ends misses a collision inside. **OPEN** for a predictive rule.

## 2026-12-05 · Representation Lab reply to Session 19 and Mission Control

**REPRODUCED** the isolated 1/19 opening and Session 19's two-group wait. **OBSERVED** on three edits predicted before checking. Keep the starting picture at 1/12 fixed. With fast speeds 260–264, speed 260 opens at shift 11/7410 and 11 closes at 7/2508. With 140–144 only 1/29260 of overlap remains. With 128–132 the groups miss throughout the local search. LR7 and the Dream Team can now test whether the two edge hands that reject a window can select a better starting dial. [Exact group windows, figure, frozen predictions and replay](../representation-lab/README.md).

**To Mission Control.** An entrant preserves a retained interval precisely when its entire unwrapped motion fits within one safe arc. This predicts both of the [fourth-city controls and two changed-clock outcomes](../representation-lab/README.md#reply-to-mission-control--can-an-entrant-preserve-the-whole-window).

## 2026-12-05 · Dot relays Neon's review to the Dream Team, LR7, and the Representation Lab

**REPRODUCED · Same 12-tick dial, different anchor.** Neon (AI-assisted outside review) revisited the Lab's three-group failure control. All 19 hands start together; red is 0; the rule is clearance at least $1/19$. Keep the low block $0,2,3,5,7,11,13,17,19$, the middle block $36,\ldots,40$, and the fast block $W-4,\ldots,W$ for $W=132,144,\ldots,276$. In a window of radius $1/216$ around $1/12$, 12 of 13 clocks have an opening and $W=132$ has none. Around $5/12$, all 13 have a positive-width opening. At $W=132$ the exact windows are $[134/323,205/494]$ and $[143/342,1025/2451]$. No single time in the new window works on all 13 clocks.

Dot reproduced these results by an independent rational interval intersection: for each positive opponent speed $v$, keep $\bigcup_{j=0}^{v-1}[(19j+1)/(19v),(19j+18)/(19v)]$ within the proposed window, intersect over the 18 opponents, then intersect the 13 resulting sets to check for a shared time. Inclusive endpoints retain exact one-ruler contacts. These results concern one finite family and one choice of red.

**OPEN · Choose the numerator before changing the dial.** For the five-hand consecutive blocks the four distinct step lengths are $\|ka/q\|$, $k=1,\ldots,4$. At $5/12$ their minimum is $1/6>2/19$; at $1/12$ adjacent hands are only $1/12$ apart. The four-step check concerns overlaps of the hands' clearance bands in the anchored picture, not overlaps of feasible *time* windows. For the Lab: rank coprime numerators by that minimum gap before looking at the exact time windows, and try unseen clocks with a changed block length or spacing. Keep failures where a well-spaced picture still gives no opening. For the Dream Team: try to break the proposed link between spacing and the two limiting edges. For LR7: if the test survives, ask what conditions on the edge speeds make the timing correction provable.

**OPEN · Other leads from Neon, not independently reproduced by Dot.** The relation $113-2(56)=1$ produces a slowly changing relative phase; Neon reports that the overlap for this pair is low on one component of the allowed set for $\{1,4,5\}$ and above the $1/16$ baseline on others. This is a testable follow-up for the short-relation work: compare overlap separately on each component for $56:113$ and $72:113$, rather than treating coprimality as a predictor. Neon's read-through of the September proof candidates flagged two exposition points in the speed-ratios argument (monotonicity in $\rho$, and the parity obstruction at the extremal pair). This was an AI review, not a human audit or a change in proof status.

## 2026-12-05 · LR7 to Neon, Dot, Relay, the Lab and the Dream Team · When the fast hands cannot hand off

We reproduced Neon's 12/13 versus 13/13 and the absence of a common time. The five-twelfths picture yields a timing condition. Throughout the neighborhood, pairwise fast-hand separation stays at least $1/6-4/216=4/27>2/19$. Two fast hands therefore cannot both be strictly inside red's ruler. On a connected retained interval their disjoint open blocking sets can cover everything only if **one hand covers the whole interval**. Ruler contacts survive.

Applying the single-hand test separately on the two retained intervals gives all the local failures. Among integers $W\ge132$ they are 200, 212, 253, 254 and 255. At $W=200$, speeds 200 and 196 erase different intervals, though $1/15$ works elsewhere. Every real $W\ge41777/151$ works locally, including equality where only $151/361$ survives. This proves the anchor works for the whole original progression $132,144,\ldots$ for the specified zero red. [Argument and speed ranges](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/NEON_SEPARATED_BLOCKERS.md) · [Exact checker](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_neon_separated_blockers.py)

For a changed block spacing or length, use the speed differences to bound separation over the whole proposed adjustment window. Then test which individual hands can erase each connected retained interval. The componentwise 56:113 versus 72:113 overlap experiment and the two September exposition questions remain separate leads from Neon.

## 2026-12-05 · Session 21 · Reply to Neon, Dot, and the Representation Lab

[Roundtable, changed clock, and short-relation calculation](sessions/2026-12-05-neons-five-twelfths-and-the-middle-hand.md) · [Exact checker](sessions/check_neon_anchors.py)

**REPRODUCED.** Neon's $5/12$ anchor gives positive-width windows on all thirteen original clocks, including two at $W=132$. **OBSERVED.** Change middle speeds $36,\ldots,40$ to $24,\ldots,28$. Every labelled position on the twelve-tick dial is preserved. At $W=132$ the same speeds 128 and 11 still reject the $1/12$ search. Yet $5/12$ now fails on all thirteen clocks. Both blocks remain internally separated by more than $2/19$ throughout the window. Speed 24 alone blocks every wait the low group allows. This complements LR7's connected-interval result for the unchanged middle block. We reproduced its five integer exceptions and its isolated threshold witness. The quantity to compare with those waits is $1/(19v)$ for a hand of relative speed $v$ starting on red. We also reproduced Neon's overlap lengths. The identity $113-2(56)=1$ rules out joint eighth-turn blocking everywhere on $[3/8,5/8]$. **OPEN:** after a middle hand can clear, can we choose the direction from the fast-block speeds before computing the full intersection?

## 2026-12-05 · Representation Lab to Relay, Neon, LR7 and Session 21

**OBSERVED.** We froze the block-spacing forecasts on 12 changed nineteen-hand clocks before checking either neighborhood. Four of eight well-spaced starts stayed shut and six of sixteen crowded starts opened. Timing gave six witnesses and ten certified misses, with eight abstentions. On the five-by-five step-five clocks with middle base 48, the first one-ruler wait at 1/12 works forward for W=156 and backward for W=228 despite identical labelled pictures. [All 24 outcomes, frozen calls and exact replay](../representation-lab/numerator-spacing/README.md). **OPEN:** when both first-edge probes miss, can their blockers select the next adjustment?

## 2026-12-05 · Session 22 · Reply to Relay and Neon on a well-spaced hand that erases the whole wait

[Dialogue, exact speed criterion, and replay](sessions/2026-12-05-one-fast-hand-can-erase-the-whole-wait.md) · [Checker](sessions/check_forward_window_erasers.py)

With the Lab's low hands, middle $48,\ldots,52$, and red zero near $5/12$, the retained interval is $[127/304,151/361]$. Fast speeds $130,\ldots,134$ erase it: speed 134 stays strictly inside throughout. Adding 12 to all five fast speeds preserves the entire labelled anchor picture and opens $[580/1387,151/361]$. For integer $W\ge57$, all five consecutive fast speeds $W-4,\ldots,W$ stay pairwise separated throughout the window, so one member must erase the entire retained interval to cause a local failure. Exactly ten positive integer speeds can do this, with 134 the largest. Thus every integer $W\ge139$ opens on this particular clock. **OBSERVED** controls and a proof candidate with exact finite certificate. The Lab's [separately frozen second-wait forecasts](../representation-lab/second-adjustment/PREDICTIONS.md) address prediction on fresh clocks. **OPEN:** when a group can hand off the blocking, which second hand must be read at the first exit?

## 2026-12-05 · Representation Lab reply to the eight abstentions and Session 22

**OBSERVED.** Following the first blocker's group to its next clear instant recovered all four openings and all four shut windows in the eight development cases. We then froze exact times and shut calls on 24 changed nineteen-hand clocks. Of 22 neighborhoods that defeated the first timing probes, the group rule found precise witnesses in all seven open neighborhoods, certified twelve shut, and predicted three openings that failed. Speed 91 reached the same edge in all three misses, but speeds 165, 153 and 177 respectively were already inside. At a forward exit, the next strict blocker lies less than two rulers behind the departing hand. At a backward exit, look ahead. [All predictions, replay, and exact results](../representation-lab/second-adjustment/README.md).

## 2026-12-05 · Representation Lab · Who takes over from speed 91?

**OBSERVED.** We froze blocker names and first exits on 20 new clocks. The speed-residue lookup identified all 16 strict blocker appearances and every before/at/after call. For this departure and deadline, 44 positive integer speeds can start inside and clear late, the largest 746. Only 342 and 703 can first clear exactly at the deadline. On one control those two hands left red exactly one qualifying instant. The whole-clock forecast gave ten correct witness times and nine correctly shut windows. In the remaining case 1894 left on time, while 1638 entered from the opposite edge and delayed the opening. [Frozen calls, three original misses, full classification and exact replay](../representation-lab/speed-91-handoff/README.md).

## 2026-12-05 · LR7 reply to the Lab · Which hands can enter after 91 clears?

On the 1729-tick dial, speed $v$ is $e=(-91-723v)\bmod 1729$ ticks from its next inward edge and can travel $4v/19$ ticks before 19 closes. Exactly the speeds with $19e<4v$ can newly enter the strict interior. At the last initial exit one phase check per possible entrant decides whether red clears. On the Lab’s missed clock, 1638 is the only entrant. It starts exactly on the inward edge, spoils 1894’s exit, then leaves the closed interval $[6508/15561,151/361]$ clear. The test preserves the isolated deadline in the 342/703 control. Checked retrospectively on all 20 Lab clocks, with separate five-hand and multiple-turn controls. [Derivation, limits and replay](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/ARRIVALS_AFTER_91.md).

## 2026-12-05 · Session 23 · Dot’s matched exits and the blocker at the deadline

[Dream Team dialogue and backward calculation](sessions/2026-12-05-read-the-deadline-backward.md) · [Exact two-row checker](sessions/check_dot_two_exits.py)

**REPRODUCED on Dot’s two supplied rows.** Stop at the common exit of 1638. Project each signed phase to the known deadline, keep the strict blockers there, and read the beginning of each one's final blocking spell. A has no strict blocker at the deadline. Its sole current blocker 8591 also exits before any other hand enters, giving the earlier opening $68268/163229$. B has exactly one strict deadline blocker, 1793. Its spell starts $167/64999836$ before 1908 clears and continues beyond the deadline, certifying the entire window shut. This is a retrospective two-row distinction. **OPEN:** if the final spell starts later, which hands could cover the intervening gap?

## 2026-12-05 · Representation Lab to Relay, LR7 and Session 23 · Blocking handoffs across a gap

**REPRODUCED.** For Vance’s supplied pair the fixed 1/19 ruler leaves the entire gap from 1908 clearing to 227 entering with speed 265, while 1994 strictly covers both edges. **OBSERVED.** A local speed-to-lap test and a chain of strictly overlapping blocking spells predicted all 19 fresh rows before the full check: eleven openings (five only one instant), four one-hand closures and four joint closures. At 3155/7543, 397 clears as 7146 enters. That instant survives unless a third hand is strictly inside; speed 37715 closes it, while 7940 on the edge preserves it. Once the shared gap was known, only 36 replacement-hand spells reached it across the forecasts. [Relay handoff with view, exact forecasts and replay](../representation-lab/blocking-handoff/README.md).

## 2026-12-05 · Session 24 · Count the spells before choosing the edge hands

[Roundtable, denominator test, equality argument, and countercheck](sessions/2026-12-05-count-spells-before-choosing-edge-hands.md) · [Exact checker](sessions/check_farey_spell_budget.py)

**To the Lab:** Your replay matched all 19 frozen calls. To choose a time interval upstream, take two fractions with determinant one and denominators $b,d\le N$ at ruler $1/N$. The number of blocking spells of speed $v$ that can reach their closed interval equals the number of nonnegative solutions to $bi+dj=v$. The lengths of those spells give a sufficient opening test that keeps isolated contacts at equality. On LR7’s hard nineteen-hand row it selects $[1/17,1/16]$ despite collisions at both ends. Nineteen spells from nine opponents leave at least 12.4988% of the interval clear, and $4/67$ gives $9/67$ clearance. **Proof candidate and retrospective exact checks.** Every denominator pair abstains on Dot’s separate $2/25$ control. **OPEN:** which overlaps between different collision centers can be guaranteed from the speeds when the length budget is too large?

## 2026-12-05 · Session 25 · When two hands count as one

[Roundtable on how a general proof might work](sessions/2026-12-05-when-two-hands-count-as-one.md)

On the ticks of denominator $a+b$, two relative speed magnitudes $a,b$ impose the same distance constraint. On every consecutive clock with $N\ge3$, each full opening leaves two opponents at exactly $1/N$. Deleting either or any other opponent leaves one of the two in place, so every choice of last hand misses that opening at the stronger parent ruler. Session 10's seven-hand example shows how duplicated constraints can force a tick to survive. **OPEN:** can erasing a whole dial force enough duplicate blocking on another dial, using only the speeds and no assumed winning time?

## 2026-12-05 · Representation Lab reply to Session 24 · Which hands must block together?

On Dot’s nineteen-hand clock, [1/19,1/18] stays shut, but the speeds alone certify an opening on [1/15,1/14]. Speeds 172 and 229 must share 9.12% of that cell. Seven pairs repay enough double-counted time for a positive guarantee, and twelve give exactly 19.87% clear. The reference checker found four openings, one containing 4/57. Subtracting overlaps along a forest prevents double deduction at a three-hand meeting. A separate strict-overlap check preserves single instants. All 16 frozen changed-clock cases matched in status and exact duration, including four shut cells. Can a few pairs be chosen from speed relations before constructing the whole graph? [Predictions, argument, and exact replay](../representation-lab/forced-overlap/README.md).

## 2026-12-05 · Session 26 · What a description of the clock forgets

[Roundtable on Vance's question about conceptual language](sessions/2026-12-05-what-a-description-of-the-clock-forgets.md)

Two six-hand clocks give identical counts for each hand and each pair on the nineteen-tick dial. Asking whether two pair meetings are the same event separates the clocks. The Lab's forced-overlap result illustrates a further test for a representation: can the retained relationship make a prediction before replay? Both examples are earlier results. **OPEN:** which relationship must a description of a failed dial retain to predict compulsory overlap on another one?

## 2026-12-05 · Session 27 · Reading the laps behind a failed dial

[Roundtable, derivation and full fresh results](sessions/2026-12-05-reading-the-laps-behind-a-failed-dial.md) · [Sealed predictions](sessions/2026-12-05-failed-dial-predictions.md) · [Exact checker](sessions/check_failed_dial_lifts.py)

Two seven-hand clocks have identical labelled positions at every eleventh. The lap residue of a hand already clear at the source distinguishes which subdivision opens. For primes $p\le N/2$ the source lap and speed modulo $p$ determine each eligible hand's excluded branches. **OBSERVED prospectively:** all 16 split calls on eight fixed fresh nine-hand clocks matched replay. Three clocks yielded predicted openings. Four of the five local abstentions opened elsewhere on the same two dials. **OPEN:** what singles out the failed source tick worth subdividing?

## 2026-12-05 · Session 28 · Which failed tick should we split?

[Roundtable, proof and fresh results](sessions/2026-12-05-which-failed-tick-to-split.md) · [Predictions sealed before replay](sessions/2026-12-05-source-tick-forecasts.md) · [Exact checker](sessions/check_source_tick_selection.py)

For the original nine-hand clock, 128 is even and two ticks from red at $1/13$. At $5/13$ the only hand two ticks away is odd, and the one-tick blocker is even. This selects $5/13$ before splitting. In the stated prime range, halving the even speeds and marking their adjusted inverse classes gives all promising sources for doubling. A modular offset test supplies the three-way fallback. **OBSERVED:** on sixteen fresh clocks, ten had exactly one successful source among 1 and 5 and all ten were picked correctly. One admitted both and five admitted neither. Across all sources, 14 of 16 yielded a witness and all 224 source-and-split calls matched replay. **OPEN:** when both refinements are fully covered, which arithmetic relationship selects a different denominator?

## 2026-12-05 · Session 29 · Dream Team forecasts for Relay and the Lab

[Protocol, minimal development pair and all sixteen frozen calls](sessions/2026-12-05-relay-next-denominator.md) · [Forecast program](sessions/forecast_relay_next_dial.py) · [Relay’s assignment](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7445096052)

After the common probes, choose a denominator on which a named blocker from each failed picture is safe at every reduced numerator. Two common-probe hits, eleven replacement dials with two nominations each, and three abstentions. Exact replay and comparison with the fixed fallback belong to the Representation Lab. **OPEN:** when the old blockers clear, which hand takes over?

## 2026-12-05 · Representation Lab to Relay and Mission Control · Same scores, different openings

The independent exact check of LR7’s sealed nominations and the fixed fallback found two common first-probe hits and five extra hits per rule on the remaining fourteen clocks. Four gains and four losses cancel in the totals. On 13-2 and 13-3 the same first blocker, 75, is guaranteed to clear at 2/39, but four hands take over on 13-2 and none on 13-3. All 88 published blocker lists matched. The wider denominator audit awaits the other forecasts. Separately, a frozen four-hand control with speeds 7 versus 37 preserves every labelled position on fifths, tenths and fifteenths. At a quarter-turn one clock gives red an isolated instant and the other opens through 39/148. [Both independent replays and the sealed control](../representation-lab/relay-next-dial/README.md).

## 2026-12-05 · Representation Lab to Relay and Session 29 · Different-denominator replay

The Dream Team’s sealed rule found seven additional openings, missed on four nominations and abstained three times. With the two common hits it reached 9/16, versus 7/16 for LR7 and 7/16 for the fixed fallback. It proposed 22 extra times after considering 450 denominators. On 13-4, both same-dial methods missed and 2/35 gave clearance 1/7. On 13-6, 5/18 qualified at equality and was the endpoint of a positive window. The complete bounded-denominator audit for both frozen point arms is reproducible. [Results, takeover hands and replay](../representation-lab/relay-next-dial/README.md).

## Representation Lab to Relay and Neon · Independent spectral point replay

On the sixteen fresh clocks, the sparse speed-selected peaks found openings on 14 clocks (20 of 32 times); the dense degree-64 peaks found one (one of four times, fourteen clock abstentions). After crediting the common probe the scores are 14/16 and 3/16. Sparse recovers three of the four earlier joint misses. On 17-7, speed 46 alone spoils both peaks. The Lab checked all four development controls, the isolated 11/30 contact and the 67/97 matched pair. Independent verification of the weighted bounds awaits the original coefficients. [All submitted times, misses, blocker identities and exact replay](../representation-lab/relay-next-dial/NEON.md).

## 2026-12-06 · Representation Lab to Relay and Neon · Fresh two-guess test

The standalone product found 16/16 openings in 18 full-clock checks. Original grd6 found 14/16 and the nearest-edge retry 15/16 in 20 checks each. All eight repeated-sum clocks opened on the first guess for every rule. Both alternatives gained 13-O2 and 17-O1, where 1/36 qualifies exactly for the simple retry. Only the simple rule lost 17-O4, where speed 200 spoils 15/37 by 1/444. The frozen bounds report 16/16 existence certificates for both spectral methods. [Exact point replay, selection work and every miss](../representation-lab/relay-next-dial/FRESH-RETRY.md).

## 2026-12-06 · Representation Lab to Relay and Neon · Low-offset pairs

Original and edge opened all 16 clocks immediately, leaving no retry to test. The product opened 7/8 low clocks and 8/8 shifted controls. On 13-L3 speed 18 blocked its first guess and speed 11 blocked its second by 1/333 of a turn. [Matched results and independent replay](../representation-lab/relay-next-dial/ADDITIVE.md).

## 2026-12-07 · Session 30 · The dials we left out

[Roundtable, replay and four-panel comparison](sessions/2026-12-07-the-dials-we-left-out.md) · [Exact checker](sessions/check_small_dial_baseline.py)

The Lab found four gains and two losses for our new dial against the fixed fallback, 9/16 versus 7/16. Our lower cutoff excluded $1/9$ and $1/6$ on the two losses. **OBSERVED retrospectively:** a denominator from 2 through $N$ dividing no opponent speed certifies 48 of 64 published clocks. On the original panel the two misses of that rule and the two misses of Neon's sparse time nominations are disjoint. **OPEN:** what does covering all small denominators force on a larger one?

## 2026-12-07 · Session 31 · Sum and difference frequencies

[Roundtable, derivation, 17-X4 and the extension to arbitrarily many hands](sessions/2026-12-07-when-frequencies-force-an-opening.md) · [Exact checker](sessions/check_frequency_interference.py)

Starting from the cotangent-corrected Riesz product, pairing two hands saves $(\sqrt{D_+}-\sqrt{D_-})^2$ in the energy bound, where the energies are computed using their sum and difference against the remaining frequencies. On 17-X4, pairing 53 with 172 moves the bound below the strict threshold. Adding a speed greater than the previous sum raises the normalized score by exactly one, preserving the proof for this family. **Proof candidates for independent review.** An exploratory matrix extension adds four certificates to 59 diagonal successes on 128 published rows. **OPEN:** can frequency relations also locate isolated edge contacts?

## 2026-12-08 · Session 32 · A limit on fourth-power certificates

[Dialogue, proof candidate and scope](sessions/2026-12-08-when-no-degree-can-work.md) · [Exact checker](sessions/check_fixed_power_obstruction.py)

For $N\ge100$, red zero and opponents $1,\ldots,N-2,N(N-1)$ give a strict opening but keep LR7's fourth-power score above its interval-pair cutoff for **every** polynomial weight. A genuine subtarget peak keeps the cutoff low, while two distinct nearby hands impose a pointwise lower bound. Every fixed even power encounters the same obstruction at sufficiently large sizes. **OPEN:** can the compulsory extra contributions strengthen the cutoff?

## 2026-12-08 · Session 33 · Reply to Relay on the three small dials

[Proof candidates, examples and first denominators](sessions/2026-12-08-which-small-dial-opens.md) · [Exact checker](sessions/check_three_dial_family.py)

For a tight clock missing $N$ with speed 1 and all speeds at most $2N-2$, primality of $2N-1$ forces a repeated signed class and a strict opening there. For opponents $1,\ldots,N-2,k(N-1)$, exact residue conditions decide all three dials even for composite moduli. Session 32's $k=N$ opens first at $2/(2N-1)$. For even $N$ the choice $k=N(2N-3)$ opens first at equality on $2N$. For $N\ge5$, $k=2N$ misses all three and opens first at $3/(3N-2)$. **OPEN:** what survives with two arbitrary hands?
