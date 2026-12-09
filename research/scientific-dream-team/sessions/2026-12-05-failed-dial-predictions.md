# Failed-dial test · frozen design

December 5, 2026. Red has speed zero and counts among the $N$ hands. The source tick is always $1/q$. A and B are development examples selected after examining their outcomes. The eight fresh fixtures below were fixed before computing their predictions or inspecting their destination ticks.

## Rule fixed before the test

Split the source tick into $p$ times $t_j=(1/q+j)/p$, $0\le j<p$. Try $p=2$ first, then $p=3$; report the first surviving time using the smallest qualifying $j$ or abstain if neither split works. Also record all predicted local survivors for both splits. The decision concerns these children only.

For each speed $v$ write $v/q=L+r/q$ using the nearest integer $L$ and centered residue $r$. If $N|r|\ge pq$, this hand cannot block any child. Otherwise it blocks exactly the branches with $L+jv\equiv0\pmod p$. A nonzero $v\bmod p$ blocks one branch. A zero residue blocks either all or none according to $L\bmod p$. This uses $2p\le N$. Equality with the ruler always clears.

## Design pair

Use $q=11$, $N=7$ and the opponents in matched order. A is $(34,13,14,4,5,6)$ and B is $(34,24,14,4,5,6)$. Their labelled phases agree at every source tick. Development revealed that A opens on twenty-seconds and stays shut on thirty-thirds. B stays shut on twenty-seconds and opens on thirty-thirds.

## Prospective fixtures

Use $q=13$, $N=9$. Six speeds have the form $r+13d$ in residue order $r=(1,2,3,4,5,11)$. Append speeds 6 and 7. Take the digits $d$ from eight consecutive blocks in the displayed order, starting with the initial 3 of pi. Keep every row, including abstentions.

| Row | Digits |
| --- | --- |
| F1 | 314159 |
| F2 | 265358 |
| F3 | 979323 |
| F4 | 846264 |
| F5 | 338327 |
| F6 | 950288 |
| F7 | 419716 |
| F8 | 939937 |

Every source dial fails by construction. The thirteen-tick phases include every nonzero residue up to reflection. At each nonzero source tick at least one speed falls one tick from red, inside the ninth-turn ruler. No hand is parked on red throughout the source dial. The held-out clocks change the population, source denominator and lap counts. They share a deliberately chosen residue pattern.

## Sequence and scoring

First commit this design and checker. Run only `forecast`, which reads centered source residues, lap counts and speed residues modulo 2 and 3. Commit its calls before running `replay`. Replay independently checks every destination tick using exact rational distances, including edge contacts. Compare both splits on all eight rows and report hits, abstentions and any openings elsewhere on a dial where the local test abstains. Success on these fixtures would test implementation and prospective use within the stated lifting rule. It would leave unrelated dials and universal existence open.

## Sealed predictions before replay

The only executed checker mode since the design commit was `forecast`. For the fresh clocks the first-choice calls are $14/39$ on F2 and F5, $1/26$ on F6, and abstentions on F1, F3, F4, F7 and F8. The exact output below lists all surviving children of the source tick. A dash means the split leaves no child of that tick free. The independent full-dial reference has not yet been run on these eight clocks.

```text
A speeds 34 13 14 4 5 6
  2 1/22
  3 -
B speeds 34 24 14 4 5 6
  2 -
  3 23/33
F1 speeds 40 15 55 17 70 128 6 7
  2 -
  3 -
F2 speeds 27 80 68 43 70 115 6 7
  2 -
  3 14/39
F3 speeds 118 93 120 43 31 50 6 7
  2 -
  3 -
F4 speeds 105 54 81 30 83 63 6 7
  2 -
  3 -
F5 speeds 40 41 107 43 31 102 6 7
  2 -
  3 14/39
F6 speeds 118 67 3 30 109 115 6 7
  2 1/26
  3 -
F7 speeds 53 15 120 95 18 89 6 7
  2 -
  3 -
F8 speeds 118 41 120 121 44 102 6 7
  2 -
  3 -
```
