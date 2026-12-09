# Can a tight clock accommodate three freely chosen speeds?

A clock is tight for a chosen red hand when its largest possible clearance is exactly one average gap. We studied both the window inherited from an old qualifying moment and the full set of times when the old hands clear the shorter ruler.

**Result.** For each of the seven specified clocks in the table below, add any three distinct integer speeds different from the old speeds. Every **original** hand has a time when it is at least one new division from every other hand. The choice of time may depend on the red hand and on all three additions. The speeds have no upper bound and may have either sign. The proof uses an analytic bound and finite exact certificates. The newly added hands as observers, real additions in this three-speed statement, and arbitrary old clocks are outside this result.

The bases are six tight examples tabulated by Luis Goddyn and Erick B. Wong and their 32-hand example. Their tightness result refers to the original stationary observer. The other original observers can have more clearance. Cinna Davis already gives an all-size two-insertion result for the Goddyn–Wong acceleration family and exhibits a prescribed interval that can fail for three insertions. Our three-speed check uses the actual windows of each specified base and each conditioned branch. No priority claim is made. [Goddyn and Wong, *Tight Instances of the Lonely Runner*](https://www.sfu.ca/~goddyn/Papers/063tight_lonely_runner.pdf) · [Davis, *Two unrestricted extra speeds on a short interval*](https://itsdavis.com/solved-conjectures/results/lonely-runner-two-insertions/proof/)

## A genuine parent opening can be entirely spoiled

Take the 14 old hands at speeds 0 through 11, 13 and 24, with red at zero. The old qualifying times in the half-period are exactly 1/14, 3/14 and 5/14. At the 15-hand threshold, the whole old-safe component surrounding 3/14 is [16/75,29/135]. On it the hand at speed 14 differs from three whole laps by an amount between −1/75 and 1/135. It therefore blocks the entire component. At 1/15 the same hand is exactly one division from red, and all old hands are clear. A qualifying parent moment does give a local window, but the choice of which moment to follow can determine whether a transfer works.

## Why the paper's accelerated tight clocks pass the one-addition test

Let q be the old number of hands. For designated red zero, the unchanged speeds from 1 through q−1 are all clear at radius 1/(q+1) throughout [1/(q+1),1/q]. Under the Goddyn–Wong gcd criterion a properly accelerated speed has form d=mr, with m≥2, s=q−r≥2, and r/2≥(m−1)s (as derived in their proof of Theorem 3.1). This implies q≥(2m−1)s≥m(s+1). Consequently

$$
 m-1+\frac{1}{q+1}\ \le\ \frac{mr}{q+1}\ \le\ \frac{mr}{q}\ \le\ m-\frac{1}{q+1}.
$$

Every such speed stays clear throughout the same interval, irrespective of how many of these proper accelerations are used. For an integer newcomer of magnitude v, choose 1/(q+1) if q+1 does not divide v. Otherwise choose 1/(q+1)+1/((q+1)v). Since v≥q+1, this lies in the interval and the newcomer has clearance exactly 1/(q+1). This recovers a one-insertion consequence of the stronger two-insertion literature, with an explicit choice of time. The checker also verifies the one-insertion interval on the seven tabulated clocks and the 74-hand clock with both 70 and 72 doubled. [Prior project lap equations](LAP_EQUATIONS.md)

## How the unbounded search ends

Fix old red, subtract its speed, and take absolute values. The target is ‖dt‖≥1/N for every relative magnitude d at one common time, where ‖x‖ is circular distance to zero and N is the final hand count. Suppose the currently fixed hands already satisfy that bound on an interval of length W>0. Let k unknown magnitudes remain.

For one speed v>0 its bad time on this interval has length at most 2W/N+2/(Nv). Divide vW into whole periods and a remainder; each whole period has bad fraction 2/N and the remainder has bad phase length at most 2/N. Thus when N>2k, all k hands together occupy strictly less than the entire interval if the smallest remaining magnitude is at least

$$
 B=\left\lfloor\frac{2k}{(N-2k)W}\right\rfloor+1 .
$$

This proves all combinations above that threshold at once. For the others, fix the smallest remaining positive integer a<B and recompute the old-safe windows including a. The next window can be elsewhere on the dial. Each step fixes one speed, and all smaller choices are finite. If no positive-width interval exists at an intermediate node, this particular pruning step is inconclusive. No such node blocked the reported proofs.

At k=1 the first program uses [the earlier whole-lap equations](LAP_EQUATIONS.md) across windows, with exact rational elimination. The second program uses a separate direct test. Any v≥2/(NW) must escape an open bad band on a closed interval of width W, including the case of equality. For each smaller remaining integer it intersects the safe time intervals directly and checks the resulting witness against every original inequality. Neither program imposes an empirical speed cutoff.

It suffices to prove the stronger problem in which all new magnitudes are distinct and avoid all fixed magnitudes. A repeated magnitude or a sign change imposes the same distance inequality; extend any shorter set of distinct new constraints with unused magnitudes to reach k. The final N remains unchanged. The code retains the physical hand count when different old hands give the same magnitude after changing red.

## Exact checks

In the speed column, add stationary red zero in every case. A range 1–j includes both endpoints. The numerical columns count proof steps for the stationary red and three additions. Each case was also repeated after changing red to **every** original hand. The last column counts finite triples whose final speed the direct verifier checked individually on the stationary row. All other triples are covered by analytic bounds, including all unbounded branches.

| Base | Old moving speeds | Old → final hands | Original observers verified | Last-speed lap certificates, red zero | Direct finite triple checks, red zero |
|---|---|---:|---:|---:|---:|
| T1 | 1,3,4,7 | 5 → 8 | 5 | 612 | 73 |
| T2 | 1,3,4,5,9 | 6 → 9 | 6 | 186 | 27 |
| T3 | 1,4,5,6,7,11,13 | 8 → 11 | 8 | 252 | 140 |
| T4 | 1–5,7,12 | 8 → 11 | 8 | 111 | 16 |
| T5 | 1–11,13,24 | 14 → 17 | 14 | 182 | 67 |
| T6 | 1–17,19,36 | 20 → 23 | 20 | 259 | 212 |
| G32 | 1–29,31,90 | 32 → 35 | 32 | 431 | 667 |

The first seven pair checks and the seven triple checks use the published examples in their listed gauges. We first tested the pair panel, then froze the triple panel on the same bases. We extended the observer check from all 14 original T5 hands to all original hands of the same seven clocks. These are deliberately selected tight bases. The computation supplies 93 fixed-observer triple results, with no statistical interpretation. Both programs also check the stationary pairs at their own sharper threshold 1/(q+2). These are mathematical certificates checked by executable code; they have not been formally verified or independently peer reviewed.

Run both commands from this directory with Python 3.9 or later and assertions enabled.

- **python tight_insertions.py** runs the analytic bound and exact whole-lap certificates. [Lap-based checker](tight_insertions.py)
- **python tight_replay.py** constructs the safe intervals by successive intersections from [0,1/2] and checks all finite residual cases directly. It shares the base speed data and the analytic bound with the first checker. It does not call its window search or lap solver. Reflection in time preserves the inequalities for integer speeds with common starts. [Direct replay](tight_replay.py)

## A family where every individual opening can be spoiled

This control isolates the difference between “one window handles every speed” and “each speed leaves some window open.” Let q≥4, N=q+1, and take the q old hands at 0,1,…,q−2 and M=q(q+1)(q+2)². These are primitive clocks with red zero. Their old best clearance is between 1/q and 1/(q−1). For the lower bound, use the one-addition formula above on the consecutive q−1 hands; the upper bound follows because all pair differences among the consecutive q−1 hands occur among 1,…,q−2. Consequently their best clearance is within a factor q/(q−1) of tightness.

Every old-safe interval at the new threshold has width W≤(1−2/N)/M<2/(N²(N+1)). For its midpoint t, the N+1 phases 0,t,…,Nt have some circular gap of length at most 1/(N+1). This gives a speed 1≤v≤N with ‖vt‖≤1/(N+1). Across the interval its distance increases by at most NW/2<1/[N(N+1)], so it stays strictly within 1/N. It cannot be an old magnitude, since they are all clear there. The argument works separately on each connected component of the full circle, including any singleton.

Nevertheless every extra integer speed has some qualifying time on every one of these clocks. Apply Davis's two-insertion theorem to the consecutive q−1 hands with the two additions M and v. The consecutive magnitudes 1,…,q−2 are safe at radius 1/(q+1) throughout [1/(q+1),1/(q−1)], as seen from the two endpoints. At q=8 the direct checker independently found a spoiler for each of the **615** old-safe components on the half-period and verified coverage of all entrants via 2,051 finite witnesses and the analytic large-speed bound. This rules out a universal single-window induction even for primitive clocks arbitrarily close in relative clearance to tightness. [Two-insertion theorem](https://itsdavis.com/solved-conjectures/results/lonely-runner-two-insertions/proof/)

## Remaining question

The procedure can certify any specified base when its branches close. A base-independent proof would have to explain why a suitable window or a lap contradiction survives at every necessary stage, including when only equality remains. For the seven triple results a separate problem is making one of the three freely moving hands red. Its speed translates every old relative speed simultaneously. The 93 observer checks do not cover that extra parameter.
