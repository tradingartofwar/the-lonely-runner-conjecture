# Prospective second-adjustment test · December 5, 2026

Base `719c36bae2134067ca94ea1fee5f5dbcdc50774d`. The previous [eight timing abstentions](../numerator-spacing/outcomes.tsv) are development data with known answers. Both rules below were designed using those eight. No held-out second adjustment or interval result was evaluated before this freeze.

## Fixed new panel and first screen

Use red 0, final ruler h=1/19, the two anchors a=1/12 and 5/12, and closed adjustments ±1/216. Cross all of the following to give 24 new nineteen-hand clocks, 48 neighborhoods.

* The nine low hands are 0,2,3,5,7,11,13,19,29, or replace only 7 by 91. Those two low groups have identical anchor pictures but a moving hand can arrive from outside the groups used for the forecast.
* Five middle hands have speeds U+j p, five fast hands W−j q, for j=0,…,4. Use U=36 or 60 and W=168 or 197. Use (p,q)=(1,1),(5,5),(2,3). The last changes the middle and fast spacings independently.

Use the previous timing screen unchanged. Try first times a ± h/U. A passing first probe resolves its neighborhood as open. At 1/12 the low speeds 13 backward and 11 forward bound movement by C=(1/12−h)/v in the respective direction. At 5/12 use 29 backward and 19 forward. Each low hand blocks continuously from just beyond its deadline through the edge of the search because v/216 < 1/12+h. If both deadlines are strictly less than h/U, call shut. Keep all remaining neighborhoods as the prospective second-adjustment test. Save every screen, including every first-stage success and every abstention.

## Two locked rules, two separate questions

Work outward in each direction s=−1,+1 independently. At the first probe t=a+s h/U identify the actual strict blockers. A blocker v is near a unique integer lap k. It first reaches the ruler in this direction at T=(k+s h)/v. No possible opening is skipped between t and T because v stays strictly inside until that endpoint. The middle hand U covers everything strictly before the first probe in this direction.

1. **First blockers only.** Take the farthest outward T among the hands inside at t. Break a tie by the smallest original speed. Predict this exact time will work if it is within the low-hand deadline and the search range, counting equality. If it is strictly past the deadline, certify this whole direction shut.
2. **Follow that hand's group.** At the proposed exit read only the speeds in the selected hand's named group (low, middle or fast). If more members are strictly inside, jump to the farthest of their first outward exits, retaining the same tie-break, and repeat within that group. Stop at its first clear point or when a jump passes the deadline. Predict the point will clear all hands or certify the direction shut, respectively. No other group's positions at a proposed second point enter this forecast. At a handoff, a new strict blocker must cover the old endpoint for a jump to continue; two open blocking intervals that merely touch leave that instant intact.

A certified shut direction has an unbroken sequence of obstructions, followed by its low-hand deadline. A proposed time is a falsifiable prediction: an outside hand can spoil it. The group steps terminate because they visit strictly increasing outward exits from finitely many laps in a bounded window. Two certified shut directions imply a shut neighborhood. Otherwise predict an opening at one or more specific proposed times. Score a predicted time only if that exact time passes. Count separately directions, neighborhoods with a correct witness, false open calls, and correct existence calls whose proposed points all fail.

## Freeze and check order

Publish a second commit listing each new clock/anchor, its first-screen status, original blockers in each undecided direction, selected speeds, paths and exact candidate times or shut certificates for each rule. Only then run the full checker on the new clocks or examine outsiders at the candidate times. Use both the whole-period repository checker and the Lab's local sweep, preserving endpoints, every misprediction, and every full opening. All design, code and calculation in this session are AI-assisted.
