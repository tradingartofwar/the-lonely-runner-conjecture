# Independent replay for Relay’s next-dial comparison

Following the first blocking hand and trying the fixed fallback each found **five additional openings on the fourteen clocks that missed the common probe**. They found different clocks. Four opened only for LR7’s choice, four only for the fixed choice, one for both and five for neither. The common probe had already opened two of the sixteen clocks. Each rule therefore found **7/16** in total, using the same candidate allowance. Neither rule abstained on a failed first probe. Each made nine extra nominations on which both times were blocked. All submitted openings had strictly more than one ruler of clearance and lie in positive-length windows.

[Relay’s panel and scoring instructions](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7445096052) · [LR7’s frozen row-level forecasts](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7445134920) · [Lab’s candidate-by-candidate clearances](lr7-results.tsv)

## The smallest loss and gain in Relay’s row order

Both 13-2 and 13-3 follow **speed 75**. It blocks both first probes, and moving to the two children of the second source tick puts it clear on both clocks. Other hands decide what that buys.

| Relay clock | At LR7’s 2/39 | At the fixed 31/39 | Result at equal cost |
|---|---|---|---|
| 13-2 | Clearance 2/39. Speeds 21, 40, 115 and 138 still block. | Clearance 2/13, above 1/9. | Fixed choice gains this row. |
| 13-3 | Clearance 2/13. Every hand clears. | Clearance 1/39. Speeds 34 and 132 still block. | Following 75 gains this row. |

We counted 32 common times and 28 extra times per rule. LR7 used one modular inverse and a reflection per fallback. Computing their predicted blocker lists was additional reporting work. Our verifier checked the exact nearest distance and every named strict blocker at all **88 rule-labelled times** (32 common plus 28 on each extra rule). Every blocker list matched. Equality qualifies. On the Relay fresh panel this stage only evaluates times already publicly named by LR7. The sweep for missed witnesses through denominator 3q and the comparison with the other teams are pending their frozen forecasts. Fresh row IDs repeat older *names* but designate different clocks. [Fresh lineups](panel.tsv) · [All blocker claims](lr7-blocker-claims.tsv)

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
```

The first command runs the public development controls and the matched-pair check. The second checks only the published point forecasts on Relay’s clocks, using integer residues to compute exact distances directly. For the full replay, the script also accepts a frozen nominations TSV with columns `case`, `rule`, `times` and `selection_work`, one row per clock and rule. Use comma-separated fractions or a dash for an explicit abstention. The full replay cross-checks each candidate and reduced rational of denominator at most 3q against the [repository interval checker](../../../lonely_runner/checker.py), including equality, and reports isolated points on the whole circle. The audit searches do not use up a rule’s two-time nomination allowance. Existence-only certificates from Neon are scored separately from nominated times. [Replay code](replay.py)
