# Frozen test of the handoff from speed 91 · December 5, 2026

Representation Lab, following the [three previous misses](../second-adjustment/README.md). Base `6e4f73556d9d8fa17c9c9d9945a4b47b0df13662`. The three named misses are development evidence. The following new panel and scoring rules are fixed before generating its forecasts or checking any new clock. AI-assisted experiment.

## Event, deadline and forecast

Use integer speeds, red 0, h=1/19, near 5/12. Speed 91 exits forward at T=723/1729. Speed 19 reaches the closing edge at D=151/361. We ask about the closed interval [T,D]. The remaining time is exactly 4/32851. We score each hand strictly inside at T, including hands already blocking alongside 91 just before T. A hand touching either ruler edge at T is clear then.

Before examining any new full-clock result, generate a lookup from speed residue to signed dial ticks: for each r from −90 through 90, list v ≡ 837r (mod 1729). Here 837 is the inverse of 723 and the ruler is 91 ticks. Apply that lookup to the middle and fast speeds. Predict all matching hand identities and their groups, including simultaneous blockers, and explicitly predict “none” on rows with no match. For each match predict its first ruler exit E=T+(91−r)/(1729v). Compare 19(91−r) with 4v. Smaller means exit before D, equality at D, larger after D. A late exit from any one initial blocker rules out all of [T,D]. The comparison uses just its speed and the lookup entry.

A separate, falsifiable whole-clock forecast: if no hand takes over, predict red clears at T. If one or more take over, predict red clears when the last of those initial blockers reaches its exit, provided that time is at or before D. Otherwise predict the interval shut. A different hand can arrive mid-wait. Save the entire initial blocker set, exit and deadline calls, proposed time and shut calls **before evaluating any new clock at T, at a predicted exit, or with the interval checker**. The forecast stage uses only precomputed speed residues and rational travel arithmetic.

## Held-out clocks

All clocks have the same nine low hands, 0,2,3,5,91,11,13,19,29. These four designs include every combination or listed row, without outcome-dependent screening.

* Sixteen matched clocks: middle speeds U through U+4 for U=60,84; fast speeds W−jq+L for j=0,…,4, W=174,198, q=1,5, L=0,1729. The lift preserves every fast position at the 91 exit, while changing how long those hands need to leave. These are new full lineups.
* Two deadline controls: middle 60–64; fast (120,132,144,156,342) or (120,132,144,342,703). These test one or two potential exits exactly at D.
* An opposite-edge control: middle 60–64; fast (120,132,144,156,1638). At the 91 exit, a hand starting on the opposite ruler edge can enter immediately afterwards. Keep a qualifying instant.
* A potential handoff after the handoff: middle 60–64; fast (120,132,144,1638,1894). This challenges the extra whole-clock forecast while keeping the initial-handoff question fixed.

After freezing the row-level calls, compare the lookup to direct positions for every opponent at T, each predicted release to the first feasible time from the repository’s single-hand checker, and the predicted clock witness to all exact closed windows in [T,D], using both full-period and local checkers. Keep every miss and any endpoint-only success. Count independent clocks and individual blocker occurrences separately. As a speed-only extension, enumerate the integer speeds that strictly overrun D or meet it exactly. The general obstruction duration is less than or equal to 2h/v, so checking through speed 864 suffices for both categories here.
