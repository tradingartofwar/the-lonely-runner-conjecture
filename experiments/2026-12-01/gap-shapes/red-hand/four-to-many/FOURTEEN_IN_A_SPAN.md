# Fourteen speeds in a span of 24, with three unrestricted additions

**Computer-assisted result.** Suppose 17 hands start together with distinct constant integer speeds. If some 14 speeds lie in an interval of length 24, every hand gets a time at which its circular distance from every other hand is at least 1/17. The other three speeds may be any unused integers of either sign. Each hand and each lineup may have its own time. In the normalized interval 0 through 24 this covers all 4,457,400 selections of the fourteen old hands. A common translation puts any other integer interval into this form.

The previous result gave complete coverage for seven specified old clocks, plus a uniform bound for *distant* newcomer observers when the old lineup varies. Here we verify the remaining near-newcomer cases and all original observers for this 14-to-17 family. Exact arithmetic and analytic bounds cover unbounded additions. These results await external mathematical review; no claim of priority is made. [Previous theorem and distant-observer argument](NEWCOMER_RED.md)

## 1. Reduce the problem to relative magnitudes

Write S for the old speeds in [0,24] and w for red. Clearance only depends on |s−w|. Opponents with the same magnitude impose the same inequality. Adding extra constraints at the same physical ruler can only make a row harder.

For a newcomer at −83≤w≤107, there are 788,959,800 admissible (S,w) pairs. Folding signs about red, applying reflection about 12, and retaining only maximal sets of magnitudes gives precisely 209,141,208 rows. They are all 14-subsets of [1,107] of diameter at most 24. In detail, a negative exterior w=−k gives a subset of [k,k+24], 1≤k≤83. Any such 14-subset occurs. Interior rows live in [1,24] and can be padded to one of the same maximal rows. Counting by largest member gives C(25,14)+82 C(24,13). For an original observer, all rows are included in the C(24,13)=2,496,144 possible thirteen-subsets of [1,24], each realized by red zero. [Count derivation and small exhaustive controls](relative_row_counts.py)

## 2. Prove many different lineups with one set of candidate times

At final N=17 we prove two bounded-magnitude lemmas.

- **Two free opponents.** Any set of at most 14 magnitudes chosen from 1 through 27, together with any two other positive integer magnitudes, admits a common qualifying time.
- **Three free opponents.** Any set of at most 13 magnitudes chosen from 1 through 24, together with any three other positive integer magnitudes, admits a common qualifying time.

For the second lemma, if any free magnitude is at most 27, absorb it into the bounded set of the first lemma. This removes an entire range of cases. Repeated free magnitudes can be padded with unused magnitudes, so the remaining searches use strictly increasing positive magnitudes.

The candidates are all reduced centers p/d on the first half-period with 2≤d≤80. At a given search node we use either exact instants or closed intervals centered there with a common width W=1/s. For every center, build its *blocker set*: the bounded magnitudes that would prevent this particular entire interval from being certified. For magnitude v the condition to certify the whole interval is

$$
\|vp/d\|\ \ge\ 1/17+vW/2 .
$$

This follows by following the linear motion from the center to each endpoint within the closed safe arc. At W=0 the test includes equality. A bounded magnitude in a blocker set can invalidate the interval certificate without spoiling every individual time inside it.

Discard centers whose intervals fail any already-fixed free magnitude. A selection of k bounded magnitudes would have to **intersect every remaining blocker set** to invalidate the whole menu. The verifier tests exactly whether this is possible. If it takes more than k, every permitted old selection has at least one safe window. Different selections may use different windows. With W=0 the conclusion supplies an actual time.

The finite set search has a short correctness proof. Every singleton blocker set forces its sole member. A collection of disjoint blocker sets requires at least as many distinct members as it has sets. Otherwise branch on every member of the smallest remaining blocker set, decreasing the remaining budget by one and deleting all sets already met. A blocker set containing another can be discarded. An empty blocker set prevents any selection from invalidating all candidates. These rules exhaust every possibility. The code checks its set logic against all families on a three-element universe.

