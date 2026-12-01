# Frozen test of interior lattice points in eight-runner races

Scope: seven distinct positive integer speeds including speed 1, a stationary observer, common start, unit period and a closed 1/8 threshold. The two calibration lineups are (1,4,5,6,7,11,13) and (1,3,5,6,7,11,13). Only these have informed the rule.

The decisive feature is an integer strictly inside the projected shape at 1/8. A lattice point's depth is the highest clearance at which it remains in the projection. For an increasing speed tuple v and a label k with k_1=0, use the pair minimum [v_i(k_j+1)-v_j k_i]/(v_i+v_j) over all ordered pairs, including i=j. Use exact fractions. No lift to time in the forecast.

Fix a single fresh input by hashing, independent of what the rule finds. Hash the literal ASCII string "lr-shape-transfer-v1/" followed by a candidate speed in ordinary decimal with SHA-256. Choose the five smallest hashes from speeds 2..54 and the smallest hash from 55..85, adjoin 1, and sort. No replacement or resampling. This design puts at least one speed beyond the training range. The output is one selected case.

1. Test just the nearest lattice point obtained by rounding every coordinate (v_i-1)/2 down, including 0 at speed 1. An interior point predicts strict clearance. This test uses only the speeds. A boundary point or a miss gives no positive certificate.
2. As a second prespecified readout, remove the second-smallest speed s. In the projection of the other six opponents choose the lattice label of greatest depth among those surviving 1/8 (lexicographically least on ties). Along the line with those five integer coordinates fixed, test all legal integers k_s=0..s-1 and select the one with greatest depth, breaking ties toward smaller k_s. If the six-speed projection has no eligible label, this test abstains. A depth above 1/8 predicts strict clearance.
3. If either point lies in the interior, record EXCEEDS, the point(s), and the larger certified lower bound. Otherwise record EQUALS as a fallible forecast. Failure in two locations cannot prove tightness. Save the prediction in a separate commit before opening the exact full-race checker or enumerating the fresh full projection. Do not change the selected case even if the prediction fails.
4. Score only EQUALS/EXCEEDS. Record the exact full-period maximum, all maximizing times, whether the geometric bound was sharp, and which runners attain equality at one lift. An incorrect call remains a reported miss. One correct call demonstrates a transfer to this race and gives no accuracy estimate.

The previous source-selection experiment and its outstanding question remain at ../boundary-clocks/README.md. The established projection is due to previous Lonely Runner work cited in the report.
