# Which two neighbors bound the first opening?

A record of passes can keep the same order for arbitrarily many events, through both first openings, while the identity of the last blocking runner changes. Two extra marks on the track recover the distinction. Put them one required clearance ahead of and behind the observer, and let them move with that observer. The order in which runners meet each other **and those marks** determines the first qualifying event, who the neighbors are on each side, and whether that instant is isolated. Turning the event back into minutes or laps requires a clock.

![Four unrolled tracks comparing the two ways an incomplete event record can give identical answers](marked-track.svg)

## Two different ways to lose the answer

**Recording only passes.** Use four runners with speeds $0,6,13,C$ and watch zero. For both $C=29$ and $C=31$, the entire list of passes through time $1/22$ is $C$ passing 0 and then $C$ passing 6. Both openings fall inside that common horizon. Speed 6 rules out every instant before $1/24$. At $1/24$ the only question is whether the fast runner has already cleared the quarter-lap mark after its return to zero.

| Fast speed | Its phase at $1/24$ | First opening | Clockwise neighbor | Counterclockwise neighbor |
| --- | --- | --- | --- | --- |
| 29 | $5/24$ | $5/116$ | 29 | 13 |
| 31 | $7/24$ | $1/24$ | 6 | 13 |

For 29, a further $1/24$ lap at speed 29 is necessary and sufficient. At time $5/116$, the three moving phases are $30/116,65/116,29/116$. For 31, the phases at $1/24$ are $6/24,13/24,7/24$. In neither race do the moving runners regroup at zero anywhere in this comparison.

**Recording only boundary crossings.** Now use $0,7,16,C$ with $C=43$ or 45. Both first openings are $1/28$. The complete sequence of boundary crossings up to and including that instant is identical. First $C$ reaches the clockwise mark, then 16 reaches it, then $C$ crosses the counterclockwise mark, then $C$ reaches the clockwise mark again, and finally 7 reaches it. At that last event the phases are $(7,16,15)/28$ for $C=43$ and $(7,16,17)/28$ for $C=45$. The counterclockwise neighbor switches from 16 to 45. The pass between $C$ and 16 occurs at $1/27$ in one race and $1/29$ in the other, on opposite sides of the opening. The boundary record identifies the releasing runner in both races and loses that other neighbor. [Recorded challenge](BOUNDARY-CHALLENGE.md) · [Independent check](boundary-checked.csv)

## Why arbitrarily long prefixes can agree

For every integer $k\ge1$, take $C_-=24k+5$ and $C_+=24k+7$ and retain $0,6,13$. At $t_0=1/24$, the two fast phases are always $5/24$ and $7/24$. In the minus race the first opening is $(4k+1)/(4C_-)$, when the fast runner finally reaches $1/4$. This time lies between $1/24$ and $5/116$, so runners 6 and 13 are still clear and 13 is the farthest clockwise. In the plus race the first opening is $1/24$ and 6 is the closest clockwise. Speed 6 excludes every earlier time up to $t_0$ in both races. These are exact first openings and both have positive duration.

Take the common horizon $H=k/(24k-2)$. It is at most $1/22$, before any of $0,6,13$ passes another. In both races the fast runner's $k$th pass of 6 is at $k/(C-6)<H$ and its $k$th pass of 13 is at $k/(C-13)>H$. It must pass the three slower runners in their fixed cyclic order. Hence both pass records through $H$ are $k-1$ repetitions of $0,6,13$, followed by $0,6$. Both first openings are included: in the minus race the fast runner reaches the quarter-lap boundary before catching 6, and in the plus race $H>1/24$. This gives identical prefixes of length $3k-1$ with different answers. For every $k\equiv1\bmod13$ the three moving speeds in each race are pairwise coprime. The checked examples go up to 158 passes. This argument compares finite prefixes. An entire period with labeled event counts can carry additional speed information. [Predictions](challenger-calls.csv) · [Exact checks](challenger-checked.csv)

## How a clock-free reader recognizes the opening

The initial clockwise order just after the common start is part of the input. Each successive event supplies the set of touching pairs, grouped at the same instant; it supplies no lengths or times. Group the objects that coincide at that event into sites. The observer qualifies exactly when it shares its site with no opponent and there are no occupied sites strictly between it and either mark on the corresponding short arc. An opponent sitting on a mark qualifies. Walking from the observer to the first occupied site in each direction returns every tied neighbor on that side.

At a meeting, distinct constant velocities reverse the incoming order of each coincident group, also at a multiway meeting. The marks and observer have the same velocity and never meet one another. Groups of simultaneous meetings at different sites reverse independently. This gives the order immediately after the event. If a first qualifying event is followed immediately by failure, the event is an isolated instant. Between events the cyclic order is constant, hence a first opening cannot occur unseen between events. The argument applies to each finite horizon for distinct real speeds and $n\ge3$.

