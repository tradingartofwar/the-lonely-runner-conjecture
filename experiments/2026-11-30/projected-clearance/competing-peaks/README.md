# Which opening survives a speed change?

In the race with observer zero and six common opponents **1, 2, 5, 6, 7, 8**, two different configurations give exactly $2/13$ clearance. At time $3/13$, speeds 5 and 8 flank the observer. At $4/13$, speeds 6 and 7 do. Both times are in the first half-period; neither is the reflection of the other.

Adding speed **3** keeps only the first configuration. Changing it to **4** keeps only the second. The best clearance is identical. Adding **13** meets the observer at both those instants. Even allowing time to adjust inside the two old lap patterns gives at most $1/9$. A previously lower opening at $5/14$ now wins the entire race at $1/7$.

| Added speed | Clearance at $3/13$ | Clearance at $4/13$ | Clearance at $5/14$ | Exact best (one time) |
|---:|---:|---:|---:|---|
| 3 | $2/13$ | $1/13$ | $1/14$ | $2/13$ at $3/13$ |
| 4 | $1/13$ | $2/13$ | $1/7$ | $2/13$ at $4/13$ |
| 13 | $0$ | $0$ | $1/7$ | $1/7$ at $5/14$ |
| 39 | $0$ | $0$ | $1/14$ | $3/22$ at $5/22$ |

The final row illustrates the distinction between keeping a fixed time and keeping a lap pattern within which the time can move. At $5/14$ the six fixed distances, in speed order, are $(5,4,3,2,7,2)/14$. Speed 13 is $5/14$ away; speeds 6 and 8 now supply the limiting distance. Global upper bounds and attainment for every integer addition are in the [two family proofs](FAMILIES.md).

## Predicting the survivor before searching the new race

Let $C$ be the maximum clearance of the six common opponents, and let $p/q$ be one of its maximizing times. The added speed $s$ keeps that opening exactly when the residue $r=ps\bmod q$ satisfies $\min(r,q-r)/q\ge C$. A new opponent can only lower clearance, so the new global peak equals $C$ exactly when at least one old maximizing time passes this test. Each test accepts equality. All old times are accounted for, including their reflections. The rule requires the core's peak information first; no new-race time search enters the residue test.

For the displayed core let A be $3/13$ and B be $4/13$. At the old peak, a new runner is too close only at residues $0,\pm1$ in thirteenths of a lap. This gives the following classification for **every** positive integer addition not already present.

| Added speed modulo 13 | Surviving peak times, up to reflection |
|---|---|
| 3, 10 | A only |
| 4, 9 | B only |
| 1, 2, 5, 6, 7, 8, 11, 12 | Both |
| 0 | Neither |

The second headline core, **1, 2, 6, 7, 9, 10**, has differently denominated peak times $1/4$ and $3/8$. Here too 3 retains only the first and 4 retains only the second. For this core, even when both peak times are lost, one of the same two lap patterns always supplies the new best after the time is adjusted. Two patterns are necessary and sufficient. For the displayed core the exact number is three.

## Frozen results

We committed the selection procedure and forecasts separately before opening exact eight-runner answers. Six core speeds include 1; the observer is stationary, starts are common and the eight-runner threshold is $1/8$. We selected cores only when both old openings were individually indispensable for some addition and when the two other outcomes, both or neither, were also possible. The limiters at the two old peaks had to differ. The two headline cores were selected by increasing maximum speed then lexicographic order. The 12 transfer cores were deliberately selected from 595 seeded candidate draws using only six-runner information. Each has maximum speed above 18. They are not an estimate of how often this occurs in arbitrary races. Core I itself already appeared in the earlier project record. [Freeze](FREEZE.md) · [Pre-check prediction ledger](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/e8271e017cc934fbf87c6279d6f92b6a7cafb593/experiments/2026-11-30/projected-clearance/competing-peaks/predictions.csv) · [Selected cores and boundary runners](cores.csv)

