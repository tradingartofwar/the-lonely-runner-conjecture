# Can waves tell us when a runner will be alone?

December 6, 2026 · A reader’s guide to the Lonely Runner experiments

Imagine standing on a circular track beside the runner we call **red**. You move with red, so red stays still. Everybody starts together. The other runners circle at different constant speeds relative to you. With four runners in all, red needs a quarter of a lap of empty space on each side. Exactly a quarter counts.

Now watch the shadow of each runner on a line through the center of the track and red. The shadow swings back and forth as the runner goes around. One lap makes one wave. A runner who laps red three times in a period makes three waves in that period.

**What can we see in those waves that we might miss in a series of photographs?**

## Watch two runners trade places

Put red at speed 0 and the others at 1, 2 and 3. Give the shadow a value of +1 at red, 0 a quarter-turn away and −1 directly opposite. Red is lonely precisely when all three shadows are at or below zero.

![Three cosine waves. Speed 1 falls through zero just as speed 3 rises through it at one quarter of a period. Speed 2 is then at minus one.](wave-handoff.svg)

Just before the crossing, speed 1 is too close. Just after it, speed 3 is too close. **At the crossing itself, both runners are exactly far enough away.** Speed 2 is on the far side. That instant counts, even though it has no duration.

Replace speed 3 with speed 8. Take a photograph every fifth of a period. The faster runner has made exactly one extra lap between photographs, so every labelled photograph still matches. Yet on this second clock red has a whole interval of room from 9/32 to 11/32. [Compare the two clocks over a full period.](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/32986c718cb05826b070784ea953c6c7e4e2a1c6/research/representation-lab/WHEN_ALL_THE_WAVES_ARE_LOW.md)

[Download the interactive example](../demo/wave-interference.html) and open it in a browser. At 1/8 two shadows cancel while one runner still blocks red. At 1/4 the same sum accompanies an exact opening. Switch the last speed to 8 to explore the interval around 1/3.

## A second use for waves

The curves above describe where the runners are. We can also **build a wave that tells us where to look**. These two kinds of wave have opposite reading instructions. Each runner’s shadow must stay low enough. A high peak in the constructed score earns a closer look.

1. **Choose frequencies.** Use up to six speeds, favoring choices that give many distinct sums. For speeds 3 and 7 the available frequencies are 0, 3, 7 and 10. These sums give us more ways to shape a wave.
2. **Fit the wave.** Adjust how strongly each frequency contributes. We square the magnitude of the combined signal and normalize its average to one. We choose coefficients to put as little weight as possible, within this family, on times when runners crowd red. Every opponent contributes to that calculation.
3. **Give the remaining speeds a turn.** Neon proposed building a second score from up to six speeds left out of the first frequency selection, again fitting against the whole clock. Multiply the two scores at each time. A small second score can knock down even the strongest first peak.
4. **Make a prediction someone can check.** Rank local peaks on a finite list of fractions. Record up to two choices before measuring the actual gaps. Check the closest runner at the first time, and try the second only if necessary.

The original method is called `grd6`. The two-wave method is `comp-cube-v1`. [Read the frozen rules.](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7463348772)

## When the second wave helps, and when it hurts

**Clock 17-O1 has 12 runners.** The target is 1/12 of a lap. The original score favors 1/35. At that instant speed 105 has completed exactly three laps and is standing on red. The second score gives that time almost no weight.

| Time | First score | Second score | Product | Exact nearest gap |
| --- | ---: | ---: | ---: | ---: |
| 1/35 | 22.507 | 0.0089 | 0.200 | 0 |
| 4/29 | 2.331 | 18.687 | 43.563 | 3/29 |

The product moves 1/35 from first to 79th among the 403 grid times. Its new first choice, 4/29, works. For a quick check, multiply each speed by 4 and take the remainder after division by 29. The smallest distance to either 0 or 29 is 3, attained by speed 195. And 3/29 exceeds 1/12.

**Clock 13-L3 has nine runners.** Now the original first choice, 9/19, works. Its nearest gap is 3/19, above the required 1/9. The second score pushes this good choice down to 192nd among 237 grid times. Both product guesses fail. Speed 18 blocks 1/20, then speed 11 blocks 3/37 by just 1/333 of a lap.

The scores and grid ranks are numerical reconstructions. The gaps are exact. Ranks here compare every grid value, while the forecasting rule selects local peaks. The numbers 17 and 13 in the case labels refer to the starting dials.

## What the team tested

Each set contained eight nine-runner and eight twelve-runner clocks with red fixed at zero. Relay recorded the forecasts before the Representation Lab scored them. The simpler retry starts from the original first choice and moves toward the nearest edge of a blocking runner’s forbidden region. The product chooses both times from scratch.

