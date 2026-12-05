# Which runners made the better outcome impossible?

A number reported at the best instant explains who was closest then. To find out why the race could never do better, examine the other meetings of those same runners.

The moving speeds are 1, 97, 114, 116, 126, 143 and 178, with a stationary observer. The [preceding study](README.md) bookmarked this ordinary race because three windows had positive width at 21/71. The pairs setting their edges cap them at 17/49, 98/321, and 25/73. At the middle cap of 25/73 one has already disappeared; one survives as the single instant 35/73; and the remaining one still has width 12/188413. Its winner is therefore determined without evaluating its maximum. This is a worked example with a previously known answer.

| Original speeds temporarily ignored | Exact best clearance | Earliest best time |
|---|---|---|
| None | 17/49 | 20/49 |
| 97 alone | 17/49 | 20/49 |
| 126 alone | 17/49 | 20/49 |
| 97 and 126 together | 62/147 | 143/294 |

In the first and last rows the opposite active runners are identical: 116 and 178. Their lap counts advance from (47,72) to (56,86). Their opposing meetings lie on the grid with denominator 294, their speed sum. With 97 and 126 muted, exactly one time on that grid in the first half-period gives the remaining five runners clearance strictly above 17/49. At this time, 143/294, the phases of speeds 116 and 178 are 124/294 and 170/294. The phases of 97 and 126 are 53/294 and 84/294, both inside the original margin of 102/294. Either runner independently vetoes that meeting. The grid singled out where to inspect the missing outcome. The full-period checker establishes the maximum over every other clock as well.

An exact enumeration of all 127 nonempty retained subsets gives only two minimal sets with the original peak. Both require all five speeds 1, 114, 116, 143, 178, plus either 97 or 126. Even though two of these five runners explain the contact at the best instant, six constraints are required to preserve the peak globally. This is a specific application of the repository’s earlier [minimal-blocker calculation](../../../../../2026-11-29/muting/README.md).

A counterexample marks the limit of the clock shortcut. The observer-zero race with moving speeds 1,2,3,5,6 peaks at 1/4. Muting either 1 or 6 is neutral. Muting both raises the peak to 2/7 at 1/7. The retained pair 3 and 5 that limited the old optimum supplies denominator 8. That grid misses the new contact between 2 and 5. The local limiting runners sometimes change after a mute.

Run `python audit_hidden_opening.py` here for the main example. This is a retrospective explanation and counterexample. The frozen transfer and cost comparison on unseen multi-opening races remains open.
