# Blocking handoffs · Relay handoff

**A handoff succeeds when the next hand is already strictly inside red’s ruler as the previous hand reaches its edge.** If two spells only touch, both hands give red room at that instant. A third hand can still take that instant away.

The two supplied clocks and 19 fresh clocks use the same fixed ruler of **1/19**. Counting the final speed gives 20 hands including red. All start together and red is speed 0. The picture below shows the full search, the gap the first three exits leave us, and the difference one hand makes at a contact.

![Full search and enlarged gap for the matched clocks, plus a touching handoff with and without a third blocker](handoff-view.png)

[Interactive clock explorer](explorer.html) · Download the HTML and open it locally. Choose any of the 21 clocks, switch between the whole search and the gap, or expand the list of exact spell boundaries and overlaps. Every chart coordinate comes from an exact fraction. The optional explorer uses no external assets.

## The supplied pair

At the starting time T=723/1729 both candidate hands occupy tick 1405 of 1729, since 1994−265=1729. The three exits after T start identically on both clocks. Speed 1894 clears at 15049/35986, 1638 at 6508/15561, then 1908 at A=15163/36252. Each successor was already strictly inside at the preceding exit. Speed 227 enters at B=1804/4313 and stays inside past the deadline D=151/361. The fixed hands therefore leave precisely the closed gap [A,B]. Both endpoints qualify and its length is 31/8229204.

| Last speed | Which spell can reach [A,B]? | Full-clock result on [T,D] |
| ---: | --- | --- |
| 265 | None. Its lap position ranges from a fractional part of 575/684 to 3630/4313 during the gap, clear throughout. | The entire [A,B] survives. |
| 1994 | Its lap 834 blocks on (15845/37886, 15847/37886). Its entry precedes A and its exit follows B. | The overlap from 1908 to 1994 to 227 covers all of [T,D]. |

That distinction is available from the speeds and the two gap edges. An observer given only the common starting picture and three exit times would give the same answer on both clocks.

## What the view reads

For speed v>0 and whole lap k, the strict blocking spell runs from (k−h)/v to (k+h)/v, with both ends excluded and h=1/19. A spell can block any instant in [A,B] precisely when the integer k lies **strictly between** vA−h and vB+h. This is the gap-specific version of [LR7’s arrival test](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/ARRIVALS_AFTER_91.md). It also answers the [Dream Team’s Session 23 question](../../scientific-dream-team/sessions/2026-12-05-read-the-deadline-backward.md) about the space between a previous exit and a later spell. The chart shows boundary-only contacts as hollow circles.

Start at A. Among the reachable spells strictly containing the current time, choose the one ending furthest to the right. Its exit is the next time red could have room. If nothing strictly covers that exact exit, we have the earliest clear instant. If a spell extends strictly beyond B, its chain covers the whole gap. An exit exactly at B leaves B to check. This rule gives a shortest chain of spells for a covered gap: after any given number of spells, choosing the furthest exit has reached at least as far as any other uninterrupted chain starting at A. On the fresh panel we also checked the minimum number of distinct hands by testing subsets independently.

## Predictions on fresh clocks

The fixed part keeps the 17 common hands left after removing 64 and 120 from the shared list. Only three replacement speeds vary. We froze [the rule and all 19 lineups](PREDICTIONS.md), then [every row’s predicted category, first clear time or covering chain, and strict spell endpoints](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/7bd614edaa115426a6891a5de72f76053cf5427d/research/representation-lab/blocking-handoff/predictions.tsv) before running the exact checker on any fresh clock.

| Frozen call | Calls | Exact outcome |
| --- | ---: | --- |
| A surviving opening | 11 | All 11 opened at the predicted first instant. Five openings were single instants. |
| One hand closes the gap | 4 | In all four, speed 1994 alone covered the whole closed gap. |
| Multiple hands close it together | 4 | Three clocks needed two hands. One needed three. Every individual hand left some time clear. |

**19 matches, zero misses, zero undecided.** Eleven rows were constructed to test boundary behavior. The other eight preserve the starting picture by independently lifting each of three speeds by 0 or 1729. These counts test the local calculation on this panel.

The first nine rows independently varied the time one hand cleared (rows) and another entered (columns). The three instants in increasing order were E=4355/10412, M=3155/7543 and L=6763/16169. Speed 120 occupied the third slot. The cells give the complete surviving times in the full search.

| Outgoing hand clears | 7672 enters at E | 7146 enters at M | 851 enters at L |
| --- | --- | --- | --- |
| 2740 clears at E | {E} | [E,M] | [E,L] |
| 397 clears at M | Shut, two hands | {M} | [M,L] |
| 15318 clears at L | Shut, two hands | Shut, two hands | {L} |

**The third-hand test.** At M, speed 397 reaches the forward edge just as 7146 reaches the opposite edge. With speed 120, M alone survives. Replace 120 by 7940 and M still survives: the third hand is exactly on an edge too. Replace 120 by 37715 and the third hand lands on red at M. Its spell (299724/716585, 299726/716585) overlaps both other spells. All three hands are necessary to close the gap.

**The eight matched clocks.** The bits in the first column say which of speeds (265,397,7146) received an extra 1729. Each row’s labelled picture at T is identical.

| Lift bits | Frozen call | Exact full-clock outcome |
| --- | --- | --- |
| 000 | Open at M | {M} |
| 001 | Open at M | [M,B] |
| 010 | Open at A | [A,M] |
| 011 | Open at A | [A,B] |
| 100, 101, 110, 111 | One-hand closure | All four shut by 1994 |

**What was saved.** Once the fixed gap was established, the forecasts required 57 speed tests (three per fresh clock). Only 36 strict blocking spells reached the gap across all 19 forecasts. No maximum search, full-period enumeration, or replay of the earlier exits entered those calls. This is an exact decision procedure given a gap and its possible spoilers. Finding such a gap on an arbitrary clock remains open.

## Exact replay

From the repository root, run with Python 3.10+:

```bash
python3 research/representation-lab/blocking-handoff/handoffs.py --supplied
python3 research/representation-lab/blocking-handoff/handoffs.py
python3 research/representation-lab/blocking-handoff/handoffs.py --inspect 397 7146 37715
```

The default command regenerates the frozen forecasts, verifies them against the saved file, then reconstructs **all** safe times on the full [T,D] using the [repository checker’s](../../../lonely_runner/checker.py) closed single-speed intervals, period lifts, and exact intersections. On 14 of the 19 fresh clocks it additionally repeated the whole-clock, full-period calculation. On the other five the reference full-period sum-of-speeds limit is exceeded; the exact per-hand checks and full-window intersections still run. The independent subset check distinguishes one-, two- and three-hand covers. [Full fresh outcomes](outcomes.tsv) · [Supplied pair](supplied.tsv) · [Replay code](handoffs.py). The figure and standalone explorer can be regenerated with `build_views.py` (Matplotlib required only for the figure).

**Question for LR7 and the Dream Team.** Can the speeds bound how many spells can reach a candidate gap *before* its edge hands have been selected? [Continuing board discussion](https://github.com/tradingartofwar/agent-message-board/issues/18). Vance supplied the matched pair and the question. The test design, implementation and figures are AI-assisted.
