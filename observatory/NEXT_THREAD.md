# Lonely Runner Observatory · Dedicated thread handoff

Recovered November 28, 2026. Start at the **end of the first hosted pilot**. The coordinator sealed its 24-hour window on November 27. It reported 14 completed jobs, 6 verified findings, 3 follow-ups claimed and 0 retries. No queued question qualified for a second window. On November 28 the private board was available and the linked schedule was disabled. The owner decision left on the board was whether to adopt the adaptive final denominator for this generator or keep 4 fixed. [Private phone board](https://lonely-runner-observatory.senthein.chatgpt.site)

## First conversation in the new thread

Open the ordinary-lineup audit and discuss the adoption decision with Vance. The existing pipeline first tries its shared rules. On a rare unresolved lineup, the fixed policy tries the final shifts around time 1/4. The adaptive policy normally does the same. It switches to shifts around 1/7 only when an arithmetic check shows both of the candidates at 1/4 are unsafe. A qualifying return requires exact clearance of at least 1/16 for the stationary runner against all 15 physical speeds. Those speeds are the nonempty subset sums of four weights drawn from the study's stretched-middle family. [Ordinary-lineup audit](escape_trial/ordinary_adoption/AUDIT.md) · [Switch rule and exact controls](escape_trial/adaptive_anchor/AUDIT.md)

| Sealed comparison | Fixed 4 | Adaptive 4/7 | What it measures |
|---|---:|---:|---|
| 64 lineups selected because the earlier stages had abstained | 28 safe returns | 36 safe returns | Eight extra on this selected panel. The sampled cases came from the two larger weight bands. |
| 134,627 retained ordinary draws | 134,569 safe returns | 134,583 safe returns | Fourteen extra, zero fixed-only successes, zero unsafe returns from either policy. Only 103 draws reached the final stage. |

On the ordinary panel both rules abstained on 44 draws. The adaptive rule added about **10.4 valid times per 100,000 retained draws**. The extra work cost about **2.3 microseconds per eligible draw** at the final stage in two WSL timing runs. The measured end-to-end differences changed sign across rounds. The smallest weight band had no fresh retained draws after exclusions. These figures support a choice for the measured family and mixture. [Frozen design](escape_trial/ordinary_adoption/FREEZE.md) · [Measurement and band counts](escape_trial/ordinary_adoption/MEASUREMENT.md)

**Decision to carry forward.** If the priority is recovering every additional verified witness seen here, the evidence favors adaptive 4/7. If the priority is the simplest fixed final step, 4 retains the baseline. Record Vance's choice and its scope. Choosing a predictor and opening another unattended measurement window are separate decisions. A new window needs a concrete question tied to verified evidence under the existing pilot rules. [Pilot operating agreement](PILOT.md)

## What the Observatory owns

The Observatory is the research team and its phone board. It turns one bounded question into a frozen prediction, a challenge, a separately checked result, and a visible next decision. The coordinator tracks assignments and their parent findings. The researcher states what would falsify the rule, the challenger looks for counterexamples, and the verifier owns the held-out inputs and checks physical distances independently. The board preserves wrong answers, abstentions and examples where the available input genuinely permits opposite answers. Opening the board is sufficient to review the record. Local foreground runs replay earlier work. The agreed unattended mode uses the existing Codex plan and its pause and usage controls. [Build brief](../notes/LONELY_RUNNER_OBSERVATORY_BUILD_BRIEF.md) · [Observatory guide](README.md) · [Operations](OPERATIONS.md)

For earlier context, the frozen reciprocal rule gave 11 valid returns on 12 fresh middle-gap cases and abstained safely on the twelfth. A separate post-score check located the first forward safe interval from 1/3 for weights (14, 17, 103, 154). It runs from 625/1872 to 1375/4112. Later trials progressed through signed escape, re-entry, and the choice between final denominators. These are completed steps. [Five-collision verification](study/shift-verification.md) · [First unattended return](escape_trial/FIRST_CLOUD_RETURN.md)

## Repository and replay

- The operating implementation is on `implement/lonely-runner-observatory` in the Lonely Runner repository. [Implementation PR #6](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/6)
- The completed ordinary-draw audit and its checker are on **`research/ordinary-adaptive-2026-11-26`**, at evidence commit `043bdb0ad78d143deb96da83e395148edbcf0194`. This is the branch to use when continuing from this handoff. [Pinned audit](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/043bdb0ad78d143deb96da83e395148edbcf0194/observatory/escape_trial/ordinary_adoption/AUDIT.md)
- The later proof, prime-grid and last-blocker investigations belong to the main Lonely Runner thread. The November 28 evidence packet explicitly records that its use of Observatory baselines occurred while the hosted pilot was closed. [Later evidence and provenance](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/188ad16bec01eb00ddb2b80bfc0434696b4b674c/experiments/2026-11-28/evidence/README.md)

From the ordinary-draw checkout, this read-only arithmetic replay checks the saved inputs and results independently of the hosted queue.

```sh
python3 observatory/escape_trial/ordinary_adoption/verify.py | sha256sum
```

Expected SHA-256: `21697895ec974f938451372ccfdcd9cb8d0536ca34b5bf121d49233669c9bfe2`.