If only the existence or identity of the releasing boundary event is wanted, one can follow who is strictly inside the exclusion arc using just labeled mark crossings, treating simultaneous entries and exits together. Recovering both neighbors can additionally require the interior pass in the 43/45 counterexample. The implementation encodes all pair meetings for convenience. It uses speeds to produce that record, gives rank labels and untimed events alone to the decoder, then looks up the returned ordinal in a separate clock array. It is a test of sufficiency, with the event order supplied. It gives neither a general time bound nor a proof that every possible race has an opening. [Frozen decoder](marked.py) · [Two replayable untimed words](untimed-examples.json)

The decoder matched **240/240 observer cases on 40 fresh lineups**, including 21 isolated first instants and 25 cases with ties for at least one nearest neighbor. It also matched all 28 observer cases on four separate fixtures, including the 16-runner progression. These were recorded before the full-period reference calculation. [Protocol](MARKERS-FREEZE.md) · [Calls](marked-calls.csv) · [Scores](marked-checked.csv)

## A bounded forecast when speeds are available

Start at the first instant the slowest relative opponent could clear. Between two successive meetings with the observer, each opponent has a single affine phase in the observer's frame. Intersect its allowable closed time interval with those of the other opponents. The latest entry must be no later than the earliest exit. If they are equal, the interval contains one valid instant. At the first intersection evaluate the smallest and largest phases to name the neighbors. This calculation can skip every pass between opponents inside a single interval. At any chosen budget, exhausting the intervals gives an abstention.

The competing local forecast chooses the nearest two immediately after the lower-bound time and extrapolates only those two on their current laps. It can miss a third runner passing between them and the observer. Every role of every lineup was scored, retaining ties for both neighbor sets.

| Panel | Observer cases | Local forecast correct on time and both neighbors | Found exactly within 1 / 2 / 4 intervals | Local invalid times | Local abstentions |
| --- | ---: | ---: | --- | ---: | ---: |
| Ordinary, 80 seeded lineups | 480 | 277 | 339 / 392 / 461 | 18 | 123 |
| Prime moving speeds, 40 selected lineups | 240 | 138 | 156 / 188 / 221 | 4 | 80 |
| Split fast group from the preceding study, 14 lineups | 98 | 74 | 84 / 86 / 90 | 0 | 14 |

Every confident interval result matched the full-period oracle, including all reported ties and singleton decisions. The local forecast found the correct time more often than it identified both neighbors, with 339, 156 and 84 correct times respectively. In the split group alone it predicted the stationary runner's first time in 14/14 races and both adjacent labels in just 4/14. The ordinary, prime and structured panels are separate and should not be pooled to estimate population behavior. [Recorded calls](calls.csv) · [Scores, including stationary-only breakdowns](summary.csv) · [Every oracle answer](scores.csv)

For the first invalid local call, watch speed 16 in $(0,3,16,18)$. At $1/8$ its nearest neighbors immediately after the encounter are 18 clockwise and 0 counterclockwise. The proposed time $9/64$ does clear both. Speed 3 has passed 18 in the meantime and is only $11/64$ clockwise from the observer. The real first opening is $13/64$, with 3 clockwise and 0 counterclockwise. A passing opponent can replace the predicted neighbor **without reaching the observer**.

The full-period peaks were computed separately. Among the 19 ordinary observer cases missed at budget four, 18 eventually reached at least $3/2$ times the required clearance. The remaining one reached $7/6$ times the requirement. All 19 prime-panel misses and all eight split-panel misses also had strict slack. The data has no threshold-tight miss; it cannot establish search behavior for such cases. [Time and best clearance side by side](peak-scores.csv)

## Continuity

The pass-order comparison was frozen at [a8e97a1](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/a8e97a17b06e92966d33e7aa1f2748ac44fd2c0f). Its calls were recorded at [e517d59](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/e517d59a183f1cc90f4cbb6b9265483c70b5d20b). The marker idea followed those results and had its own freeze and fresh panel, with calls at [e6913aa](https://github.com/tradingartofwar/the-lonely-runner-conjecture/commit/e6913aa76ead5dc06ecaa5eae555dcf0cf6f7339). The 43/45 pair is a separately recorded analytical challenge after that second test. Run forecast.py, verify.py, peaks.py, marked.py, verify_marked.py, verify_boundary.py and optionally figure.py from this directory to reproduce the tables and picture.

Rifford studies lonely times via slowest-runner rounds and coverings. The earlier [relay experiments](../../../2026-11-28/last-blocker/arrivals/six/relay-test/README.md) used ordered blocker handoffs; the [ordered-gap study](../README.md) retained labeled gap sizes at the first pass. This comparison asks what happens when numerical gaps and timestamps are removed from the input to a decoder. There is no priority claim for tracking boundary crossings or kinetic order. [Rifford, *On the time for a runner to get lonely*](https://arxiv.org/abs/2111.13688)

**Next question.** Can the neighbor on the far side be predicted while skipping most interior passes? Restrict the candidate runners using the first possible boundary exit, then freeze which interior comparisons to retain. Score the reduced record against the full marked word, including ties and isolated instants, and count the events it actually saves.
