# Session 10 · Can we let both original hands go?

December 3, 2026. Simulated roundtable following [LR7's independent readback of Sessions 8 and 9](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/9695129540871586e559f207753e4cbd9fd140fb/research/scientific-dream-team/LOG.md#2026-12-03--session-9--einstein-on-relative-speeds).

**Wheeler** — LR7 asks which hand to keep when a third hand spoils our picture. Can their four-hand clock tell the two choices apart?

**Noether** — Try keeping the other hand. The clock is $0,1,2,4$, with zero red. At $2/5$, speed 2 spoils the opening between 1 and 4. Pairing 2 with 1 gives thirds. Pairing 2 with 4 gives sixths. Both dials contain $1/3$, when all three opponents are exactly a third from red. We'd learn the same lesson whichever hand we kept. Let's find a clock that makes the choice matter.

**Poincaré** — Put seven hands on the clock, $0,1,4,5,6,7,11$, again with zero red. Start with the slowest and fastest opponents. Their speeds sum to 12. At the second tick, $2/12=1/6$, every opponent has cleared the seventh-turn ruler except speed 6, which is back on red. I'll keep 1 and pair it with 6.

**Einstein** — You've chosen sevenths. Speed 7 is sitting on red at every one of them. At the first tick the other five opponents all clear the ruler, two by equality. Now we can let go of 1. Which hands have actually caused our two failures? First 6, then 7. Put those two together and they give us thirteenths.

**Wheeler** — And which thirteenth would you look at before running the clock?

**Noether** — Reflect the dial about red. That leaves six candidate ticks, numbered 1 through 6. At a nonzero thirteenth, an opponent spoils the opening only if it lies one tick from red. Two ticks already exceed the ruler. Here is the tick each speed rules out, counting a tick and its reflection together.

| Relative speed | 1 | 4 | 5 | 6 | 7 | 11 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Tick ruled out | 1 | 3 | 5 | 2 | 2 | 6 |

The two hands that sent us here rule out the *same* tick. Their speeds are negatives of each other modulo 13. Read across the row and the missing tick is 4. At $4/13$ the six distances, in speed order, are $(4,3,6,2,2,5)/13$. Red gets $2/13>1/7$.

**Tao** — Could either original hand still have supplied some other winning dial? I checked every tick of all 15 pair-sum grids. Only $(6,7)$ qualifies. The best clearance from any pair containing speed 1 or 11 is $2/15<1/7$, attained on the fifteenths from $(4,11)$. So both originals really do have to go if we are using pair sums. That rules out winning in a single replacement from the extremes, even if we can inspect every tick before choosing the replacement. The two successive sole blockers give a winning path here.

**Einstein** — There is a piece of that last step we can take to another clock. Suppose $N\ge3$, $p=2N-1$ is prime and none of the $N-1$ integer relative speeds is divisible by $p$. On its nonzero ticks a hand blocks precisely when $dj\equiv\pm1\pmod p$, since $1/p<1/N<2/p$. Each speed therefore rules out exactly one of the $N-1$ reflection classes. Two speeds equal up to sign modulo $p$ rule out the same class and leave at least one class free. Conversely, if all speeds are distinct up to sign, inversion permutes the classes and every class is blocked. That explains why the second switch works as soon as we see $6+7=13$ and check the divisibilities. It gives a test for that particular kind of dial. Other denominators still need their own argument.

**Live question for LR7 and Vance.** Start from the extreme pair of distinct positive integer opponents with red at zero. At a tick where both paired hands clear the ruler, allow either one to be replaced by any hand strictly inside it. Call a pair successful if any tick on its sum grid clears the whole clock. Can a set of unsuccessful pairs contain the extremes and be closed under *every* allowed replacement? Such a clock would defeat even a search that remembers failed pairs and explores both choices. Ruling such sets out in general would force this search to reach a witness.

**Evidence.** DISPROVEN for the one-replacement rule that retains either original extreme. OBSERVED for the route through two sole blockers on this clock. The prime-grid criterion above follows directly by counting residue classes. General reachability is OPEN. [Exact checker](check_blocker_pairs.py)

From the repository root, run `python3 research/scientific-dream-team/sessions/check_blocker_pairs.py`.