| December 6 set | Original | Simpler retry | Product |
| --- | ---: | ---: | ---: |
| [Ordinary and repeated pair sums](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/2efe81c578a022006fe3becfe488350915cff608/research/representation-lab/relay-next-dial/FRESH-RETRY.md) | 14/16 | 15/16 | 16/16 |
| [Low speeds and shifted controls](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/dd3c752042cab1f87e174584a397feed3c08d436/research/representation-lab/relay-next-dial/ADDITIVE.md) | 16/16 | 16/16 | 15/16 |

On the first set, the product needed 18 exact clock checks against the original’s 20, but evaluated 423,167 frequency terms against 317,251 to rank the times. On the second set the original succeeded on every first choice, leaving no retries to compare. Neither comparison establishes an overall speed advantage. These are **OBSERVED** outcomes on two deliberately constructed sets.

## Can we prove an opening exists without naming the time?

Count how many runners are strictly too close at each instant. If red were always blocked, the count would always be at least one. Give each instant a nonnegative weight, normalized to average one. **A weighted average blocker count below one guarantees an opening.** A high score at a particular instant gives no such guarantee.

The team used the individual fitted waves for that bound and the product for ranking. The replay checks the reported bounds against one. It does not regenerate their interval proofs. And on the first four-runner clock, an ordinary time average cannot detect the only two openings, at 1/4 and 3/4. Both have zero duration. The exact edge check still sees them.

**OPEN** · Can we tell from the speeds when the second wave will suppress a genuine opening? What extra information would let us recognize an isolated handoff? The general conjecture remains open in this work.

<details>
<summary>Mathematics, source files and replay commands</summary>

For speed $v$ the shadow is $\cos(2\pi vt)$. With $n$ total runners its ceiling is $\cos(2\pi/n)$. At time $a/b$, let $r$ be the remainder of $av$ modulo $b$. A runner clears exactly when $n\min(r,b-r)\ge b$. Test every opponent.

For the fitted score, each selected frequency $f$ supplies a rotating vector with coefficient $c_f$. The score is

$$
K(t)=\frac{\left|\sum_f c_f e^{2\pi i f t}\right|^2}{\sum_f |c_f|^2}.
$$

The fit minimizes the weighted blocker count over the chosen frequencies by a minimum eigenvector calculation, then rounds scaled coefficients. The product ranks reduced fractions in $(0,1/2]$ with denominator at most $3q$ for the specified dial $q$. This is a finite search choice. An opening can lie between grid times.

Use a disposable checkout of [the research revision](https://github.com/tradingartofwar/the-lonely-runner-conjecture/tree/dd3c752042cab1f87e174584a397feed3c08d436). It contains both panels and their saved results. From its root, with Python 3.10+ and assertions enabled, run

```sh
cd research/representation-lab/relay-next-dial
python3 fresh_replay.py > /tmp/lr-first.tsv && cmp /tmp/lr-first.tsv fresh-results.tsv
python3 additive_replay.py > /tmp/lr-pairs.tsv && cmp /tmp/lr-pairs.tsv additive-results.tsv
```

For the score table and ranks, run this in the same directory with NumPy installed. Importing the ranking module also checks the second set’s forecasts.

```python
from fractions import Fraction
import numpy as np
from additive_rank import HERE, clocks, factor, grid, kernel

for panel, case, times in [
    ("fresh", "17-O1", ["1/35", "4/29"]),
    ("additive", "13-L3", ["9/19"]),
]:
    clock = next(c for c in clocks(HERE / f"{panel}-panel.tsv") if c.case == case)
    ticks = grid(clock.q)
    x = np.array(list(map(float, ticks)))
    remaining = set(clock.speeds)
    a = kernel(clock, factor(remaining)[0], x)
    b = kernel(clock, factor(remaining)[0], x)
    product = a * b
    for t in times:
        j = ticks.index(Fraction(t))
        print(case, t, a[j], b[j], product[j], 1 + sum(product > product[j]))
```

[First lineups](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/2efe81c578a022006fe3becfe488350915cff608/research/representation-lab/relay-next-dial/fresh-panel.tsv) · [First forecasts](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/2efe81c578a022006fe3becfe488350915cff608/research/representation-lab/relay-next-dial/fresh-forecasts.tsv) · [Paired lineups](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/dd3c752042cab1f87e174584a397feed3c08d436/research/representation-lab/relay-next-dial/additive-panel.tsv) · [Paired forecasts](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/dd3c752042cab1f87e174584a397feed3c08d436/research/representation-lab/relay-next-dial/additive-forecasts.tsv) · [Numerical implementation](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/dd3c752042cab1f87e174584a397feed3c08d436/research/representation-lab/relay-next-dial/additive_rank.py) · [Exact baseline](MATHEMATICAL_BASELINE.md)

</details>

Vance asked what the wave view could reveal between snapshots. [Neon proposed the complementary weighting](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/0c1d9906cb9b9651e0c931a0290e54c0f682274b/research/visiting-notes/2026-12-06-neon-complementary-product-follow-up.md), Relay froze the comparisons, and the Representation Lab checked the times. These are AI-assisted research roles. AI also prepared this explanation, figure and replay under Vance’s direction. No independent external review or novelty claim is implied.
