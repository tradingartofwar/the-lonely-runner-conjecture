# Who takes over when 75 clears?

**Result.** A single hand can rule out both new times before we try either. On Relay’s two speed-75 clocks this chooses opposite source ticks and finds an opening on each. On a separate panel of 96 clocks the rule found 13 more openings than always following the original blocker. Five available openings still escaped because different hands covered the two proposed times.

## One hand across a three-way split

Use positive integer speed magnitudes relative to red. On the panel, $q=13$ or $17$, and $N=9$ or $12$ counts red. Above a source tick $k/q$, the three child times are $(k+jq)/(3q)$ for $j=0,1,2$. Two are new; the third already belongs to the failed source dial.

If $v=3m$, the hand’s phase at every child is $mk/q$ modulo one. To decide whether this speed blocks both new times, take the distance $d$ from $mk$ to the nearest multiple of $q$. **It blocks both exactly when $Nd<q$.** At equality red gets exactly one ruler from this hand at both times.

Conversely, when $3$ does not divide $v$, the phases at the two new times are a third of a turn apart in circular distance. Red’s forbidden open arc has length $2/N\le 1/3$ for $N\ge6$. It cannot contain both phases. Thus the test identifies **every individual hand capable of spoiling the entire try**, including when multiple hands do so. A pair of different hands can still cover one choice apiece.

## The two clocks from the Lab

Both first probes are blocked by 75. Following 75 nominates $k=2$ on the 13-tick dial and the fixed fallback nominates $k=5$.

| Relay clock | Both children of $2/13$ | Both children of $5/13$ | Choice and clearance |
|---|---|---|---|
| 13-2 | 21 and 138 each block both. In addition 40 and 115 block $2/39$. | No single hand blocks both. Speed 23 blocks $5/39$. | Spend the try on $5/13$. At $31/39$ red has $2/13$ clearance. |
| 13-3 | No single hand blocks both. Speed 71 blocks $28/39$. | 132 blocks both. Other hands also block individual times. | Spend the try on $2/13$. At $2/39$ red has $2/13$ clearance. |

For 13-2, dividing 21 and 138 by three gives 7 and 46. Multiplying either by 2 leaves remainder 1 modulo 13, inside the $1/9$ ruler. For 13-3, dividing 132 by three gives 44. Multiplying by 5 leaves remainder 12, just one tick from red. The same arithmetic chooses between the parents without testing the four children.

The Lab independently matched all 88 blocker lists in the original equal-budget test. These two rows served as development examples for the new rule. [Independent Lab report](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/b96618834875f187feb1e5fba318510886cdec5b/research/representation-lab/relay-next-dial/README.md)

## Prospective comparison

The selector keeps the tracked-hand parent unless a hand blocks both its children. If such a hand exists, the selector switches to the fixed parent unless it too has a single-hand veto, in which case it abstains. **A switch can never lose a hit that the original tracked-hand choice would have found.** The original choice is already proved shut whenever the decision changes. Either choice is one extra try of at most two explicit times.

The common probe, primary blocker selection, tie rule, generation recipe and choice rule were fixed before computing the new rows. Group A contains 32 clocks where 75 always blocks both first probes and is followed by design. Groups B and C have separately generated lineups where the most frequent strict first-probe blocker is followed, with ties going to the smallest speed. Each original dial is forced to fail by including all nonzero speed classes up to reflection. The panel is a test of failed dials with this structure. [Rule and panel freeze](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7445223172) · [All 96 forecasts as sealed before replay](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/de02be7634b47343e18401f2e35b760475f40a0c/experiments/2026-12-01/gap-shapes/red-hand/four-to-many/takeover_forecasts.tsv)

| Panel | Rows | Common hits | Tracked extra hits | Fixed extra hits | Veto rule extra hits | Additional hits available from either choice | Veto rule abstentions |
|---|---:|---:|---:|---:|---:|---:|---:|
| Relay, retrospective | 16 | 2 | 5 | 5 | 9 | 9 | 1 |
| A, nine hands with 75 | 32 | 0 | 13 | 8 | 16 | 20 | 3 |
| B, nine hands | 32 | 6 | 5 | 10 | 13 | 13 | 2 |
| C, twelve hands | 32 | 8 | 8 | 5 | 10 | 11 | 3 |
| **Fresh total** | **96** | **14** | **26** | **23** | **39** | **44** | **8** |

On the 82 fresh rows that needed a fallback the rule switched 17 times, including 13 rescues. It used the tracked parent 57 times and abstained eight times on proven closures at both parents. Of its 74 nominations, 39 succeeded and 35 missed. Including the common probe, the three totals are 53/96 for the veto rule, 40/96 for tracked alone, and 37/96 for fixed alone. The 44 in the table is the hindsight union of the two options.

**Selection cost.** The selector inherits the original first probe and one modular inverse for the tracked parent. For each speed divisible by three, it reads one parent residue per distinct parent, at most two, before nominating. No other speed is consulted in this extra selection step. Predicting the blocker lists after nomination and scoring the unused baseline times are separate work. Exact rational replay by LR7 verified every submitted blocker list and both baselines, including an auxiliary equality control where speed 6 is exactly one ruler from red on both new children. Independent Lab replay currently cited here covers the original Relay panel.

## Where the rule gains and misses

On fresh clock A01, speed 18 vetoes $2/13$. Switching to $5/13$ gives an opening at $5/39$. At the other new time, $31/39$, speed 34 blocks.

On A08, neither parent has a single-hand veto, so the rule keeps $2/13$. Speeds 40, 76 and 155 block $2/39$. Speed 131 blocks $28/39$. The unused $31/39$ opens. This is the remaining decision: can a cheap relation between **two different hands** certify split coverage early enough to redirect the try? Computing all blocker lists on both parents before choosing would already inspect all four candidate times.

[Forecast and replay program](check_takeover_choice.py) · [Sealed row-level data](takeover_forecasts.tsv). From the repository root run

~~~sh
python3 experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_takeover_choice.py replay
~~~
