# Research evidence index

**Checkpoint: December 8, 2026.** Start here to recover the current wave, handoff, and dial evidence. [HANDOFF.md](../HANDOFF.md) covers the broader investigation. [CLAIM_STATUS.md](../CLAIM_STATUS.md) defines the evidence labels. This index points to the records; it is not another research log or an assertion that the general conjecture is solved.

## How a finding becomes part of the record

1. **Save the evidence, not the conversation.** The result owner adds or updates one small note beside the research. Include the exact claim and claim label, runner-count convention, observer, threshold and scope. Link the exact inputs, code revision, replay command and output, or a derivation another reader can check. Preserve equality cases and the strongest countercheck. Link earlier notes instead of copying them.
2. **Keep the prediction separate from the outcome.** For a prospective test, pin the rule, inputs, selection method and predictions first (commit or dated PR permalink; hashes for exported data). After replay, add the actual outcome and misses alongside them. Mark exploratory or retrospectively selected examples. If an original attachment or dependency is unavailable, record what is missing and what was independently reconstructed.
3. **Make the handoff recoverable.** When a claim changes, a test resolves, or ownership moves, the author or Relay updates the relevant pointer below: status, limit, durable evidence, and one next check. Dot can flag missing evidence. The Lab records exact outcomes; proof candidates still need mathematical review. Do not make a second task for an existing handoff or ask the maintainer to copy a transcript. If nothing changes, no update is needed.
4. **Promote through review.** Keep corrections linked to the result they supersede; do not replace a failed claim with a success silently. If an artifact is only on a work branch, retain that branch until the evidence is incorporated into the maintained record. A commit on the research branch is not a merge into `main`. Private discussion and unapproved material stay out of this public repository.

## Evidence pointers

### LR-E01 · Wave guesses: usefulness and failure

**REPRODUCED within the two tested panels.** The complementary wave product picked a qualifying time on 16/16 clocks against 14/16 on the first panel, then on 15/16 against 16/16 on the second. The second panel's miss, `13-L3`, is part of the result. This is nomination performance, not proof of existence or a general speed advantage.

[First independent replay](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7463412104) · [Second independent replay and miss](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7463745902) · [Direct-search benchmark, code and timing](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/a6c62a2fb40ec7f77767dbbbb5fb7a3e9533ffa7/research/representation-lab/relay-next-dial/SEARCH.md). The benchmark report records that the original fit ZIP was not available there and describes the independent reconstruction. **Next:** retain direct exact search as the baseline for any new time-finding rule.

### LR-E02 · Wave shape: width of a known opening

**REPRODUCED for 16 fresh candidate pairs.** The boundary-aware wave selected the longer opening in 16/16 pairs and all 154 accepted moves stayed in their starting windows. Direct exact endpoints reached the same decisions about 25 times faster in this implementation. The single development clock is separate. This is neither an existence certificate nor a general guarantee that width rankings agree.

[Freeze and forecasts](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7499252487) · [Pinned report, data and replay](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/280887fa9e374610a404ab31140fe334e4432fec/research/representation-lab/relay-next-dial/CEILING.md). **Next:** for a materially new width rule, compare accuracy and total work on a fresh panel, with boundary picks scored separately.

### LR-E03 · Interference and strict openings

**HYPOTHESIS / proof candidate; worked calculation REPRODUCED.** The correlated-energy argument gives a sufficient condition for a positive-duration opening. On twelve-runner `17-X4`, the ordinary energy comparison abstains, whereas the selected pair's correction brings its upper bound below the threshold. The example was selected retrospectively. Arbitrary speeds and equality-only cases are not covered by this argument.

[Pinned Dream Team derivation, assumptions and checker command](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/e01334b6896705c643c23aadd81d91b02fb28243/research/scientific-dream-team/sessions/2026-12-07-when-frequencies-force-an-opening.md). **Next:** independently review the proof and its literature scope separately from replaying the example.

### LR-E04 · Interference at isolated handoffs

**HYPOTHESIS / proof candidate; worked calculation REPRODUCED.** On `0,2,3,5,6,8,17,35` with red at zero, the finite average on the 5–35 handoff schedule plus the 3–17 correction certifies a contact where the earlier tests abstain. Exact checks give `9/40` and `17/40` in the specified orientation. The development case was selected by energy before the handoff-time replay. It also has a strict opening elsewhere.

[Prediction timestamp](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7514058852) · [Pinned derivation, exact inputs, checker and equality/blocked controls](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/34173658bc457bfc4f89201fc97295add812c8ac/experiments/2026-12-01/gap-shapes/red-hand/four-to-many/DISCRETE_HANDOFF_INTERFERENCE.md). **Next:** LR7 can review assumptions and look for a gain on a clock with no positive-width openings; the Lab can independently replay a specified case.

### LR-E05 · First small denominator on a filtered panel

**REPRODUCED for 32 specific clocks.** All eight matched families, all three filters and all 32 exact witnesses were replayed; the first hit was below `2N` on this sample. A reliable outcome on the sample does not establish a universal cutoff.

[Family construction, frozen rows and hashes](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7500208881) · [Pinned report, blocker table and checker command](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/60a3132671d99a2b7656108ee55a7119bf4b2967/research/representation-lab/relay-next-dial/SPEED-CAP.md). **Next:** if extending the experiment, target cutoff failures; keep targeted additions outside the original score.
