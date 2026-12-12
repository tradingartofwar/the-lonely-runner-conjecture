# The fixed-power vs. growing-power dichotomy for cotangent wave certificates

**Date:** December 12, 2026  
**Status:** Proof candidates for independent review; finite and rational-interval checks **REPRODUCED** / **OBSERVED** with exact integer/rational arithmetic. No novelty claim or general LRC proof is implied.  
**Context:** Independently audits and continues [LR7's arithmetic wave-gap certificate](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/ARITHMETIC_GAP_FOR_WAVES.md) (`e074fa8d`) and [Dream Team Session 32](../../research/scientific-dream-team/sessions/2026-12-08-when-no-degree-can-work.md) (`02cfcc19`), directly answering Wheeler's closing question: *"Can we use the compulsory contribution of the other nearby hands to raise the failure threshold itself, while retaining a guarantee on a clock whose only openings are isolated?"*

Run from the repository root:

```bash
python3 research/dec12-continuations/check_wave_dichotomy.py
```

---

## 1. Summary of results

Fix total runner count $N \ge 3$ with common start, red stationary at speed $0$, positive integer opponent speeds $V$ ($|V| = N-1$), and target clearance $1/N$ (equality qualifies). For an even power $r = 2p$ ($p \ge 1$), let

$$d_v(t) = \|vt\|, \qquad S_r(t) = \sum_{v \in V} \cot^r(\pi d_v(t)), \qquad F(t) = \min_{v \in V} d_v(t), \qquad H(V) = \max_{t \in [0,1]} F(t).$$

Recall from `ARITHMETIC_GAP_FOR_WAVES.md` that for any nonzero polynomial $G$, LR7's weighted Parseval score is

$$R_p(G) = \frac{\int_0^1 |G(z)P(z)|^2 S_r(t)\,dt}{\int_0^1 |G(z)P(z)|^2\,dt}, \qquad P(z) = \prod_{v \in V} (1 - z^v)^p, \quad z = e^{2\pi i t},$$

and from Session 32's Exact Criterion that a finite integer polynomial $G$ satisfies $R_p(G) \le T$ if and only if $m_r(V) := \inf_t S_r(t) < T$.

We establish a sharp two-sided dichotomy:

1. **Theorem 1 (Universal impossibility for *all* interval-local cutoffs at any fixed power $r = 2p$):**  
   On Session 32's family $V_N = \{1, 2, \dots, N-2, w\}$ with $w = N(N-1)$ (which has a strict opening for every $N \ge 3$), for **every** fixed even power $r = 2p \ge 2$ and all sufficiently large $N$ — and certified by pure-rational arithmetic for **all $N \ge 100$ at $r = 4$** — the strictly failing collision-free interval $I_{\mathrm{fail}} = \left(\frac{N-2}{w}, \frac{1}{N}\right)$ contains an explicit point $t_0 = \frac{2N-3}{2w}$ where
   $$S_r(t_0) \;<\; \inf_{t : F(t) \ge 1/N} S_r(t).$$
   Consequently, the global minimum $m_r(V_N)$ is attained strictly inside a **failing** collision-free interval. Therefore **no** cutoff $T$ proved interval-by-interval on failing collision-free intervals — even using all $N-1$ hands simultaneously or an exact interval-minimum oracle — can satisfy $m_r(V_N) < T$. No polynomial weight $G$ of any degree can pass any interval-local cutoff on $S_r$ for any fixed $p$.  
   *(Exact sharp crossovers for $t_0$: certified at $N = 11$ for $r = 2$ and $N = 45$ for $r = 4$, with concrete winning counterchecks beating $S_r(t_0)$ at $N = 10$ and $N = 44$.)*

2. **Theorem 2 (Completeness & crossover scaling when $r = 2p$ is allowed to grow):**  
   Conversely, allowing the power $p$ to grow with the clock makes LR7's **existing** two-hand test $R_p(G) \le T_p(V)$ **complete** for **every** passing clock (including strictly tight clocks whose only openings are isolated equality points):
   $$H(V) \ge \frac{1}{N} \quad\Longleftrightarrow\quad \exists\, p \ge 1,\;\exists\, G \in \mathbb{Z}[z] \setminus \{0\} \text{ with } R_p(G) \le T_p(V).$$
   Specifically, any even power $r = 2p > \frac{\ln(N-1)}{\ln(\cot(\pi B)/\cot(\pi/N))}$ suffices (where $B = \max_{a<b} B_{ab} < 1/N$). Moreover, on Session 32's $N = 100$ clock $V_{100}$, logarithmic power **$r = 10$ ($p = 5$)** already satisfies $S_{10}(199/19800) < T_5(V_{100})$ (certified with exact rational enclosures), proving a finite polynomial certificate exists at $p = 5$.

---

## 2. Independent audit of the December 8 baseline (`REPRODUCED`)

Before extending the theory, we independently ran and audited the three December 8 scripts on `research/nov28-missing-representation` (`cfed201b`):

- `check_wave_gap.py` (`e074fa8d`): passed (all three control certificates `Z20`, `Z28`, `Z30`, minimal-degree checks, and $p=8$ replays reproduced). Line-by-line audit of Section 3 confirms that concavity of each tent $d_v$ on a collision-free interval $I$ yields $d_a(t) \le h + a(t-s)$ and $d_b(t) \le h - b(t-s)$ on all of $I$, and $h < 1/N \le 1/3 < 1/2$ rules out single-hand apex peaks, so convexity of $\cot(\pi x)$ and Hölder are valid without hidden edge cases.
- `check_fixed_power_obstruction.py` (`02cfcc19`): passed. Line-by-line audit confirms the Exact Criterion, the pigeonhole bound (including both parities of $N$ in $\lfloor(N-2)/2\rfloor + 1$), and the rational separation for $N \ge 100$.
- `check_three_dial_family.py` (`cfed201b`): passed (2,100 family checks, 73 first-denominator scans, 10,265 short prime-dial controls).

---

## 3. Proof of Theorem 1 (Universal interval-local obstruction)

Fix $N \ge 5$, $w = N(N-1)$, $V_N = \{1, 2, \dots, N-2, w\}$, and an even integer $r = 2p \ge 2$.

### Step 1: A self-contained Three-Distance decomposition on every winning time

Let $t \in (0, 1)$ be **any** winning time of $V_N$, so $\|vt\| \ge 1/N$ for all $v \in V_N$. Consider the $N-1$ points $P_j = \{jt\} \in [0, 1)$ for $j = 0, 1, \dots, N-2$. Since $\|(j-i)t\| \ge 1/N > 0$ for $0 \le i < j \le N-2$, these points are pairwise distinct.

Choose $a, b \in \{1, \dots, N-2\}$ attaining the closest clockwise and counterclockwise distances from $0$:

$$x_1 = \{at\} = \min_{1 \le v \le N-2} \{vt\} \ge \frac{1}{N}, \qquad y_1 = 1 - \{bt\} = \min_{1 \le v \le N-2} (1 - \{vt\}) \ge \frac{1}{N}.$$

1. **$a + b \ge N - 1$.** If $a + b \le N - 2$, then $(a+b)t \equiv x_1 - y_1 \pmod 1$: equality $x_1 = y_1$ would force a collision $\|(a+b)t\| = 0$, while $x_1 > y_1$ gives $\{(a+b)t\} = x_1 - y_1 < x_1$ and $y_1 > x_1$ gives $1 - \{(a+b)t\} = y_1 - x_1 < y_1$, contradicting minimality.
2. **Exact clockwise gaps.** For each $j \in \{0, \dots, N-2\}$:
   - If $0 \le j \le N - 2 - a$ ($N - 1 - a$ indices), $P_{j+a}$ lies at clockwise distance $x_1$ after $P_j$. No $P_i$ lies strictly between them: $i > j$ would give $\{(i-j)t\} < x_1$ (contradicting minimality of $x_1$); $i < j$ has $c = j - i \le j \le N - 2 - a < b$, and if $1 - \{ct\} < x_1$, then $1 - \{ct\} > y_1$ (by minimality of $y_1$), so $b - c \in \{1, \dots, b-1\}$ would satisfy $\{(b-c)t\} = (1 - \{ct\}) - y_1 < x_1$, again contradicting minimality of $x_1$. Thus the clockwise gap after $P_j$ is **exact $x_1$**.
   - Symmetrically, for $b \le j \le N - 2$ ($N - 1 - b$ indices), the clockwise gap after $P_j$ (to $P_{j-b}$) is **exact $y_1$**.
   - For the remaining $a + b - (N - 1)$ indices $N - 1 - a \le j \le b - 1$, the index $j + a - b$ lies in $\{1, \dots, N-3\}$ and $P_{j+a-b} - P_j \equiv x_1 + y_1 \pmod 1$; by the same two-sided minimality check no $P_i$ lies strictly between them, so the clockwise gap is **exact $x_1 + y_1$**.
3. **Gap-sum identity and forcing $a + b = N - 1$.** Summing all $N-1$ clockwise gaps around the unit circle gives
   $$(N - 1 - a)x_1 + (N - 1 - b)y_1 + (a + b - (N - 1))(x_1 + y_1) = b x_1 + a y_1 = 1.$$
   Since $x_1, y_1 \ge 1/N$, we have $1 = b x_1 + a y_1 \ge (a+b)/N$, so $N - 1 \le a + b \le N$.  
   If $a + b = N$, then equality forces $x_1 = y_1 = 1/N$, so $at \equiv 1/N$ and $bt \equiv -1/N \pmod 1$, giving $Nt = (a+b)t \in \mathbb{Z}$, whence $wt = (N-1)(Nt) \in \mathbb{Z}$ — a collision of $w$ with red!  
   Therefore **every winning time of $V_N$ satisfies**
   $$a + b = N - 1, \qquad b x_1 + a y_1 = 1, \qquad x_1, y_1 \ge \frac{1}{N},$$
   with **no** $(x_1 + y_1)$-gaps: the circle is partitioned into exactly $b$ gaps of length $x_1$ and $a$ gaps of length $y_1$.

### Step 2: Uniform lower bound on $S_r(t)$ over all winning times

By time reflection $t \mapsto 1 - t$ (which swaps $(a, x_1) \leftrightarrow (b, y_1)$ and preserves $S_r$), assume $1 \le a \le b \le N - 2$, so $b \ge (N-1)/2$. Write $x_1 = \frac{1}{N} + \varepsilon_1$ and $y_1 = \frac{1}{N} + \varepsilon_2$ with $\varepsilon_1, \varepsilon_2 \ge 0$; then

$$b \varepsilon_1 + a \varepsilon_2 = 1 - \frac{a+b}{N} = \frac{1}{N}.$$

Order the $N-1$ points around the circle as $0 = z_0 < z_1 < \dots < z_{N-2} < 1$, and put $M = \lfloor (N-2)/2 \rfloor$. For $1 \le m \le M$, let $u_m$ (resp. $v_m$) count the $y_1$-gaps among the first $m$ clockwise (resp. counterclockwise) gaps from $0$. Since $0 \le N - 2 - a$, the very first clockwise gap after $P_0$ is always $x_1$, so $u_1 = 0$ and $u_m \le \min(m-1, a)$. Similarly, the first counterclockwise gap ends at $P_0$ from $P_b$ and is always $y_1$, so $v_1 = 1$ and $v_m \le \min(m, a)$.

- **Case $a = 1$ ($b = N-2$).** There is only one $y_1$-gap in the whole circle, so $u_m = 0$ and $v_m = 1$ for all $1 \le m \le M$. Set $\theta = N \varepsilon_2 \in [0, 1]$, so $\varepsilon_1 = \frac{1-\theta}{N(N-2)}$. Then
  $$z_m = \frac{m}{N}\left(1 + \frac{1-\theta}{N-2}\right), \qquad 1 - z_{N-1-m} = \frac{m + \theta}{N} + \frac{(m-1)(1-\theta)}{N(N-2)} \le \frac{m+1}{N}.$$
  As $N \to \infty$ (with the $m=1$ pair minimized at $\theta = 1$ once $N - 2 > 2^{r+1}$), this gives
  $$\liminf_{N \to \infty} \left(\frac{\pi}{N}\right)^r S_r(t) \;\ge\; \sum_{m=1}^\infty \frac{1}{m^r} + \sum_{m=1}^\infty \frac{1}{(m+1)^r} = 2\zeta(r) - 1.$$

- **Case $a \ge 2$.** We have $\varepsilon_1 \le \frac{1}{bN} \le \frac{2}{N(N-1)}$ and $\varepsilon_2 \le \frac{1}{aN} \le \frac{1}{2N}$, with $u_m \varepsilon_2 \le \min\big(\frac{m-1}{2}, 1\big)\frac{1}{N}$ and $v_m \varepsilon_2 \le \frac{1}{N}$. Thus
  $$z_1 \le \frac{1 + \frac{2}{N-1}}{N}, \qquad 1 - z_{N-2} \le \frac{3}{2N},$$
  $$z_m \le \frac{m + \min(\frac{m-1}{2}, 1) + \frac{2m}{N-1}}{N}, \qquad 1 - z_{N-1-m} \le \frac{m + 1 + \frac{2m}{N-1}}{N} \quad (m \ge 2).$$
  As $N \to \infty$, this yields
  $$\liminf_{N \to \infty} \left(\frac{\pi}{N}\right)^r S_r(t) \;\ge\; 1 + \left(\frac{2}{3}\right)^r + \left(\frac{2}{5}\right)^r + \left(\frac{1}{3}\right)^r + 2\sum_{m=3}^\infty \frac{1}{(m+1)^r},$$
  which is strictly larger than $2\zeta(r) - 1$ for all $r \ge 4$ (and equals $2\zeta(2) - 1 - \frac{1}{150} > 2.283$ for $r = 2$).

### Step 3: Upper bound on the strictly failing collision-free interval $I_{\mathrm{fail}}$

Consider the open interval $I_{\mathrm{fail}} = \left(\frac{N-2}{w}, \frac{N-1}{w}\right) = \left(\frac{N-2}{N(N-1)}, \frac{1}{N}\right)$. For every $t \in I_{\mathrm{fail}}$ and every $v \in \{1, \dots, N-2\}$, $0 < vt < (N-2)/N < 1$, so no opponent in $\{1, \dots, N-2\}$ collides with red in $I_{\mathrm{fail}}$, and $w$ collides only at the endpoints. Thus $I_{\mathrm{fail}}$ is a **single collision-free interval** of $V_N$, and since $d_1(t) = t < 1/N$ throughout $I_{\mathrm{fail}}$, it is **strictly failing** (its peak is Session 32's subtarget peak $s = (N-1)/(w+1) < 1/N$).

Evaluate $S_r$ at the midpoint $t_0 = \frac{2N-3}{2w} = \frac{1}{N}\left(1 - \frac{1}{2(N-1)}\right) \in I_{\mathrm{fail}}$:

- $w t_0 = N - \frac{3}{2} \equiv \frac{1}{2} \pmod 1 \implies \cot^r(\pi d_w(t_0)) = 0$.
- For $1 \le v \le \lfloor N/2 \rfloor$, $v t_0 \le \frac{N}{2}\cdot\frac{2N-3}{2N(N-1)} = \frac{2N-3}{4(N-1)} < \frac{1}{2}$, so $d_v(t_0) = \frac{v}{N}\left(1 - \frac{1}{2(N-1)}\right)$.
- For $\lfloor N/2 \rfloor + 1 \le v \le N - 2$, writing $v = N - 1 - m$ ($1 \le m \le \lfloor (N-3)/2 \rfloor$), we have $v t_0 \ge \frac{N+1}{2}\cdot\frac{2N-3}{2N(N-1)} > \frac{1}{2}$ (for $N \ge 4$), so
  $$d_{N-1-m}(t_0) = 1 - (N - 1 - m)t_0 = \frac{m\left(1 - \frac{1}{2(N-1)}\right) + \frac{3}{2}}{N}.$$

Using $\cot(\pi u) \le 1/(\pi u)$ on $(0, 1/2]$:

$$\limsup_{N \to \infty} \left(\frac{\pi}{N}\right)^r S_r(t_0) \;\le\; \zeta(r) + \sum_{m=1}^\infty \frac{1}{(m + 3/2)^r} \;<\; \zeta(r) + \sum_{m=1}^\infty \frac{1}{(m + 1)^r} = 2\zeta(r) - 1$$

term by term, for **every** fixed $r = 2p \ge 2$! (Even stronger, moving to the failing interval midpoint $t_k = \frac{1}{N} - \frac{2k+1}{2w}$ with $k = \lfloor \sqrt{N} \rfloor$ drives the second sum to $0$, yielding $\lim_{N\to\infty} (\pi/N)^r S_r(t_k) = \zeta(r)$.)

### Step 4: Exact rational certification for $r = 4$ and all $N \ge 100$

Using $\pi < 355/113$ (certified via Machin's formula in `check_wave_dichotomy.py`), keeping only $m = 1, \dots, 6$ on the winning side with $\cot(\pi u) \ge \frac{1 - (\pi u)^2/2}{\pi u}$, and summing $20$ terms plus an integral tail on the failing side, pure rational arithmetic certifies for **every $N \ge 100$**:

$$\left(\frac{\pi}{N}\right)^4 S_4(t_0) \;\le\; 1.14214759 \;<\; 1.15547753 \;\le\; \inf_{t : F(t) \ge 1/N} \left(\frac{\pi}{N}\right)^4 S_4(t)$$

(Case $a=1$ lower bound $1.15547753$, Case $a \ge 2$ lower bound $1.16508375$, exact rational margin $> +0.0133$).

Because $I_{\mathrm{fail}}$ is a strictly failing collision-free interval containing $t_0$, any interval-local cutoff $T \le \min_{I\text{ failing}} \inf_{t \in I} S_4(t)$ satisfies $T \le S_4(t_0) < \inf_{\text{winning}} S_4$, hence $T \le m_4(V_N)$. By Session 32's Exact Criterion, no polynomial $G$ of any degree can satisfy $R_2(G) \le T$. $\square$

### Exact finite crossovers and sharpness counterchecks

Using adaptive pure-integer fixed-point interval bisection over all exact winning intervals from `lonely_runner.checker.feasible_intervals`, `check_wave_dichotomy.py` certifies the exact first crossovers where $S_r(t_0) < \inf_{\text{winning}} S_r(t)$:

| Even power $r$ | Sharp first crossover $N$ | Certified separation $S_r(t_0) < \inf_{\text{winning}} S_r$ | Sharpness countercheck at $N-1$ |
| ---: | ---: | --- | --- |
| $r = 2$ ($p=1$) | **$N = 11$** | $S_2(t_0) \le 18.888477 < 18.897893$ (11 splits) | $N = 10$: valid $t = 103/990$ has $S_2 \le 15.025301 < 15.147867 \le S_2(t_0)$ |
| $r = 4$ ($p=2$) | **$N = 45$** | $S_4(t_0) \le 48746.600577 < 48748.330689$ (18 splits) | $N = 44$: valid $t = 66/2897$ has $S_4 \le 44573.317647 < 44580.703629 \le S_4(t_0)$ |

*(Methodological note: a 21-point uniform sample per winning interval had falsely suggested $N = 44$ for $r = 4$; adaptive exact interval bisection caught the $0.00019$ scaled dip around $t = 66/2897$, confirming $N = 45$ as the exact crossover for $t_0$.)*

---

## 4. Proof of Theorem 2 (Completeness when $r = 2p$ grows)

Fix any positive integer opponent speed set $V$ of size $N-1$ ($N \ge 3$). Recall LR7's pair cap $B_{ab} = \frac{\lfloor(q-1)/N\rfloor}{q}$ for $q = (a+b)/\gcd(a,b)$ and $B = \max_{a<b} B_{ab}$ (with $B = 0$ if all $B_{ab} = 0$, in which case failure is already impossible). Always $B < 1/N$ strictly.

### Proof of completeness

- **($\Leftarrow$)** Already proved in `ARITHMETIC_GAP_FOR_WAVES.md` Section 4: if $R_p(G) \le T_p(V)$ for some $p \ge 1$ and nonzero $G$, then $H(V) \ge 1/N$.
- **($\Rightarrow$)** Suppose $H(V) \ge 1/N$. Choose a qualifying time $t_*$ with $d_v(t_*) \ge 1/N$ for all $v \in V$ (equality allowed, so strictly tight clocks with isolated openings are included). Then
  $$m_r(V) \;\le\; S_r(t_*) \;\le\; (N - 1)\cot^r(\pi/N).$$
  On the other hand, for every pair $a < b$ with $B_{ab} > 0$, since $\alpha, \beta \in (0, 1)$, $\alpha + \beta = 1$, and $s' = \frac{r}{r-1} > 1$, we have $\alpha^{s'} + \beta^{s'} < \alpha + \beta = 1$, so the Hölder denominator $(\alpha^{s'} + \beta^{s'})^{r-1} < 1$. Hence
  $$T_p(V) \;>\; \cot^r(\pi B) \qquad \text{for every } p \ge 1.$$
  Since $0 < B < 1/N \le 1/3$ implies $\cot(\pi B) > \cot(\pi/N) > 0$, choosing any integer $p \ge 1$ with
  $$r = 2p \;>\; \frac{\ln(N - 1)}{\ln\big(\cot(\pi B)/\cot(\pi/N)\big)}$$
  guarantees $m_r(V) \le (N-1)\cot^r(\pi/N) < \cot^r(\pi B) < T_p(V)$. By Session 32's Exact Criterion, there exists a finite nonzero integer polynomial $G \in \mathbb{Z}[z]$ with $R_p(G) \le T_p(V)$. $\square$

### Crossover scaling on Session 32's $N = 100$ clock

On $V_N$ with strict opening $t_{\mathrm{win}} = \frac{2N-1}{2w} = \frac{1}{N}(1 + \frac{1}{2(N-1)})$, the dominant term $(N d_1)^{-r} \approx e^{-r/(2N)}$ drops below $1$ faster than the second-closest term $(2/3)^r$ once $r \gtrsim \frac{\ln N}{\ln(3/2)}$ — **logarithmic in $N$** rather than $O(w \ln N)$.

At $N = 100$, `check_wave_dichotomy.py` certifies with pure-integer/rational enclosures that **$r = 10$ ($p = 5$)** already breaks Session 32's obstruction and beats LR7's original two-hand cutoff $T_5(V_{100})$:

$$\left(\frac{\pi}{100}\right)^{10} S_{10}\!\left(\frac{199}{19800}\right) \;\le\; 0.965394 \;<\; 0.997723 \;<\; \left(\frac{\pi}{100}\right)^{10} T_5(V_{100}),$$

where $B_{\max}(V_{100}) = 99/9901$ is verified exhaustively over all $\binom{99}{2} = 4{,}851$ pairs.

---

## 5. Conceptual synthesis: what this means for wave-based LRC proofs

| Certificate family | Sees isolated equality (tight clocks)? | Immune to tail leakage on $V_N$? | Cost / obstruction |
| --- | :---: | :---: | --- |
| Indicator / blocker-count average (`RUNNERS_AS_WAVES.md`) | **No** (zero-measure openings have average $\ge 1$) | **Yes** (zero weight outside $1/N$) | Blind to strictly tight clocks |
| Fixed-power cotangent average ($R_p \le T$, fixed $p$) | **Yes** (via arithmetic gap $B < 1/N$) | **No** (Theorem 1: $I_{\mathrm{fail}}$ beats every winning time) | Defeated by ALL interval-local cutoffs at fixed $p$ |
| Growing-power cotangent average ($R_p \le T_p$, $p$ grows with clock) | **Yes** (Theorem 2) | **Yes** (Theorem 2) | Needs $r \gtrsim \log N$ on $V_N$, and up to $r \gtrsim \frac{\ln N}{1 - NB}$ in general (making polynomial degree & coefficient size grow rapidly with $q_{\max}$) |

**OPEN:** Can a hybrid approach — combining a **non-interval-local** (global) spectral/Fourier bound or a **finite-grid arithmetic certificate** (like `DISCRETE_HANDOFF_INTERFERENCE.md` or small-dial coverage) with a low-power wave test — avoid both the fixed-power tail-leakage wall and the $q_{\max} \ln N$ power growth on tight clocks?
