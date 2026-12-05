# Blocking handoffs · prospective test

December 5, 2026. Research base `46474607fb64919fb5daeb10b39c18be36ae7196`. Red is speed 0. All clocks have the 20 supplied hand slots and use the specified ruler **1/19**. All hands start together. The large search window is J=[723/1729,151/361]. The closed gap is G=[15163/36252,1804/4313]. The supplied 265/1994 pair is calibration. Only that pair and its common scaffold have been checked so far.

## Frozen fresh clocks

Remove 64, 120 and the final speed from the supplied complete clock. Keep the other 17 hands. Fill those three slots as follows.

* Nine boundary constructions. Independently choose a left-covering hand from (2740,397,15318) and a right-covering hand from (7672,7146,851), then add speed 120. The corresponding left exits / right entries were designed at E=4355/10412, M=3155/7543 and L=6763/16169, in that increasing order. We chose simple fractions in the early, middle and late parts of G using modular arithmetic, without a full-clock test. Predict a closed opening between the prescribed edges if the left exit is earlier, one clear instant if the edges coincide, and joint closure by both hands if the right entry is earlier.
* Two contact controls. Keep (397,7146) at the middle contact. Add speed 37715 or 7940. Predict joint closure by **three** hands with 37715 strictly inside at contact. Predict the contact survives with 7940 on a ruler edge.
* Eight matched clocks. Independently add 0 or 1729 to each of (265,397,7146). Take all eight combinations, retaining the same labelled picture at the start of J. No outcomes are used for selection. The exact row-level forecasts for these eight and the eleven designed controls will be published before checking any fresh lineup.

## Forecast rule

The fixed hands cover J before and after G, with exact contact at the gap edges. Check this reusable scaffold separately. For each added speed v and each integer lap k, the strict blocking spell is the open interval ((k−1/19)/v,(k+1/19)/v). It can reach the gap exactly when v·left(G)−1/19 < k < v·right(G)+1/19. List only those laps. The bounds are strict even when a hand touches a gap endpoint. A hand strictly inside at an endpoint does block that endpoint.

From the left endpoint, take the strict spell containing it with the furthest right exit. At each exit repeat with spells strictly containing that instant. Ties use ascending speed and then lap number. No covering spell means the frontier is the earliest opening. A spell extending strictly beyond the right endpoint closes the remaining gap. Predict a surviving opening (and its first instant), one hand closing all of G, or several jointly closing G. Record the ordered hands and which pairs overlap or only touch. An exact exit on the right endpoint still leaves that instant unless another spell strictly contains it. The greedy walk also supplies a shortest chain of spells for a closed gap. Distinguish a one-hand cover from multiple jointly necessary hands by an independent per-hand test.

## Check order and scope

Freeze a second commit with the row-level categories, first witnesses / covering chains, reachers and exact spell endpoints before running the full checker on any fresh row. Then reconstruct all feasible times on the full J independently from the repository checker's closed single-speed intervals at the fixed threshold; also compare with its full-period multi-hand checker where under its work limit. Verify the predicted first instant, single-hand sufficiency versus multiple-hand necessity, and strict endpoint behavior. Retain all forecasts, misses and abstentions. This is an exact local representation tested on designed clocks, conditional on having bracketed the gap. AI-assisted research and implementation.
