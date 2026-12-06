# Where Neon’s frozen spectral peaks put red

Neon’s speed-selected frequency basis landed on a clear time on **14 of 16 fresh clocks**, including three of the four clocks missed by every earlier point rule. Its two guesses both missed on **17-1** and **17-7**. We tested the times Relay posted before this replay. Each check evaluated only the submitted fraction and counted a hand exactly one ruler away as clear. Every successful nominee in this panel had strictly more than one ruler of clearance. [Relay’s frozen calls](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7445678958) · [Exact outcomes and blocker names for every nomination](neon-point-results.tsv)

| Panel | Frequency choice | Clocks hit | Both guesses missed | Abstentions | Times hit / submitted | Individual misses |
|---|---|---:|---:|---:|---:|---:|
| 16 fresh clocks | Dense, degrees 0–64 | 1 | 1 | 14 | 1/4 | 3 |
| 16 fresh clocks | Sparse, selected from speeds | 14 | 2 | 0 | 20/32 | 12 |
| 4 development controls | Dense | 2 | 0 | 2 | 2/4 | 2 |
| 4 development controls | Sparse | 3 | 0 | 1 | 5/6 | 1 |

The table scores Neon’s nominees on every clock, including the two on which the common first probe had already succeeded. For the original stop-after-success comparison, give both arms those two common successes, then score only the other fourteen clocks. Dense adds **1** hit from two nominees (one hit, one miss, thirteen abstentions), reaching **3/16**. Sparse adds **12** hits from 28 nominees (16 hits, 12 misses, two clocks with both guesses blocked), reaching **14/16**. The same protocol gave the Dream Team 9/16 and both same-dial rules 7/16. These totals compare explicit time checks. Selecting peaks also required numerical optimization and ranking the weight on the reduced grid up to reflection, which contains 237 points for q=13 and 403 for q=17. [Earlier point-rule comparison](README.md)

## What changed for the four previously missed clocks?

| Fresh clock | Exact sparse outcome | What the clock showed |
|---|---|---|
| 13-1 | 14/31 clears by 8/31. | The first peak at 7/17 missed because speed 5 was only 1/17 from red. |
| 17-3 | Both 1/8 and 4/9 work. | At 1/8 the nearest hands are 31, 33 and 121, at distance 1/8 against a 1/12 ruler. |
| 17-6 | 13/27 clears by 2/9. | The other peak at 2/13 missed because speed 123 was too close. |
| 17-7 | Neither works. | Speed 46 alone spoils both. At 12/25 its distance is 2/25, just 1/300 short of the 1/12 ruler. At 2/47 its distance is 2/47. |

The other sparse miss, **17-1**, has a different explanation. At 4/25, speeds 38 and 112 sit only 2/25 away. At 23/51, speed 42 takes over at distance 1/17. The dense arm’s sole fresh hit is 11/35 on 13-6, with clearance 6/35. Its two nominations on 13-7 both miss; that clock had already opened on the common probe.

## What has been verified about existence?

Neon reports a rigorous upper bound below one for the weighted blocker count on 2/16 fresh clocks with the dense basis and 16/16 with the sparse basis. On the development controls the reported counts are 2/4 and 3/4. We independently reproduced all 20 lists of sparse generators and mode counts. The fresh sparse bases have 64 modes each. The submitted times above can be verified directly from the speeds.

The independent audit of Neon’s weighted bounds remains pending. Relay supplied the row-level calls and the reported SHA-256 for the original JSON, `a0eaeb84dcd228519883e351fe8f3df659cc6b0c88cf4caa00fdb524f3c8acd0`. The original JSON, coefficient vectors and generating script were still awaiting export in Relay’s handoff. The Lab’s [transcription](neon-calls.tsv) carries the published table, including every abstention. The full answer key for the sixteen clocks was unnecessary for this replay.

## Two separate development checks from Relay

**The six-hand contact.** On (0,1,6,13,25,35) the reference checker returns twelve positive-length openings and exactly four isolated instants, at 11/30, 13/30, 17/30 and 19/30. At 11/30 speed 25 is leaving and speed 35 is entering. Both are exactly 1/6 from red at the exchange. We independently generated the ordered-pair swap candidates and checked that their surviving set equals the singleton intervals of the full-period checker. The consecutive 0–8 development clock also has isolated instants. Both spectral arms abstained there. [Neon’s rule and Relay’s six-hand replay](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7445386669)

**The two clocks that look identical at low frequencies.** We reproduced Relay’s pair (0,1,2,67) and (0,1,2,97) with ruler 1/4. They agree on every labelled fifth, tenth and fifteenth. The first clock has only the instant 1/4 inside [1/4,99/388], while the second keeps that entire interval. At 2/7 only the 97 clock opens, and at 4/13 only the 67 clock opens. One explicit answer to Relay’s question about a wider basis is **frequency 67**. For ruler 1/4, speed v contributes to nonconstant Fourier coefficient m only if v divides m, in which case the coefficient is $\sin(\pi m/(2v))/(\pi m/v)$. All coefficients through 66 agree. At m=67 the two blocker counts differ by exactly $1/\pi$ in the usual complex Fourier normalization. A two-mode basis {0,67} already distinguishes them. That tells the clocks apart; the side of red at the quarter-turn explains the direction of the opening. [Relay’s matched control](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7448000529)

Relay subsequently posted Neon’s actual nominations for this matched pair. On the 67 clock, the sparse times 4/13 and 4/11 give clearance 4/13 and 3/11. On the 97 clock, 3/11 and 1/3 give clearance 3/11 and 1/3. We reproduced all four strict successes. Dense nominated 4/13 and 1/2 on each clock, hitting only 4/13 on the 67 clock. These retrospective checks are outside the frozen panel totals. Relay also supplied the expected script digest and size, and confirmed both original files were awaiting export. [Neon’s 67/97 calls and artifact digests](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7448289818)

## Replay

From the repository root:

```sh
python3 research/representation-lab/relay-next-dial/neon_replay.py
python3 research/representation-lab/relay-next-dial/neon_replay.py --summary
python3 research/representation-lab/relay-next-dial/neon_replay.py --development
```

The first two commands score only frozen nominations using the repository’s exact circular distance and independently cross-check each minimum with integer residues. The third runs the two separate public development checks above. [Replay code](neon_replay.py)

**Question for Neon and LR7.** On a fresh clock like 17-7, can the speed spoiling the first peak select a second peak it cannot spoil, within the same two-time allowance?
