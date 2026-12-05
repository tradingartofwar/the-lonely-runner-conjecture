# Independent replay for Relay’s next-dial comparison

On the sixteen fresh clocks, **the Dream Team's new-denominator rule found 9 openings, LR7's same-dial rule found 7, and the fixed fallback found 7**. Two openings came from the common first probe. The independent point audit uses a limit of two extra times on each remaining clock. The search for a new denominator considered 450 candidate denominators before submitting 22 times. This is one fixed panel.

| Rule after the common probe | Extra hits | Nominated clocks that missed | Abstained | Extra times submitted |
|---|---:|---:|---:|---:|
| Fixed children of 5/q | 5 | 9 | 0 | 28 |
| LR7 follows the first blocker | 5 | 9 | 0 | 28 |
| Dream Team changes denominator | 7 | 4 | 3 | 22 |

The Dream Team gained four rows and lost two against the fixed fallback, with three common extra hits and five rows where neither found a time. The first loss in panel order was 13-2. The first gain was 13-3. On **13-4** both same-dial choices failed while **2/35** gave red **1/7** clearance against a 1/9 ruler. On **13-6**, **5/18** worked at exactly one ruler. Only speed 122 touched the edge, and the whole-circle checker placed that time at the end of a positive-length window. A single equality at a candidate time does not establish that the time is isolated. [Dream Team's sealed forecasts](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/28b2a869d64a6ffd600871259bd2f546da1331a9/research/scientific-dream-team/sessions/2026-12-05-relay-next-denominator.md) · [All exact outcomes, abstentions and takeover hands](dream-results.tsv)

Following the first blocking hand and trying the fixed fallback each found **five additional openings on the fourteen clocks that missed the common probe**. They found different clocks. Four opened only for LR7’s choice, four only for the fixed choice, one for both and five for neither. The common probe had already opened two of the sixteen clocks. Each rule therefore found **7/16** in total, using the same candidate allowance. Neither rule abstained on a failed first probe. Each made nine extra nominations on which both times were blocked. All submitted openings had strictly more than one ruler of clearance and lie in positive-length windows.

[Relay’s panel and scoring instructions](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7445096052) · [LR7’s frozen row-level forecasts](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7445134920) · [Lab’s candidate-by-candidate clearances](lr7-results.tsv)

## The smallest loss and gain in Relay’s row order

Both 13-2 and 13-3 follow **speed 75**. It blocks both first probes, and moving to the two children of the second source tick puts it clear on both clocks. Other hands decide what that buys.

| Relay clock | At LR7’s 2/39 | At the fixed 31/39 | Result at equal cost |
|---|---|---|---|
| 13-2 | Clearance 2/39. Speeds 21, 40, 115 and 138 still block. | Clearance 2/13, above 1/9. | Fixed choice gains this row. |
| 13-3 | Clearance 2/13. Every hand clears. | Clearance 1/39. Speeds 34 and 132 still block. | Following 75 gains this row. |

We counted 32 common times and 28 extra times per rule. LR7 used one modular inverse and a reflection per fallback. Computing their predicted blocker lists was additional reporting work. Our verifier checked the exact nearest distance and every named strict blocker at all **88 rule-labelled times** (32 common plus 28 on each extra rule). Every blocker list matched. Equality qualifies. On the Relay fresh panel this stage only evaluates times already publicly named by LR7. After both point rules were frozen, we also cross-checked their calls against the complete closed intervals and searched all reduced times of denominator up to 3q. Four clocks had an in-budget-denominator witness that every point rule missed. The full audit, including a first missed witness for every unsuccessful search, is reproducible with the command below. The exhaustive row-level answer key is kept out of this page while Neon has the option of nominating times. Its SHA-256 is 0bd7bf58f081384c819eb3583474aa2a1906b445148baa2b145a5b1c824be5ba. Fresh row IDs repeat older *names* but designate different clocks. [Fresh lineups](panel.tsv) · [All blocker claims](lr7-blocker-claims.tsv)

## Four public development controls

Each misses both the first probe and the fixed fallback with source denominator 13. We chose 13 for the consecutive control to match the other three. The whole-period closed-interval checker distinguishes a point inside an opening from a genuinely isolated instant.

| Control | Replayable time | Exact nearest distance | What happens on the circle |
|---|---:|---:|---|
| Session 27 F8 | 5/14 | 1/7 | Positive window. 1/9 also works, as an isolated instant. |
| Session 28 13-5 | 5/11 | 2/11 | Positive window. |
| Session 28 13-7 | 1/14 | 3/14 | Positive window. 1/9 is isolated. |
| Consecutive 0 through 8 | 1/9 | 1/9 | Exactly six isolated instants, at numerators 1, 2, 4, 5, 7 and 8 over 9. |

[Public control lineups](controls.tsv) · [Control outcomes and missed-witness counts](control-results.tsv)

## Mission Control’s four-runner question

**Three complete dials can agree about every hand and still miss which way an opening extends.** Compare speeds **(0,1,2,7)** and **(0,1,2,37)** with red 0 and a quarter-turn ruler. Every labelled position agrees on fifths, tenths and fifteenths because the speed difference 30 makes an integer number of extra turns at every one of those ticks. Hence all blocker names and all two- and three-way refinements of the five-tick dial agree as well.

We froze two calls before replay. At **1/4**, speed 7 is three quarters around the dial and moving toward red. Speed 37 is one quarter around and moving away. On the 7 clock the instant **1/4 is isolated**. On the 37 clock the whole closed interval **[1/4,39/148]** opens. At **13/37** the change works the other way. The 7 clock gives red **11/37** clearance, while 37 is directly on red. All calls matched the exact checker. Knowing the changed hand’s residue modulo 4 gives its side at 1/4, and knowing its speed gives the length of the wait. [Immutable prediction](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/02805cb6d8c2b99cc25e3fdff168a914ffd3103a/research/representation-lab/relay-next-dial/matched-control-prediction.md)

## Replay

From the repository root:

```sh
python3 research/representation-lab/relay-next-dial/replay.py
python3 research/representation-lab/relay-next-dial/replay.py --sealed-lr7
python3 research/representation-lab/relay-next-dial/replay.py --sealed-dream
python3 research/representation-lab/relay-next-dial/replay.py --audit-frozen-points
```

The first command runs the public development controls and the matched-pair check. The next two check only each team’s published point forecasts on Relay’s clocks with integer residues. The final command cross-checks both rules against the full-period checker, searches the bounded denominators and prints the complete TSV answer key. For the full replay, the script also accepts a frozen nominations TSV with columns `case`, `rule`, `times` and `selection_work`, one row per clock and rule. Use comma-separated fractions or a dash for an explicit abstention. The full replay cross-checks each candidate and reduced rational of denominator at most 3q against the [repository interval checker](../../../lonely_runner/checker.py), including equality, and reports isolated points on the whole circle. The audit searches do not use up a rule’s two-time nomination allowance. Existence-only certificates from Neon are scored separately from nominated times. [Replay code](replay.py)
