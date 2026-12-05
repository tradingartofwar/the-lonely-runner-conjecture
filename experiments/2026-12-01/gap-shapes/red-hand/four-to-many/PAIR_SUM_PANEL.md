# Testing how much pairwise overlap can certify

Fix red at zero. Write the distinct positive integer relative-speed magnitudes as D, and let N=1+|D|. This panel uses clocks with distinct magnitudes. For each pair of distinct speeds d,e, let q=d+e and consider every grid time a/r in lowest terms with r>1 dividing q. A speed d blocks a numerator exactly when N times the distance of ad to the nearest multiple of r is strictly smaller than r. Equality is always safe. Speeds congruent up to sign define identical blockers and are counted once. A divisor with a zero speed residue has no survivors. Checking all divisors includes nonprimitive numerators on the original q-grid.

## Results on the specified inputs

Inputs and seed are in PAIR_SUM_PANEL_PLAN.md. All methods except the primitive-q test include reduced divisor grids.

| Panel, N from 5 through 14 | Clocks | Selected pair sum has a winner | Some raw q has a primitive winner | Grouped union bound positive | Best tree bound positive | Has a winning pair-sum time |
|---|---:|---:|---:|---:|---:|---:|
| All primitive compact inputs | 8,511 | 7,669 | 8,510 | 8,511 | 8,511 | 8,511 |
| Dispersed samples | 240 | 234 | 240 | 239 | 240 | 240 |
| Two-band samples | 240 | 230 | 240 | 239 | 240 | 240 |

The selected q maximizes the number of repeated signed residues among grids without a zero opponent. Ties use smaller q. For D={1,2,4,5,6}, the uniquely highest-scoring q=7 fails while q=10 succeeds. For D={1,4,5,7}, every primitive raw-pair-sum grid fails. The opening 1/3 is on grids with q=6,9,12. For D={2,7,44,45}, every grouped bound is nonpositive. At r=23 (from 2+44), grouping gives −2, the tree gives 4, and exact enumeration gives 6.

## A structured nine-hand clock defeats the best tree on every grid

After the panel, an adaptive search tested clocks where one speed is a highly composite M and the rest are near multiples of M. Take M=44,924,880 and D consisting of M and tM+1 for t in {1,6,8,27,35,36,47}. For any candidate grid with unit numerator set U and grouped blockers B_i, every spanning tree T gives a survivor lower bound

    |U| − Σ_i |B_i| + Σ_{ij in T} |B_i ∩ B_j|.

At a numerator blocked by k≥1 groups, the induced tree edges number at most k−1. This proves the inequality. Maximum-weight spanning trees give the largest correction of this form.

There are 28 distinct pair sums and 118 distinct reduced denominators larger than one. Five have a zero opponent. Across the other 113, the largest tree lower bound is zero. Nevertheless M+(27M+1) is divisible by 31, and the primitive grid with r=31 has exactly two winners, 13 and 18.

On this grid the grouped signed residues are 3,4,8,9,10,13,14. The 30 admissible numerators have summed blocker sizes 42 and summed pair intersections 16. The maximum spanning tree recovers 12 overlaps and yields zero. A stronger certificate can recover 14 using only the same pair counts.

Draw the graph G whose edges are the nonempty intersections. If H is a subgraph inducing a forest on each clique of G, the same lower bound holds with H in place of T. Indeed the active blockers at every numerator form a clique; at most k−1 chosen edges can be active there. G has only two triangles, {4,8,13} and {4,9,13}, and no larger clique. Delete their common edge {4,13}, which has weight 2, keeping all other edges. This graph meets the sufficient condition, and its survivor lower bound is 30−42+16−2=2. Concretely the two times t=13/31 and 18/31 attain this count. This proves a certificate for this clock. The panel and example do not show that every clock has a positive certificate of this stronger kind.

## Reproducibility

Run the following two commands from this folder with Python 3.10+ and its standard library.

    python check_pair_sum_panel.py
    python fast_pair_overlaps.py

The panel enumerates unit numerators exactly. The second script independently checks its fast pair counts against direct enumeration for all reduced signed speed pairs modulo 2 through 49 at N=4,5,7,11. It then evaluates all 113 relevant denominators of the hostile clock and verifies the compact certificate at 31.

For the large grids, apply Möbius inversion on the prime factors of r. The contribution of a squarefree v dividing r is the signed all-numerator count modulo m=r/v. Write T=floor((m−1)/N), g=gcd(d,m), s=m/g, H=floor(T/g), u=(d/g)⁻¹ mod s (zero if s=1), h=gcd(e,g), F=eu. The multiples of g lying in the signed interval [−T,T] are gt for t=−H,...,H. For a fixed t all solutions of da=gt mod m have a=ut mod s. Their e-images take each residue congruent to Ft mod sh exactly h times. The all-numerator count of simultaneous blockages is therefore

    h Σ_{t=−H}^H [floor((T−Ft)/(sh)) − floor((−T−1−Ft)/(sh))].

Euclidean floor sums evaluate both sums with integer arithmetic. Distinct prime factorization is by trial division in this checker.
