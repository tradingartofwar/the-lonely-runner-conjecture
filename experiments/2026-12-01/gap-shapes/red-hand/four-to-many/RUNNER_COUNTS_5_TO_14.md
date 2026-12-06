# What changes from five hands to fourteen?

On a unit circle with N hands, the ant's ruler is 1/N of a turn. The hands start together and each travels at a distinct constant speed. Choosing a different hand as red changes the list of relative speeds. Every runner still moves on the same clock t.

[Download the interactive clock and open it in a browser](./runner-counts-5-to-14.html?raw=1). Start with eight hands at time 2/17, then choose nine.

## Count the information in a lineup

Subtract the red speed from each of the N−1 opponents. A common nonzero speed scale only rescales time (with reversal if its sign is negative). After choosing one nonzero relative speed as the unit, N−2 signed ratios specify the normalized lineup. For real-valued speeds these are continuous parameters. Integer-speed inputs give rational ratios. The displayed counts describe independent input slots, before any extra relationships in a particular lineup. Equal absolute differences may give identical clearance constraints.

The full clock has N(N−1)/2 unordered pairs. One red row determines all their signed differences by subtraction. When a new hand joins an N-hand clock, it brings one speed and makes N new pairs with the old hands. A red witness must clear N opponents at one common time in the enlarged clock. It may differ from the witness for the old lineup and from the times used when another hand is red.

| Hands | One ruler, turns | Relative speeds from red | Free speed ratios | All pairs | Labeled lists on the example dial | Distinct patterns of blocked times |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 1/5 | 4 | 3 | 10 | 4,096 | 69 |
| 6 | 1/6 | 5 | 4 | 15 | 32,768 | 99 |
| 7 | 1/7 | 6 | 5 | 21 | 262,144 | 99 |
| 8 | 1/8 | 7 | 6 | 28 | 2,097,152 | 99 |
| 9 | 1/9 | 8 | 7 | 36 | 16,777,216 | 255 |
| 10 | 1/10 | 9 | 8 | 45 | 134,217,728 | 255 |
| 11 | 1/11 | 10 | 9 | 55 | 1,073,741,824 | 255 |
| 12 | 1/12 | 11 | 10 | 66 | 8,589,934,592 | 255 |
| 13 | 1/13 | 12 | 11 | 78 | 68,719,476,736 | 255 |
| 14 | 1/14 | 13 | 12 | 91 | 549,755,813,888 | 255 |

## Why the lists multiply

Fix one observer with integer relative speeds and use times a/17. A difference divisible by 17 collides with red throughout this grid. Count the remaining lists. Each labeled opponent has 16 nonzero remainders. Opposite remainders give equal distances, leaving eight choices per opponent. Every folded list can be realized with distinct integer speeds by adding distinct multiples of 17. Different orders are still distinguished in this column. The sizes are 8 to the power N−1. These are exact counts for this comparison, not search budgets or elapsed times for the published proofs.

Times a/17 and (17−a)/17 also give equal distances, so eight candidate times represent the nonzero grid. To each folded remainder d assign the set of numerators a=1,…,8 where N min(ad mod 17, −ad mod 17) < 17. For the whole row, take the union of these sets. Exactly the times missing from that union qualify on this grid. Different speed lists, orders and repetitions can give the same union.

The interactive page starts from the empty union and adds one opponent at a time, deduplicating the unions after each step. For each runner count it rebuilds the individual sets with the new threshold. An independent count using all possible nonempty subsets of folded remainders, weighing each by the number of labeled lists using every member, agreed at all ten sizes. From nine through fourteen hands, only one nonzero distance (one mark) is too close. Each remainder blocks exactly one representative time. Eight or more opponents can therefore generate every nonempty subset of eight times, exactly 255 patterns. A conclusion on one dial can miss a different rational time, or a qualifying isolated instant elsewhere.

## The ninth hand makes 2/17 qualify

Start with speeds 0 through 7, red zero. At 2/17, the nearest opponent is 2/17 of a turn away. That is 16/17 of the eight-hand ruler. Add speed 16. At the same time it lands at mark 15, exactly two marks counterclockwise from red. The nearest gap is still 2/17 of a turn. Now it is 18/17 of the nine-hand ruler. The threshold change alone makes this time qualify. The two dials in the comparison serve different purposes. N gives the ant its ruler and 17 selects a set of times to inspect.

## A count that applies over the entire period

For any nonzero integer relative speed, the fraction of a unit period spent strictly closer than 1/N is exactly 2/N. It runs through an integer number of equally paced laps. Thus the mean number of opponents too close to a fixed red is 2(N−1)/N, from 1.60 with five hands to 13/7 (about 1.86) with fourteen. Linearity of the mean gives this without any independence assumption. The mean does not determine whether a particular time has zero blockers. At eight hands, for instance, red zero in speeds 0,…,7 reaches one division at isolated times only. Replacing speed 7 by 8 gives strict clearance 1/7 at time 1/7. The two lineups have the same mean of 7/4 blockers. [Prior endpoint analysis](../README.md)

## Connection to the proofs

The nine- and ten-runner proof uses rational grids, a reduction to a bounded product of speeds, and a sieve to exclude many residue tuples together. The eleven- through thirteen-runner work adds sieve refinements and a polynomial argument for a structured residue family. A later fourteen- and fifteen-runner preprint reports that a sharper bound reduced the required primes for fourteen from 111 to 61. The relevant variables for fourteen stayed the same throughout that improvement. The amount of work needed to certify all patterns changed. [Nine and ten runners](https://arxiv.org/html/2511.22427v2) · [Eleven through thirteen runners](https://arxiv.org/abs/2604.23906) · [Fourteen and fifteen runners](https://arxiv.org/abs/2609.02604v2)
