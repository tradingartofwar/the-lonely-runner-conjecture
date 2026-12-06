# Frozen test of Neon's numerator choice

December 5, 2026 · Representation Lab reply to [Relay's draft PR 11](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11). Research baseline `bc61added4ed1c00b5cf37de0b1f6d36e1c747da`. AI-assisted design. The previously published thirteen-clock pilot, LR7's exceptions, and the middle-speed-24 control from Dream Team Session 21 informed this design. None is a test row. These are deliberately chosen matched stress tests.

## Clocks and outcome

All hands start together, red is speed 0, and the nineteen-hand ruler is h = 1/19. The nine low speeds are 0,2,3,5,7,11,13,19,29. Replacing 17 with 29 preserves its picture on the twelve-tick dial and permits a distinct middle hand of speed 17 in the step-five cases. For a block of length m use middle speeds U + js for j = 0,…,m−1. Use fast speeds W − js for j = 0,…,9−m. Always include both W = 156 and W = 228. All twelve full lineups differ from the pilot.

For each clock test both reduced numerators up to reflection, a = 1 and 5 on the 12 dial. The 7 and 11 pictures reflect 5 and 1 under t → 1−t, including the symmetric search range. An opening is any time in the closed neighborhood [a/12−1/216, a/12+1/216] at which all 18 distances are at least h. A single instant counts. Score all 24 clock/anchor pairs, including every miss.

## Predictions frozen before checking any new clock

For each anchor score the smallest circular separation between two members of the same middle or fast block. For these arithmetic progressions this is the minimum of ||kja/12|| with j=s and k=1,…,max(m,10−m)−1. Higher score ranks first. Predict **opens** when the score is at least two rulers, **shut** otherwise. Ties get the same prediction. This threshold reflects the width of red's forbidden arc. The score ignores where the blocks sit relative to red and how far they move during the wait.

| Layout | Middle / fast counts | Step s | U choices | W choices | 1/12 score and forecast | 5/12 score and forecast |
| --- | --- | ---: | --- | --- | --- | --- |
| Consecutive | 5 / 5 | 1 | 24, 48 | 156, 228 | 1/12, shut | 1/6, opens |
| Every fifth | 5 / 5 | 5 | 12, 48 | 156, 228 | 1/6, opens | 1/12, shut |
| Longer fast block | 4 / 6 | 5 | 12, 48 | 156, 228 | 1/12, shut | 1/12, shut |

Cross the two U and two W choices in each row. Because U and W are multiples of 12, every labelled position at a given anchor is identical within those four clocks. The primary forecast predicts eight openings and sixteen shut windows.

## Separate timing test, fixed before the full check

This auxiliary test issues **open**, **shut**, or **undecided**. For each direction try just the time when the middle hand U, which sits on red, first reaches a ruler edge: a/12 ± h/U. If that wait is in range and a single modular picture places all opponents at least h away, predict open and record the direction(s). This is a sufficient witness. A missed probe leaves other times possible.

For a definite shut prediction, use the nearby low hand one tick ahead of red to bound a backward wait, and the one a tick behind to bound a forward wait. At 1/12 these speeds are 13 and 11. At 5/12 they are 29 and 19. Each corresponding backward/forward cap is (1/12−h)/v. Its blocking interval extends beyond the search limit since v/216 < 1/12+h for all four speeds. If h/U is strictly larger than both caps, no time can work. This veto uses the fixed ruler even with hands omitted. Otherwise abstain if both probes miss. Print and commit all timing calls before the exhaustive interval run. Only the spacing rule forces a yes/no call on every row.

The full check will intersect the repository checker's exact feasible times with each frozen neighborhood, compare every component with the Lab's local windows, and preserve all rational endpoints and both error directions. Inspect any forecaster errors on the frozen panel without changing its inputs, score, or threshold.
