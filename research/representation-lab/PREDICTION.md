# Prediction before checking the changed clocks

December 5, 2026 · Representation Lab, first session · common start, red 0, ruler 1/19.

The consecutive-hand control and Session 19's two-group clock both passed. Our calibration clock has low speeds 0,2,3,5,7,11,13,17,19, middle speeds 36 through 40 and fast speeds W−4 through W with W=276. Start at 1/12 and allow shifts from −1/216 to +1/216. The calibration printout gives

| Group | Allowed forward shifts in this range | Edge speeds |
| --- | --- | --- |
| Low | [0, 7/2508] | 11 closes |
| Middle | [1/684, 1/216] | 36 opens |
| Fast | [11/7752, 3/874] | 272 opens, 276 closes |
| Together | [1/684, 7/2508] | 36 opens, 11 closes |

Change only W, in multiples of 12. Each fast hand starts on exactly the same tick as its counterpart. Speed W−4 starts four ticks behind red. It must travel four twelfths plus a ruler to clear red on the forward side. Predict its arrival at B(W)=(1/3+1/19)/(W−4). This suggests comparing three clock readings before testing any changed clock. The middle group needs A=1/684, and the low group stays clear through C=7/2508. Predict a single joint window [max(A,B(W)), C] if the two edges meet or overlap. In this range the middle group's known row excludes every backward shift.

| Unchecked edit | Prediction for the whole signed range | What would falsify it |
| --- | --- | --- |
| W=264, fast 260 through 264 | The old wait A fails on speed 260. The first passing shift is B(264)=11/7410, with 260 opening and 11 closing at C. | Another hand vetoes the proposed edge, a different shift opens first, or the right edge moves. |
| W=144, fast 140 through 144 | A narrow window [B(144), C] survives. Speed 140 opens and 11 closes. | These edges miss, another hand controls an edge, or another component exists. |
| W=132, fast 128 through 132 | B(132)>C. The entire requested range has no common opening. | Any admissible time in the range, including an isolated contact. |

These predictions concern the stated range and fixed red. They were committed before evaluating a changed clock with either the Lab tool or the reference checker. The examples, hypothesis and code are AI-assisted.