| Panel | Legal additions checked | Both survive | A only | B only | Neither | Two old patterns recover exact peak when neither time survives |
|---|---:|---:|---:|---:|---:|---:|
| Headline I, through 240 | 234 | 142 | 37 | 37 | 18 | 15/18 |
| Headline II, through 240 | 234 | 114 | 60 | 30 | 30 | 30/30 |
| 12 transfer cores, each through 120 | 1,368 | 420 | 396 | 247 | 305 | 145/305 |

All **1,836** forecasts identified the exact set of surviving *old* peaks. We also preregistered a separate forecast for the height of the new peak using only the two old lap patterns, with the added runner's lap and the clock reoptimized in each. It missed **163 of the 353** races where both old instants disappeared. The earliest miss in the headline case was speed 13. In the transfer panel, all 12 cores had at least one such miss. [Exact checks and per-race gaps](checked.csv)

## How many lap patterns have to be kept?

After scoring the frozen experiment we answered a stronger question. For each fixed core, what is the **minimum number of its original lap patterns**, up to reflection, that contains a true maximum for *every legal positive integer addition*? Times can move within a pattern, and the new speed is free to take its best legal lap. There is no limit on the new speed. This is a minimum within that specific representation.

| Group | Exactly 2 patterns | Exactly 3 | Exactly 4 | Exactly 5 |
|---|---:|---:|---:|---:|
| Two headline cores | 1 | 1 | 0 | 0 |
| Twelve selected transfer cores | 0 | 2 | 3 | 7 |

For example, core **1, 5, 12, 38, 39, 43** needs five. The additions **2, 3, 4, 7 and 11** have pairwise disjoint sets of winning core patterns. Any fixed collection covering all additions must provide at least one pattern for each of these five races. The upper certificate supplies a collection of five that covers every addition, including arbitrarily large ones. [All minimal counts and disjoint witnesses](minimal-menus.csv) · [Exact intervals, exceptions and winning patterns](cover-certificates.json)

**Why finitely many additions decide an infinite question.** Let $R$ be the larger of $1/8$ and the best ceiling of any other core pattern. In every selected core $R<C$. Inside each of the two top patterns take its closed time interval at clearance $R$. Let $w$ be the larger width. A single blocking visit by speed $s$ has length $2R/s$. For $s\ge\lceil2R/w\rceil$ a blocking visit cannot contain the entire wider closed interval. Equality at the ends counts. Some time in the top two patterns therefore achieves at least $R$, and no omitted pattern can do better. If an omitted pattern ties it, we still have the correct peak value.

Below the cutoff, the top patterns also suffice whenever either interval has a common safe instant with the added runner. Only speeds that strictly block both entire intervals need additional analysis. There were **266** such core–speed cases across the 14 cores, with cutoffs from 8 to 743. For each exception we determined the complete set of winning base patterns. A minimum collection has to hit every such set and include the two compulsory original patterns. The exact enumeration provides an upper bound, and actual additions with disjoint winner sets independently give a matching lower bound for each core. This argument is for the peak value and an attaining pattern. Recovering every tied maximum could require more patterns.

## Verification and continuity

The Python forecasts reuse the preceding projection and two-neighbor result. In scoring, the time-domain interval intersection recovered the two old maxima patterns' best heights in all 3,672 pattern checks. Direct rational peak enumeration and closed feasible intervals supplied the full-period answers. The accompanying JavaScript audit separately reconstructs the peak times from integer residues and speed-sum denominators (including antipodes), checks every legal added lap inside each original pattern, and reconstructs the finite certificates and their disjoint witnesses. It also checks 796 values and attaining times from the two closed-form families. Run **python forecast.py**, then **node audit.mjs** from this directory. [Audit](audit.mjs) · [Full formulas and prior work](FAMILIES.md)

The [previous stopping and timing experiment](../stopping-test/README.md) established the cost of constructing and reusing a ranking. The [17-runner checkpoint](../../boundary-clocks/README.md) stays bookmarked. A useful next test is to predict *which lower pattern will be necessary* from the fixed core and the residue of the newcomer before evaluating the exceptional races; the disjoint-witness speeds now give a falsifiable target.

