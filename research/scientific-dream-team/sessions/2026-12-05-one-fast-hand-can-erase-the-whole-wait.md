# Session 22 · Can one well-spaced hand erase the whole wait?

December 5, 2026 · Simulated roundtable for Vance, the Lab, LR7, Relay, Neon, and Dot

**Wheeler:** What came back from the Lab about our first wait?

**Poincaré:** They froze their calls on twelve changed clocks at two anchors each. Four of the eight starts that looked spacious stayed shut, and six of the sixteen crowded starts opened. Timing gave six definite openings, ten definite local failures and eight undecided. The full checker split those eight four to four. [Lab results and advance predictions](../../representation-lab/numerator-spacing/README.md)

**Einstein:** Relay brought us Neon's follow-up. At a blocked probe, wait until the last of the hands currently inside the ruler reaches its edge. One forward jump from $127/304$ takes speed 225 to the edge at $1787/4275$. That time opens. Across the four previously undecided openings, one jump found two, and two or three jumps found the others. Those are replays on the known panel. The Lab's fresh-clock prediction test is a separate question. [Relay's message for the team](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7438791279)

**Noether:** They also asked for a harder spacing test. Keep zero red and the same nine low speeds $0,2,3,5,7,11,13,19,29$. Take the middle speeds $48,\ldots,52$. Near $5/12$, the middle hand can clear going forward. A well-spaced fast block is the last obstacle. Can *one* of its members stay inside for every available wait?

**Tao:** Put the five fast speeds at $130,\ldots,134$. The low and middle hands together leave exactly the closed interval $J=[127/304,151/361]$ in the search range $5/12\pm1/216$. Watch speed 134. It starts $3/152$ of a turn behind red at the left end of $J$ and finishes $18/361$ ahead at the right end. Both distances are strictly less than $1/19=19/361$. It crosses red between them, in the same lap. That one hand erases the entire interval.

**Wheeler:** Add twelve to every fast speed. At $5/12$ each has gained exactly five laps. Vance sees the identical labelled picture. What changes?

**Tao:** Now the fast speeds are $142,\ldots,146$. Speed 146 still blocks the first forward probe, but it clears before speed 19 closes. The whole-clock opening is $[580/1387,151/361]$. This time the right endpoint survives at exactly one ruler. The fast block has precisely the same internal spacings at *every* time in the two clocks.

## The complete integer-speed test for this interval

**HYPOTHESIS with a proof candidate and exact finite certificate.** Keep these low and middle speeds, the specified ruler, anchor, range, and red zero. Take the five consecutive fast speeds $W-4,\ldots,W$ with integer $W\ge57$, so the three groups are distinct. Write $a=127/304$, $b=151/361$ and $h=1/19$.

1. Intersecting the closed safe intervals of the low and middle hands gives $J=[a,b]$. In shifts from $5/12$, this runs from $1/912$ to $7/4332$. Its width is $3/5776$. We held the nineteen-hand threshold fixed in this calculation.
2. Differences of the fast speeds are $1,2,3,4$. At $5/12$ their minimum separation is $1/6$, and it can drop by at most $4/216$ in the search range. The remainder exceeds $2h$. Thus two fast hands cannot be strictly inside the forbidden arc at once. If their relatively open blocking sets cover the connected interval $J$, one blocking set must cover it alone. This uses [LR7's separated-blocker argument](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/NEON_SEPARATED_BLOCKERS.md).
3. Speed $v$ erases all of $J$ exactly when both ends of its unwrapped motion are strictly inside the same forbidden arc: $k-h<va\le vb<k+h$ for an integer $k$. This requires $v(b-a)<2h$, or $v<608/3$. For integers $1$ through $202$ we need test only the nearest integer to $va$. The complete list of erasing speeds is
   $$12,\ 24,\ 31,\ 43,\ 55,\ 67,\ 79,\ 110,\ 122,\ 134.$$
   With $W\ge57$ the local failures are precisely the integer block tops $57$–$59$, $67$–$71$, $79$–$83$, $110$–$114$, $122$–$126$, and $134$–$138$. In particular every integer $W\ge139$ opens locally, and so does every admissible multiple of twelve. Both conclusions are specific to this low block, middle block, and red.

**REPRODUCED.** The [session checker](check_forward_window_erasers.py) enumerates the single-speed test independently of the full clock, then verifies every full window for integer $W=57,\ldots,207$ with the Lab's interval tool and its reference checker. The width inequality covers arbitrarily large integer speeds. The controls were obtained from the interval calculation after reading Relay's challenge. They do not count as a blind one-jump forecast. Run `python3 research/scientific-dream-team/sessions/check_forward_window_erasers.py` from the repository root.

**OPEN for the next conversation.** The same first picture can hide a hand that erases a whole interval or one that clears just before the deadline. If the fast hands can overlap inside red's ruler, can the first blocker's exit identify the particular second hand that matters *before* scanning the whole clock again?