**Why unbounded speeds take finite work.** On an interval of width W a speed v crowds red for total length at most 2W/17+2/(17v), by dividing its travel into full periods plus a remainder. If r≥2 unknown speeds remain, every tuple whose minimum exceeds 2r/((17−2r)W) consequently leaves positive room. Below that threshold, fix the least speed and repeat. For a single remaining speed v, vW≥2/17 already suffices, since a closed interval of that length cannot fit into a single open forbidden band. Thus each positive-width menu settles an infinite tail. The finite terminal branches use the exact-point menus and admit an even simpler certificate. In all 3,047 residual pairs for the first lemma, the code found 15 candidate instants with pairwise disjoint blocker sets. Each allowed old magnitude can block at most one of those instants, so 14 cannot erase them all. In all 5,718 terminal triples for the second lemma, 14 candidate instants suffice against 13 old magnitudes. The program verifies pairwise disjointness by a finite set-packing search. A different tuple of free opponents can have a different collection of instants. Failure to find a menu would leave a branch unresolved. Both searches completed with every branch certified. [Related one-interval estimate by Cinna Davis](https://itsdavis.com/solved-conjectures/results/lonely-runner-two-insertions/proof/)

| Bounded magnitudes | Free magnitudes considered | First fixed magnitudes | First two fixed | All three fixed |
|---|---|---:|---:|---:|
| At most 14 in 1–27 | Any two | 184 | 3,047 | — |
| At most 13 in 1–24 | Three, all ≥28 | 136 | 5,582 | 5,718 |

The first root interval width is 1/600 and the second is 1/300. Each table entry counts search branches at that depth; these figures are not counts of old lineups. Python 3.10 or later with assertions enabled reproduces both proofs using **python shared_time_cover.py**. [Exact verifier](shared_time_cover.py)

## 3. Cover every choice of red

If red is original, at most 13 old magnitudes remain, all ≤24. The three-free-opponent lemma applies directly.

For a newcomer, the following cases exhaust the integer line:

| New observer speed w | Certificate |
|---|---|
| −3≤w≤27 | Every old magnitude is at most 27. Apply the two-free-opponent lemma. |
| −83≤w≤−4 or 28≤w≤107 | After reflection, the old magnitudes lie in [j,j+24] for 4≤j≤83. All 80 full comparison rows pass the existing two-insertion verification at 1/17. |
| w≤−84 or w≥108 | The earlier distant-observer proof allows every old speed in [0,24] simultaneously and two unrestricted other opponents. The new program replays it. |

## Independent check and a limitation of grouping

A separate newcomer proof uses 1,069 certified supersets. These cover every fourteen-subset of each required exceptional envelope: 877 supersets for 1–25, 169 for 2–26, and 23 for 3–27. The envelopes overlap. Their individual coverage counts must not be added as independent physical lineups. The verifier checks subset coverage directly and can recheck the underlying speed proofs by rational interval intersection. That second check passed with 250,300 finite last-speed checks alongside the analytic tails. Run **python verify_comparison_cover.py --direct**. [Subset-cover verifier](verify_comparison_cover.py) · [Superset certificates](comparison_rows.txt)

A separate C++ verifier proves the original-observer case starting at first magnitude 1, without invoking the two-opponent lemma. It uses denominators through 84, a different set of tested widths, and a binary include-or-exclude search for blocker sets. It checked 174 first magnitudes, 7,283 pairs and 36,002 terminal triples with analytic bounds on all larger cases. Compile with **g++ -O3 -std=c++17 original_observer_audit.cpp -o original_observer_audit** and run **./original_observer_audit**. [Original-observer replay](original_observer_audit.cpp)

Grouping cannot in general impose the same time on two different clocks. Take red zero and the same added speeds 16 and 17. Old magnitudes 1 through 14 admit time 1/15. Replace 14 by 15 and time 1/14 works. No time works for both lineups: their combined constraints include 1 through 17, whereas among 0,t,…,17t some circular gap is at most 1/18. More generally, the 680 fourteen-subsets of 1 through 17 are pairwise incompatible in this sense for some common pair of entrants. Any two distinct subsets together omit at most two of 1 through 17. Fill the omissions with entrants and, if needed, choose the remaining entrant outside the range. All 680 rows nevertheless pass both exact individual methods. This explains the advantage of letting different lineups use different members of a single menu. [Obstruction and replay](incompatible_rows.py)

## What remains

This theorem covers an entire physical span at one hand count. Each test can be run on an ordinary CPU. A theoretical next step is to bound the number of magnitudes required to meet all blocker sets directly from the arithmetic of the old speeds and the changing ruler. The menus and cutoffs used here are verified at N=17; a uniform law in N or in the span remains open.
