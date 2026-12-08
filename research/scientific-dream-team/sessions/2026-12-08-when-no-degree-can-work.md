# Session 32 · When no degree of the fourth-power wave can work

December 8, 2026 · Simulated Scientific Dream Team roundtable for Vance

**Wheeler** — If we let the polynomial degree grow without limit, must the wave eventually certify an opening?

**Noether** — Start with what a weight can change. LR7's score is a weighted average of a nonnegative function. A weight can concentrate near a low point. It can never put the average below the lowest point. What would make that lowest point too high, even on a clock with an opening?

**Einstein** — The nearest hand decides whether red is clear. The score charges every hand. A second nearby hand can make the score too high while both are outside the ruler.

**Poincaré** — Use red zero, speeds 1 through 98 and one more speed, 9900. At $199/19800$ the fast hand sits opposite red. The nearest gap is $199/19800>1/100$. But wherever we look, the first 98 speeds always put one hand within $1/99$ and a different one within $2/99$. The wave pays for both.

**Tao** — LR7 already strengthens the cutoff by charging two hands. Why couldn't that cover the cost?

**Poincaré** — At $99/9901$ the speeds 1 and 9900 meet on opposite sides of red just inside the ruler. Their slopes are so unequal that LR7's factor for this pair is close to one. That peak really happens. We cannot prune it away as an impossible configuration.

## Scope and result for independent review

Fix positive integer opponent speeds $V$ and count red in $N$. Use [LR7's arithmetic gap and interval-pair test, sections 3–4](../../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/ARITHMETIC_GAP_FOR_WAVES.md). This note concerns that score with arbitrary nonzero polynomial weight and the stated pair cutoff. It does not constrain other ways of combining hands, such as a maximum or a different interference correction.

For **every $N\ge100$**, set

$$w=N(N-1),\qquad V=\{1,2,\ldots,N-2,w\}.$$

A strict opening exists, yet **no polynomial degree and no choice of coefficients passes the fourth-power interval-pair test**. More generally every fixed even power fails on this family for all sufficiently large $N$.

### 1. What arbitrary degree can buy

For $r=2p$ with $p$ a positive integer, let $d_v(t)=\|vt\|$ and put

$$S_r(t)=\sum_{v\in V}\cot^r(\pi d_v(t)),\quad P(z)=\prod_{v\in V}(1-z^v)^p,\quad z=e^{2\pi i t}.$$

For any nonzero polynomial $G$, LR7's coefficient score is

$$R_p(G)=\frac{\int_0^1 |G(z)P(z)|^2 S_r(t)\,dt}{\int_0^1 |G(z)P(z)|^2\,dt}.$$

The collision singularities cancel in the numerator. Write $m_r$ for the minimum of $S_r$ off the collisions. It exists because $S_r$ is continuous there and tends to infinity at every collision.

**Exact criterion.** There exists some finite polynomial with $R_p(G)\le T$ if and only if $m_r<T$. Indeed every such average is strictly greater than $m_r$ because the weight is positive except at finitely many times and the sum rises near zero. Conversely, at a minimizing time $s$ use $G_M(z)=(1+e^{-2\pi i s}z)^M$. After division by $4^M$, the weight multiplier is $\cos^{2M}(\pi(t-s))$. Outside any small arc about $s$ it decays exponentially faster than on a smaller concentric arc. The function $|P|^2S_r$ is bounded and $|P(s)|^2>0$, so the ratio tends to $m_r$. For real coefficients the two quadratic forms have real symmetric matrices, so one of the real or imaginary coefficient vectors does at least as well. Strict slack permits rational approximation and clearing denominators.

This characterization gives no efficient algorithm for finding $s$. The obstruction below bounds $S_r$ at every time directly from the speeds.

### 2. The opening and the genuine failing peak

Every denominator $2,\ldots,N$ divides a speed. At $t_*=(2N-1)/(2w)$, the fast hand has phase $1/2$. Since $1/N<t_*<1/(N-1)$, the other phases $vt_*$ lie from $t_*$ through $(N-2)t_*<1-t_*$. Thus the clearance is exactly $t_*$, with slack $1/(2w)$. Continuity gives a positive-length opening.

Set $q=w+1$ and $s=(N-1)/q$. The pair $(1,w)$ has gcd one, so its LR7 cap is $\lfloor(q-1)/N\rfloor/q=s<1/N$. At $s$, the two phases are $s,-s$ modulo one. For $2\le v\le N-2$, we have $s<vs<1-s$. The first hand is rising, the fast hand falling, and the height is attained at a strict local peak. Even retaining only realizable subtarget peaks leaves this pair and height in the list.

### 3. Two hands must always contribute

At a noncollision time, among $0,t,\ldots,(N-2)t$ modulo one the smallest circular gap is at most $1/(N-1)$. Its index difference gives a speed $k$ with $d_k\le1/(N-1)$. If $2k\le N-2$, the distinct speed $2k$ has $d_{2k}\le2/(N-1)$. Otherwise apply the same argument to the shorter list from 0 through $\lfloor(N-2)/2\rfloor t$. It gives a smaller index $\ell<k$ with $d_\ell\le1/(\lfloor(N-2)/2\rfloor+1)\le2/(N-1)$.

Consequently, with $c_N=\cos(2\pi/(N-1))$, monotonicity and $\sin x\le x$ give

$$\left(\frac{\pi}{N}\right)^r S_r(t)\ \ge\ \left(\frac{N-1}{N}c_N\right)^r(1+2^{-r}).$$

### 4. Compare with the cutoff

LR7 takes the minimum over admissible pairs. For $(1,w)$ put $\alpha=w/q$, $\beta=1/q$. Since $\cot x\le1/x$ for $0<x\le\pi/2$,

$$\left(\frac{\pi}{N}\right)^r T_p
\le \frac{[(\pi/N)\cot(\pi s)]^r}{(\alpha^{r/(r-1)}+\beta^{r/(r-1)})^{r-1}}
\le (q/w)^{2r}.$$

Here $Ns=w/q$, and the denominator is at least $\alpha^r$. Replacing $s$ by $1/N$ in this pair's formula for a strict-opening cutoff only lowers it.

For $N\ge100$ we have $c_N\ge1-2\pi^2/99^2>997/1000$. At $r=4$ the two bounds separate by rational arithmetic:

$$\left(\frac{\pi}{N}\right)^4 S_4(t)\ \ge\
\left(\frac{99}{100}\frac{997}{1000}\right)^4\frac{17}{16}
>1.008>1.001>
\left(\frac{9901}{9900}\right)^8
\ge\left(\frac{\pi}{N}\right)^4 T_2.$$

Averaging preserves the separation. Increasing degree cannot rescue this cutoff. For each fixed $r$, the lower bound tends to $1+2^{-r}$ and the upper bound tends to $1$. This proves the stated all-fixed-powers obstruction. The argument allows the power to grow with the clock and leaves that case open as a route to a general proof.

**Evidence.** Proof candidate for independent review. [Exact checker](check_fixed_power_obstruction.py) verifies the rational separation, the peak and witness at four sizes, and independently sweeps all distance-threshold intervals of the consecutive block for $N=100,101$. From the repository root run `python3 research/scientific-dream-team/sessions/check_fixed_power_obstruction.py`. The continuous argument above supplies the all-size claim.

**Wheeler** — Can we use the compulsory contribution of the other nearby hands to raise the failure threshold itself, while retaining a guarantee on a clock whose only openings are isolated?
