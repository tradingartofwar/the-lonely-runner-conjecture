# Two arbitrary modulo-37 lifts of a nineteen-runner lineup

**Computer-assisted proof candidate, 28 November 2026.** All runners start together on the unit circle. Keep the reference speed 0 fixed. In the nineteen-speed lineup consisting of 0,1,...,17,19, choose any two of the other eighteen speeds, say a and b. Replace them by a+37u and b+37v for arbitrary signed integers u,v. Each of the nineteen runners has a time at clearance at least 1/19. The choices of coordinates and integer lifts are independent; 0 or 1 changed coordinate is included. Separate times are allowed. This is a fixed-residue, fixed-core result, pending independent review. No priority claim is made.

## Eighteen references on one time grid

The residues are unchanged. Every nonzero residue r has two different opponents with residues r−h,r+h. For r=1,...,16 use adjacent integers. For r=17 use 15 and 19; for r=19 use 0 and 1, since 0+1=2·19 modulo 37. Thus the eighteen differences from each such r occupy at most seventeen of the eighteen unsigned nonzero residue classes; let h' be a missing class. At time (h')^(-1)/37, with inversion modulo 37, no difference takes residues 0 or ±1. Clearance is at least 2/37 > 1/19.

For r=0 all eighteen unsigned classes occur; this grid can never witness its loneliness. The remaining proof treats this runner.

## A single changed speed

If the changed absolute speed is x and 18 does not divide x, then t=1/18 works immediately for reference 0. If 18 divides x and x≥342, take t=1/18+1/(19x). The changed runner is exactly 1/19 away, and the shift is at most 1/(342·19), within the fixed opponents’ safe interval below. Thus only the 18 multiples of 18 from 18 through 324 require a separate single-lift check; the two-lift proof covers them as well.

## Two large variable speeds

Let x≤y be the absolute values of the two variable speeds. They are positive, not divisible by 37 and in different unsigned residue classes. Their unsigned classes determine their original positions: classes 1,...,17 occur as themselves and class 18 occurs as 19. Each fixed positive opponent has speed at most 19, different from 18. At time 1/18 all such opponents clear by at least 1/18. Being Lipschitz with constant v, their clearance stays at least 1/19 on the closed interval I centered at 1/18 of length L=2/(342·19), since 1/18−1/19=1/342.

A speed z blocks an open arc of total fractional length 2/19 per period 1/z. On any interval of length L its blocked duration is at most 2L/19+2/(19z): full periods contribute exactly their fraction, and an interval shorter than one period contributes at most one period's total blocked length. On I the two variable speeds together block at most 4L/19+4/(19x), which is strictly less than L when x>4/(15L)=866.4. This proves all x≥867 uniformly.

## One bounded speed and an unbounded last lift

For 1≤x≤866 and each other unsigned slot j distinct from x's slot, form the known opponents from x and all unchanged original speeds. The checker finds a rational point a/b whose safe component for these known opponents has positive width. For any speed v let f=floor(va/b). The candidate point is checked by 19 min(va mod b,−va mod b)≥b. In the scaled time coordinate 19t its closed allowed band containing a/b in unscaled coordinates is [(19f+1)/v,(19f+18)/v]. The intersection gives exact endpoint fractions l and h. A single speed y cannot cover that closed interval if y(h−l)≥2, since each connected open blocking interval has length 2/y in scaled time. Thus the only y requiring an explicit check are x≤y<2/(h−l) in class j, an exact finite range. Terminal rational times are rechecked against every relative speed with integer modular arithmetic. Exact equality counts. This logic also works when x or y is the absolute value of a negative lift.

On this certificate search: 14,331 (x,j) nodes, 1,357 explicitly checked leaves, maximum leaf speed 594. Every terminal witness had denominator at most 105. The cutoff is a sufficient bound at each node; changing the search order can change counts. The deterministic replay uses only a C++17 compiler.

```sh
g++ -std=c++17 -O2 lifts.cpp -o /tmp/lr-37-lifts && /tmp/lr-37-lifts
```

## Controls

* Replace 9 by 342 and 19 by 722. Each denominator q=1,...,19 divides an opponent speed; those grids cannot witness reference 0. The 37-grid fails by its unsigned classes. At t=3/28 the minimum distance is exactly 1/14.
* Replace 19 by −18. The stationary runner now sees absolute relative speeds 1,...,18. Its best clearance is exactly 1/19: if all relative distances were strictly greater, every pair among 0,t,...,18t would have distance greater than 1/19, contradicting the circle's total length. Time 1/19 achieves equality.
* Restriction: speed zero remains the single unchanged reference. An arbitrary nineteen-speed lineup, or lifting all coordinates in these residue classes, is outside this argument.

Run the independent exact checks of the named controls with `python3 controls.py`.
