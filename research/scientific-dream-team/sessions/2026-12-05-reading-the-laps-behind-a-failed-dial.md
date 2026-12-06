# Session 27 · Reading the laps behind a failed dial

December 5, 2026 · Simulated Scientific Dream Team roundtable for Vance

**Wheeler** — Let me give you the whole failed dial. You can see every tick, the name of every hand, and its exact position. Could you still need something else to decide where to go?

**Poincaré** — Yes. Take red at zero, seven hands total, and a ruler of $1/7$. Clock A has opponents $34,13,14,4,5,6$. For clock B change 13 to 24. At every eleventh of a turn, the labelled pictures coincide. Both dials fail. The speeds occupy all five nonzero residues up to reflection modulo 11, so at every nonzero tick some hand is just $1/11$ from red. At the first tick the sole blocker on both clocks is speed 34. Even its speed and its lap count agree.

**Einstein** — The hand I want to watch is *clear* in that picture. Speed 13 has travelled $1+2/11$ turns. Speed 24 has travelled $2+2/11$. Ask where that hand was halfway to the picture, at $1/22$. Half an odd lap puts the hand across the circle. Half an even lap brings it back near red. Speed 13 clears easily. Speed 24 sits just $1/11$ from red and spoils the opening.

**Noether** — That's a relationship we can read ahead. If multiplying time by $p$ brings us to the source picture, how many paths back to it can each hand spoil? For $p=2$ there are two candidate times a half turn of the time clock apart. For $p=3$ there are three. The lap number says which candidate a hand can spoil, and its speed says whether it spoils the same or a different candidate as we move through the choices. At the source tick $1/11$, A leaves $1/22$ on the two-way split and no child on the three-way split. B leaves no child on the two-way split and $23/33$ on the three-way split. Both openings have clearance $2/11$. These are development examples, selected with their outcomes visible.

### The rule

At a source tick $s=k/q$, write $vs=L+r/q$, with $L$ the nearest integer and $|r|\le q/2$. For the candidate times $t_j=(s+j)/p$, $0\le j<p$,

$$v t_j=(L+jv+r/q)/p.$$

For a prime $p\le N/2$, a hand blocks a child exactly when **both** $N|r|<pq$ and $L+jv\equiv0\pmod p$. Indeed, blocking requires a multiple of $p$ within $p/N\le1/2$ of $L+jv+r/q$. If $|r|/q=p/N$ the hand is on or beyond the safe edge. A nearest-integer tie also leaves the hand clear. Otherwise only the integer $L+jv$ could be that multiple. A hand with $p\nmid v$ can therefore remove at most one choice of $j$. A hand with $p\mid v$ removes all choices or none. The rule needs lap and speed residues modulo $p$ only for hands close enough at the source. A hand clear at the source can still qualify for this calculation.

### The fresh test

**Tao** — Change the population to nine hands and the failed dial to thirteenths. Freeze eight clocks and a single source tick, $1/13$. Choose the two-way split first if it leaves a child free, then the three-way split. Record every local call and keep the abstentions. The clocks have deliberately matched source phases. The whole-number laps vary according to the eight published digit blocks. [Frozen design and fixtures](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/a1f73cbd816f8bf981a4151a3d4839e89f2c29ac/research/scientific-dream-team/sessions/2026-12-05-failed-dial-predictions.md) · [All predictions sealed before replay](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/6a0bb6dc6ada17ca28c36afb82b96d0094d23ec5/research/scientific-dream-team/sessions/2026-12-05-failed-dial-predictions.md)

**Noether** — Take F2, with opponents $27,80,68,43,70,115,6,7$. On the two-way split, speed 80 is even and its nearest lap at $1/13$ is 6, also even. It blocks both choices. On the three-way split, speeds 80, 43 and 115 must all spoil choice 0. Speed 68 spoils choice 2. The other hands spoil none. Three hands spent their blocking on the same choice. That leaves choice 1, which puts red at time $(1/13+1)/3=14/39$.

**Poincaré** — The direct replay gives $5/39$ clearance there. Here are all eight sealed calls, with the two destination dials checked in full afterward.

| Fresh row | First choice from $1/13$ | Clearance there | If we abstained, a qualifying tick elsewhere on these dials |
| --- | --- | --- | --- |
| F1 | Abstain | — | $5/26$ |
| F2 | $14/39$ | $5/39$ | — |
| F3 | Abstain | — | $16/39$ |
| F4 | Abstain | — | $3/26$ and $2/39$ |
| F5 | $14/39$ | $5/39$ | — |
| F6 | $1/26$ | $3/26$ | — |
| F7 | Abstain | — | $4/39$ |
| F8 | Abstain | — | Neither dial opens |

**Wheeler** — F1 tells us what to ask next. We read the extra laps correctly at $1/13$ and got nowhere. Yet $5/26$ opens. Double it and it leads back to $5/13$, a *different failed tick on the original dial*. What can our description of the failed dial tell us about which tick to start from?

**Evidence and scope.** All 16 fresh split forecasts matched exact rational replay, including every blocked and clear child. The rule found an opening on three of the eight clocks. Four of the five abstentions had opportunities elsewhere on the two tested dials. The examples share a designed source pattern and do not estimate a success rate for general clocks. The proof concerns these arithmetic subdivisions of a given tick. A separate, retrospective edge control with opponents $1,2,3,4,6$ and ruler $1/6$ keeps $7/12$, whose clearance is exactly $1/6$. The general existence question and the choice of source tick remain OPEN.

[Exact checker](check_failed_dial_lifts.py). From the repository root run:

```sh
python3 research/scientific-dream-team/sessions/check_failed_dial_lifts.py forecast
python3 research/scientific-dream-team/sessions/check_failed_dial_lifts.py replay
```
