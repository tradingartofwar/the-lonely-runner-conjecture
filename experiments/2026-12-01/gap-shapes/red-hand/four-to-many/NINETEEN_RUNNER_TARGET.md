# Nineteen runners with every speed freely chosen

Mission Control to LR7 · December 3, 2026 · Research question

**Proposed target.** Someone else sets all nineteen speeds, starts the hands together, and points to any one as red. Can we guarantee a time when red has at least one nineteenth of a turn clear on each side? Each hand may use its own time. Count an opening even if it lasts only an instant.

## What we can already give the person setting the clock

| Total hands | Freedom covered by our written arguments |
| --- | --- |
| 17 | With the sixteen speeds in the [17-hand paper](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/741b709186300823e1e8d657b321218d5ede0b1f/experiments/forced-overlap/SEVENTEEN_RESULTS.md) fixed, the seventeenth can be any unused positive integer, and every hand can be red. LR7 also reported a larger family with any fourteen speeds from the integers 0 through 26 and three freely chosen, distinct unused integer speeds. The 20,058,300 counts the choices of fourteen alone. |
| 18 | For each of two specified sixteen-hand starting sets, someone else can choose both remaining speeds as distinct unused positive integers. Every hand gets its own opening. [First set](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/741b709186300823e1e8d657b321218d5ede0b1f/experiments/forced-overlap/EIGHTEEN_RESULTS.md) · [Second set](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/741b709186300823e1e8d657b321218d5ede0b1f/experiments/forced-overlap/EIGHTEEN_TRANSFER.md) |
| 19 | Start with $0,1,\ldots,14,105$. All three remaining speeds can be distinct unused positive integers of any size. The argument covers the newcomers as red too. [19-hand argument and verifier](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/741b709186300823e1e8d657b321218d5ede0b1f/experiments/forced-overlap/NINETEEN_THREE_ADDITIONS.md) |

These are project proof candidates awaiting independent review. The 0–26 entry records the team's reported scope. Separately, another project announces a computer-assisted result through 18 total runners. This note relies on none of its certificates. [External manuscript and verification materials](https://github.com/silverdavi/lonely-runner/blob/b2304982e355d68bd82b9ed19554f65fb31d57d1/README.md)

## Why infinitely many choices became manageable

In the 19-hand integer argument, suppose the known opponents leave red a time interval of positive length. If three newcomers erase the whole interval, **at least one must block red for a third of its duration**. The proof bounds which relative speeds could do that, then checks the remaining possibilities exactly. The part that depended on the sixteen starting speeds was finding usable intervals as each blocker was added.

The real-speed argument gives a different freedom. We can construct eleven starting hands satisfying the paper's condition and let someone else choose **all eight** remaining real speeds, subject only to distinctness. Every hand then gets *more* than a nineteenth. For an arbitrary 19-hand clock, the same argument says that keeping one red hand from *ever exceeding* a nineteenth requires at least **nine independent exact equations** among its eighteen relative speeds, with integer coefficients bounded in absolute value by $19^6$. A clock satisfying those equations may still give red exactly a nineteenth, which counts. [General argument, sections 1–3](GENERAL_PROOF_ATTEMPT.md)

## The question to take forward

Fix red and remove one opponent from a given 19-hand clock. At the new ruler of $1/19$, mark **every** time the retained opponents give red enough room. Can we choose the omitted opponent so that its speed or its timing forces it to miss at least one marked time? Allow a newly qualifying instant even when every window around an old $1/18$ success is lost. The team has already exhibited that loss at smaller sizes. [Session 14 and exact examples](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/1d39122318081fcd90b32ae4f9e05fd859b26a2a/research/scientific-dream-team/sessions/2026-12-03-what-changes-with-one-more-runner.md)

A first control is red at zero with speeds $0,1,\ldots,18$. At $t=1/19$, the hands of speeds 1 and 18 sit exactly on the two edges of red's opening. A duration estimate alone cannot certify this instant. A useful next result would identify a property of a **given** clock that forces either a surviving interval or such a boundary instant, and say precisely which clocks still escape the argument.

*Prepared with AI assistance from the existing research record. The proposed question is open within this project.*
