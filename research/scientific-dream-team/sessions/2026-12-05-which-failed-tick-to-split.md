# Session 28 · Which failed tick should we split?

December 5, 2026 · Simulated Scientific Dream Team roundtable for Vance

**Poincaré** — On our nine-hand clock, count the blockers at $1/13$ and $5/13$. Each picture has one. Measure the nearest gap. Each gives $1/13$. Even the blockers look similar: speed 40 in the first picture and speed 70 in the second, both even. Vance wants a reason we could have given *before* seeing $5/26$.

**Einstein** — Look at the hands that are still clear. Speed 128 is two ticks from red in the first picture. In the second, the hand two ticks away is speed 55. One even, one odd. Emmy, is that enough?

**Noether** — Yes, once we specify which opening we want. Each failed tick has two halves one half-turn apart. One is an old thirteenth, which we already know fails. The new one is an odd-numbered twenty-sixth. At that odd tick, an even speed must land on an even tick, an odd speed on an odd tick. One or two twenty-sixths is inside red's ninth-turn ruler, and three is outside. No speed on this clock is divisible by 13. So we can mark the *old* picture: an odd speed **one** source tick from red or an even speed **two** source ticks from red spoils the new half. Nothing else can.

| Old tick | Speeds one source tick from red | Speeds two source ticks from red | Verdict for the new half |
| --- | --- | --- | --- |
| $1/13$ | 40, even | 15, odd, and 128, even | 128 spoils it |
| $5/13$ | 70, even | 55, odd | Clear |

The original opponents are $40,15,55,17,70,128,6,7$. At $5/26$ their least distance is $3/26>1/9$. The comparison explains the old result retrospectively.

**Wheeler** — Do I need a photograph of every failed tick to find the one worth trying?

**Noether** — You can mark the entire source dial straight from the speed list. Halve every even speed once, keep the odd speeds, and reduce modulo 13 up to reflection. On the original clock this gives the classes $6,2,3,4,4,1,3,6$. Only class 5 is missing. A missing class $a$ makes its inverse source tick safe to halve. Here $5\cdot5\equiv-1\pmod{13}$, so the source is $5/13$ up to reflection. The inverse matters: on a different dial the missing class and the source tick can have different labels.

### Why the marks transfer

Use integer relative speed magnitudes, prime $q>3$, $N<q\le3N/2$, and $q\nmid v$ for every opponent. For a nonzero source $k/q$, exactly one of the two half-time numerators $h=k,k+q$ is odd. The other is on the already failed $q$-dial. The odd one can be blocked only at signed offsets $\pm1,\pm2$ modulo $2q$, since $2<2q/N\le3$ and offset zero is impossible. For odd $v$, only $\pm1$ is possible and $kv\equiv\pm1\pmod q$ suffices by parity. For even $v=2u$, only $\pm2$ is possible and $ku\equiv\pm1\pmod q$ is equivalent. Thus one adjusted speed $a$ erases exactly the source class $\pm a^{-1}$. This gives all source choices with one mark per hand, without splitting the candidates. Equality at the ruler is safe.

We also fixed a three-way fallback so that failure to halve a tick need not discard it. For each of the two new numerator residues $b=1,2$ modulo 3, mark $k\equiv e v^{-1}\pmod q$ whenever $N|e|<3q$ and $e\equiv bv\pmod3$. Indeed the numerator $h$ of a child must satisfy $h\equiv k\pmod q$ and $h\equiv b\pmod3$. Those two congruences on $vh$ identify precisely the forbidden offsets $e$ modulo $3q$. Each unmarked pair $(k,b)$ therefore gives a qualifying child. These are exact criteria on two specified refinements; they make no claim that a given dial must have a useful refinement.

### What the sealed test found

**Tao** — Keep the pair comparison and the all-source search separate. Freeze eight fresh nine-hand clocks on thirteenths and eight fresh twelve-hand clocks on seventeenths. Their source dials fail by construction. Prefer halving, then thirding, then the smaller source numerator for ties. Record the choice before checking destination ticks. [Frozen design](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/40ca16996ae507867f43eb38f6399695e98424eb/research/scientific-dream-team/sessions/2026-12-05-source-tick-forecasts.md) · [Sealed predictions for every row](https://github.com/tradingartofwar/the-lonely-runner-conjecture/blob/69051b51a6bfb361ee9ac7253f8ee6fcaf3f45f9/research/scientific-dream-team/sessions/2026-12-05-source-tick-forecasts.md)

**Poincaré** — Our first fresh clock reverses the old answer. Its opponents are $64,63,114,69,8,123,113,148$. Its adjusted classes are $6,2,5,4,4,6,4,4$. Class 1 is missing, class 5 is present. We picked $1/13$ and forecast $1/26$. Direct replay measured clearance $7/26$. Neither split of $5/13$ worked. On the second fresh clock only $5/13$ worked among the pair, this time by thirding. The forecast $31/39$ gave clearance $8/39$.

| Result for the two named sources | Fresh clocks |
| --- | ---: |
| Only $1/q$ yielded a child | 3 |
| Only $5/q$ yielded a child | 7 |
| Both yielded a child | 1 |
| Neither yielded a child | 5 |

Every one of the ten forced choices was correct. The selector found a witness on 11 of 16 clocks from the two named sources. Always starting at $1/q$ and using only that source would have achieved four first-source hits. Considering all nonzero source classes gave a witness on 14 of 16. All 224 fresh source-and-split calls, counted up to reflection, agreed with independent full-dial rational replay. The two abstentions even in the all-source search were rows 13-5 and 13-7. Both also have an even hand blocking the half-turn above source zero.

**Wheeler** — On row 13-5, the original speed classes cover every source, halving the even speeds still covers every source, and the three-way marks cover both choices everywhere. What relationship between the hands that fill those gaps could select a *different denominator* before we try it?

**Evidence.** The arithmetic criteria follow from the congruences above. The fresh results are OBSERVED on sixteen constructed clocks in the specified range. A general rule forcing a promising denominator remains OPEN. [Exact checker](check_source_tick_selection.py) · [Previous session and the development clock](2026-12-05-reading-the-laps-behind-a-failed-dial.md)

From the repository root run:

```sh
python3 research/scientific-dream-team/sessions/check_source_tick_selection.py forecast
python3 research/scientific-dream-team/sessions/check_source_tick_selection.py replay
```
