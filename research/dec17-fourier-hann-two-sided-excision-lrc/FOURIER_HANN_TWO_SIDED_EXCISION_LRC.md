# Exact Hann Periodization, Fourier–Hann ($2\sin^2\pi x$) & Squared-Hann ($\frac{8}{3}\sin^4\pi x$) Peeling, and Two-Sided Modular Anchoring Below the $2\times$ Scale-Gap Barrier

**Date:** 2026-12-17  
**Branch:** `research/dec17-fourier-hann-two-sided-excision-lrc`  
**Status Summary (per `CLAIM_STATUS.md`):**
- **Analytic proofs of Theorems 1–3:** `HYPOTHESIS` (elementary self-contained analytic proofs pending independent human review)
- **Exact rational / pure-integer verifications (`6/6` checks, `1.68s`, `python3 -W error`, self-certified Machin $\pi$ to `7.95e-20`):** `REPRODUCED`
- **Literature context (Wills 1967, Cusick 1973, Tao 2018, Bedert 2025, Hu–Jing 2025, PR #70–#75):** `LITERATURE`
- **Dense all-divisors-hit sets below the $3.6\times$ ($J_1$) / $1.86\times$ ($J_2^{\pm}$) gap threshold:** `OPEN QUESTION`

---

## 1. Convention and Motivation

We use the repository convention: $N = n + 1$ total runners starting at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $n$ distinct positive integer relative speeds $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full Lonely Runner target $\delta = \frac{1}{n+1}$, $B_v(t) := \mathbf{1}_{\|vt\| < \delta}$, and $M_V(t) := \sum_{v \in V} B_v(t)$.

In PR #75 we proved zero-phase-lock arbitrary-interval $B$-spline bounds ($B_2$: $2\delta + \frac{2\delta(1-2\delta)}{u^2}$; $B_4$: $2\delta + \frac{32\delta(1-2\delta)(1+2\delta-4\delta^2)}{3u^4}$), achieving structure-free all-$n$ scale-split Full LRC on $J_1(M)$ at scale gap $C = 5.4$ ($\beta = 0.45$) and $C = 8.2$ ($\beta = 0.49$). However, cardinal $B$-splines $B_{2m}$ pay a factorial/bandwidth penalty $(K_{2m})^{1/(2m)} \approx \frac{2m}{\pi}$ that leaves an analytical wall around $C \approx 5$ on $J_1$.

This package replaces polynomial $B$-splines with **trigonometric cosine-power kernels** — the **Hann kernel** $w_1(x) = 2\sin^2(\pi x) = 1 - \cos(2\pi x)$ and **Squared-Hann kernel** $w_2(x) = \frac{8}{3}\sin^4(\pi x) = 1 - \frac{4}{3}\cos(2\pi x) + \frac{1}{3}\cos(4\pi x)$ — and pairs them with **Two-Sided Modular Anchoring** $J_q^{\pm}(a)$ when $R_q^{\mathrm{slow}} = \emptyset$. This yields three concrete leaps:
1. **Exact Hann Periodization Theorem (Zero Slack as $\delta \to 0^+$):** Exact closed-form supremum across all $u \ge 1$, exact **zero excess** ($= 2\delta$ identically!) at every integer $u \ge 2$, exact pure-rational $\frac{4\delta}{u}$ law on $[1, 2]$, and an elementary concave-quadratic $[2, 3]$ envelope $< 2.104\delta$.
2. **Exact Fourier Telescoping $O(u^{-3})$ and $O(u^{-5})$ Bounds:** Squared-Hann cuts excess over $2\delta$ by **`4.4x`** vs $B_4$ at $u = 3.5$, **`8.2x`** vs $B_4$ at $u = 5.0$, and **`187x`** vs Flat $B_1$ at $u = 5.0$, dropping all-$n$ structure-free $J_1$ scale gaps to $C = 3.3$ ($\beta = 0.40$), $C = 3.7$ ($\beta = 0.45$), $C = 6.2$ ($\beta = 0.49$), and $C = 8.9$ ($\beta = 0.499$, **`112x` sharper than Flat $B_1$**).
3. **Breaking the $2\times$ Scale-Gap Barrier via Two-Sided Anchoring $J_q^{\pm}(a)$:** Doubling the safe interval width via two-sided $J_2^{\pm} = [\frac{1}{2} - \varepsilon^-, \frac{1}{2} + \varepsilon^+]$ (at *any* core height $M \gg n$) cuts required scale gaps below $2\times$: **$C = 1.66$** ($\beta = 0.40$) and **$C = 1.86$** ($\beta = 0.45$).

---

## 2. Theorem 1 — Exact Hann Periodization & Fourier–Hann / Squared-Hann Laws (`HYPOTHESIS` / `REPRODUCED`)

Let $J = [t_1, t_1 + L]$ ($L > 0$), $v \in \mathbb{Z}_{>0}$, $\phi := v t_1 \in \mathbb{R}$, $u := v L > 0$, and $\delta \in (0, \frac{1}{2})$. Define the probability densities on $[0, 1]$:
$$w_1(x) := 2\sin^2(\pi x) = 1 - \cos(2\pi x), \qquad w_2(x) := \frac{8}{3}\sin^4(\pi x) = 1 - \frac{4}{3}\cos(2\pi x) + \frac{1}{3}\cos(4\pi x).$$

**Theorem 1.** For every $\delta \in (0, \frac{1}{2})$ and every arbitrary phase $\phi \in \mathbb{R}$:

1. **Exact Hann Periodization Theorem (1A):** For every real $u \ge 1$, letting $m := \lfloor u \rfloor \in \mathbb{Z}_{\ge 1}$,
   $$\mathbb{E}_{w_1\text{ on }J}\big[B_v(\delta)\big] \le \frac{2\delta}{u}\left(m + \frac{\sin(m\pi / u)}{\sin(\pi / u)}\right).$$
   In particular:
   - **Exact Integer-Period Zero-Excess:** $\mathbb{E}_{w_1\text{ on }J}[B_v(\delta)] = 2\delta$ **identically** for every integer $u \in \mathbb{Z}_{\ge 2}$ and every $\phi \in \mathbb{R}$ (and $\mathbb{E}_{w_2\text{ on }J}[B_v(\delta)] = 2\delta$ identically for every integer $u \in \mathbb{Z}_{\ge 3}$).
   - **Exact Pure-Rational $[1, 2]$ Law:** For every $u \in [1, 2]$, $\mathbb{E}_{w_1\text{ on }J}[B_v(\delta)] \le \frac{4\delta}{u}$.
   - **Elementary Monotone $[2, 3]$ Envelope:** For every $u \in [2, 3]$, $\mathbb{E}_{w_1\text{ on }J}[B_v(\delta)] \le \left(2 + \frac{(\pi - 2)^2}{4\pi}\right)\delta < 2.1038\,\delta$.
2. **Fourier–Hann ($w_1$) Global Telescoping Bound (1B):** For every $u > 1$,
   $$\mathbb{E}_{w_1\text{ on }J}\big[B_v(\delta)\big] \le 2\delta + \frac{4\delta}{\pi}\left(\frac{1}{u(u^2 - 1)} + \frac{1}{4 u^3}\right).$$
3. **Fourier–Squared-Hann ($w_2$) Global Telescoping Bound (1C):** For every $u > 2$,
   $$\mathbb{E}_{w_2\text{ on }J}\big[B_v(\delta)\big] \le 2\delta + \frac{16\delta}{\pi}\left(\frac{1}{u(u^2 - 1)(u^2 - 4)} + \frac{1}{2u(4u^2 - 1)(4u^2 - 4)} + \frac{1}{96\, u^5}\right).$$

### Proof of Theorem 1 (`HYPOTHESIS`)

*Part 1A (Periodization).* Define the $\frac{1}{u}$-periodization $\Psi_u(x) := \sum_{j \in \mathbb{Z}} w_1(x + \frac{j}{u})\mathbf{1}_{[0, 1]}(x + \frac{j}{u})$ for $x \in [0, \frac{1}{u})$. By change of variables $s = \phi + ux$,
$$\mathbb{E}_{w_1\text{ on }J}[B_v(\delta)] = \frac{1}{u}\int_{-\delta}^{\delta} \Psi_u\left(\frac{s - \phi}{u}\right)\,ds \le \frac{2\delta}{u}\sup_{x \in [0, 1/u)} \Psi_u(x).$$
On $x \in (1 - \frac{m}{u}, \frac{1}{u})$, $\Psi_u(x)$ is the $m$-term trigonometric sum
$$\sum_{j=0}^{m-1} \Big(1 - \cos\big(2\pi x + \tfrac{2\pi j}{u}\big)\Big) = m - \frac{\sin(\frac{m\pi}{u})}{\sin(\frac{\pi}{u})}\cos\Big(2\pi x + \frac{(m - 1)\pi}{u}\Big).$$
Since $m \le u < m + 1$, both $\sin(\frac{m\pi}{u}) \ge 0$ and $\sin(\frac{\pi}{u}) > 0$, so its exact maximum is $M_m(u) := m + \frac{\sin(m\pi/u)}{\sin(\pi/u)}$ (attained at the midpoint $x = \frac{1}{2}(1 - \frac{m-1}{u})$). On $x \in [0, 1 - \frac{m}{u}]$, $\Psi_u(x)$ is the $(m+1)$-term sum $(m+1) - \frac{\sin((m+1)\pi/u)}{\sin(\pi/u)}\cos(2\pi x + \frac{m\pi}{u})$. Here $\sin(\frac{(m+1)\pi}{u}) \le 0$, so $-\frac{\sin((m+1)\pi/u)}{\sin(\pi/u)} \ge 0$; as $x$ traverses $[0, 1 - \frac{m}{u}]$, $\theta = 2\pi x + \frac{m\pi}{u}$ traverses $[\frac{m\pi}{u}, 2\pi - \frac{m\pi}{u}]$, where $\cos\theta$ is maximized at the endpoints $x = 0$ and $x = 1 - \frac{m}{u}$. Since $w_1(0) = w_1(1) = 0$, the $(m+1)$-term sum at either endpoint reduces to an $m$-term sum, hence $\le M_m(u)$.

For $u = m \in \mathbb{Z}_{\ge 2}$, $\frac{\sin(m\pi/m)}{\sin(\pi/m)} = 0$, and in fact $\Psi_m(x) \equiv m$ identically, so $\mathbb{E}_{w_1}[B_v(\delta)] = 2\delta$ identically for all $\phi$. For $u \in [1, 2]$ ($m = 1$), $M_1(u) = 2 \implies \frac{4\delta}{u}$. For $u \in [2, 3]$ ($m = 2$), setting $t = \frac{1}{u} \in [\frac{1}{3}, \frac{1}{2}]$,
$$\frac{2}{u} M_2(u) = 4t\Big(1 + \cos(\pi t)\Big) = 4t\Big(1 + \sin\big(\pi(\tfrac{1}{2} - t)\big)\Big) \le 4t\Big(1 + \pi(\tfrac{1}{2} - t)\Big) = -4\pi t^2 + (4 + 2\pi)t,$$
whose unique concave maximum is $\frac{(4 + 2\pi)^2}{16\pi} = 2 + \frac{(\pi - 2)^2}{4\pi} < 2.1038$.

*Parts 1B & 1C (Fourier Series & Exact Telescoping).* Expanding $g(s) = \sum_{k \ne 0} \frac{\sin(2\pi k \delta)}{\pi k} e^{2\pi i k s}$ in $L^2(\mathbb{T})$ and integrating against $w_r(x)$ gives
$$\mathbb{E}_{w_r\text{ on }J}[B_v(\delta)] = 2\delta + \sum_{k \ne 0} \frac{\sin(2\pi k \delta)}{\pi k} e^{2\pi i k \phi} \widehat{w}_r(-ku),$$
where elementary integration yields
$$\widehat{w}_1(\xi) = e^{-i\pi\xi}\frac{\sin(\pi\xi)}{\pi\xi(1 - \xi^2)}, \qquad \widehat{w}_2(\xi) = e^{-i\pi\xi}\frac{4\sin(\pi\xi)}{\pi\xi(1 - \xi^2)(4 - \xi^2)}.$$
Using $|\frac{\sin(2\pi k \delta)}{\pi k}| \le 2\delta$ and $|\sin(\pi ku)| \le 1$:
- For $w_1$ ($u > 1$), for $k \ge 2$ we have $(ku)^2 - 1 = u^2(k^2 - u^{-2}) > u^2(k^2 - 1)$, and $\sum_{k=2}^{\infty} \frac{1}{k(k^2 - 1)} = \frac{1}{2}\sum_{k=2}^{\infty}(\frac{1}{k-1} - \frac{2}{k} + \frac{1}{k+1}) = \frac{1}{4}$, proving Part 1B.
- For $w_2$ ($u > 2$), peeling $k = 1, 2$ and using $(ku)^2 - 1 > u^2(k^2 - 1)$ and $(ku)^2 - 4 > u^2(k^2 - 4)$ for $k \ge 3$, the telescoping identity $\sum_{k=3}^{\infty} \frac{1}{(k-2)(k-1)k(k+1)(k+2)} = \frac{1}{4 \cdot 4!} = \frac{1}{96}$ proves Part 1C. For integer $u \in \mathbb{Z}_{\ge 3}$, $\widehat{w}_2(ku) = 0$ for every $k \ne 0$, giving $\mathbb{E}_{w_2}[B_v(\delta)] = 2\delta$ identically. $\square$

---

## 3. Theorem 2 — Record All-$n$ Structure-Free Scale-Split Constants on $J_1(M)$ (`HYPOTHESIS` / `REPRODUCED`)

On $J_1(M) = [\frac{1}{v_{\min}(n+1)},\, \frac{n}{M(n+1)}]$ with $\alpha = 0.50$ ($M = \frac{n}{2}v_{\min}$) and $k = \beta n$ completely arbitrary fast speeds $v \ge C M$, combining Theorem 1 with $u \ge C(1 - \alpha)\frac{n}{n+1}$ breaks all PR #75 $B_1$/$B_2$/$B_4$ thresholds (`Check 2`, verified in pure `Fraction` arithmetic):

| Fast fraction $\beta$ | Flat ($B_1$) $C$ | Tent ($B_2$, PR #75) $C$ | Cubic ($B_4$, PR #75) $C$ | **PR #76 (`Hann` / `Sin^4`) $C$** | Verified PR #76 Bound |
|---|---:|---:|---:|---:|---:|
| $\beta = 0.40$ | `8.00` | `4.00` | `4.30` | **`3.30`** (`Hann`) | `0.9697` ($n=1000$) |
| $\beta = 0.45$ | `18.00` | `6.00` | `5.27` | **`3.70`** (`Hann`) | `0.9730` ($n=1000$) |
| $\beta = 0.49$ | `98.00` | `14.00` | `8.05` | **`6.20`** (`Sin^4`) | `0.9962` ($n=1000$) |
| $\beta = 0.499$ | `998.00` | `44.68` | `14.37` | **`8.90`** (`Sin^4`) | `0.9995` ($n=2000$) |

On the concrete sub-$4\times$ gap benchmark `Wills{1..55} + 45 fast >= 200` (gap `3.64x`, including $10^{24} + 7$), PR #75's $B_2 = 1.139$ and $B_4 = 1.325$ both fail while Exact Hann certifies **`0.9924 < 1`**. Likewise, on `4B-All99DivsHit-3.64x` (where **every** integer $q \in \{2, \dots, 100\}$ divides at least one speed in $V$, defeating all 99 discrete $1/q$ witnesses, with gap `3.64x < 4x`), $B_2 = 1.126$ and $B_4 = 1.254$ fail while Exact Hann certifies **`0.9640 < 1`**!

---

## 4. Theorem 3 — Two-Sided Modular Anchoring $J_q^{\pm}(a)$ Breaking the $2\times$ Scale-Gap Barrier (`HYPOTHESIS` / `REPRODUCED`)

**Theorem 3.** Suppose $q \in \{2, \dots, n\}$ and $a \in \{1, \dots, q-1\}$ ($\gcd(a, q) = 1$) satisfy $R_q^{\mathrm{slow}} := \{v \in V_{\le M} : q \mid v\} = \emptyset$. Then every $v \in V_{\le M}$ is strictly safe on the **two-sided** interval
$$J_q^{\pm}(a) := \left[\frac{a}{q} - \varepsilon_q^-(a),\; \frac{a}{q} + \varepsilon_q^+(a)\right], \qquad L_q^{\pm}(a) := \varepsilon_q^-(a) + \varepsilon_q^+(a) > 0,$$
and full LRC holds whenever $\sum_{v \in V_{> M}} \mathrm{UB}_{w}(v L_q^{\pm}(a), \delta) < 1$ for $w \in \{w_1, w_2\}$.

At $q = 2$ ($t_0 = \frac{1}{2}$, odd core $V_{\le M}$ of *arbitrary* height $M$, even $M = 10n$ or $10^9$!), $L_2^{\pm} = \frac{1 - 2\delta}{M}$ is **$2\times$ wider** than $J_1(M)$, immediately breaking the $2\times$ scale-gap barrier (`Check 3`):
- $\beta = 0.40$ ($40\%$ mixed-parity fast runners): certified at **$C = 1.66 < 2$** (`Hann = 0.9687 < 1`, while $B_2 = 1.088, B_4 = 1.378$ fail!).
- $\beta = 0.45$ ($45\%$ mixed-parity fast runners): certified at **$C = 1.86 < 2$** (`Hann = 0.9687 < 1` at $n = 1000$, while $B_2 = 1.160, B_4 = 1.303$ fail!).
- $\beta = 0.49$ ($49\%$ mixed-parity fast runners): certified at **$C = 3.15$** (`Sin^4 = 0.9946 < 1`).
- Concrete high-height benchmark `3B-TwoSided-q2-Gap1.88x` ($n = 100$, $M = 1001 = 10n$, `45` consecutive mixed-parity fast speeds $\ge 1880$, gap **`1.88x < 2`**): Exact Hann certifies **`0.9569 < 1`** (constructive witness gap `0.244520 >> 1/101`).
- Concrete two-sided $q = 3$ benchmark `3C-TwoSided-q3-Gap2.94x` ($1, 2 \in V$, $M = 119 > n$, $J_1$ empty, gap `2.94x`): Exact Hann certifies **`0.8296 < 1`**.

---

## 5. Honest Boundaries (`Check 6`, `REPRODUCED` / `OPEN QUESTION`)

1. **Hann Non-Monotonicity (`Check 6A`):** $H(2) = 2\delta$ identically, but $H(2.4) \approx 2.0980\,\delta > 2.041\,\delta$ (the $\beta = 0.49$ budget). Thus $\beta \le 0.475$ works for all $u \ge 1.91$, while $\beta = 0.49$ requires $u \ge 3.00$.
2. **Sub-$3.2\times$ All-Divisors-Hit Trap (`Check 6B`):** On the `3.05x`-gap all-99-divisors-hit trap ($n = 100$), Exact Hann on $J_1(55)$ gives `1.0622 > 1` (missing by `6%`), even though a constructive lonely witness exists inside $J_1(55)$ (`min ||v t*|| = 0.01527 >= 1/101`). Closing this last `6%` (from `3.64x` down toward `2x` on $J_1$, and toward `1x` on general zero-gap sets) requires going beyond first-moment linearity $\sum_v \mathbb{E}_w[B_v] < 1$ to **second-/higher-moment Bonferroni-Hann** or **pairwise-overlap cancellation** inside $J_1 / J_q^{\pm}$.
3. **Sub-Unit $u < 1$ (`Check 6C`):** Fourier bounds require $u > 1$ (Hann) and $u > 2$ (Squared-Hann); at $u = 0.5$, worst-case Hann mass reaches $\approx 8\delta$.

---

## 6. Reproducibility

```bash
python3 -W error research/dec17-fourier-hann-two-sided-excision-lrc/check_fourier_hann_two_sided_excision_lrc.py
python3 -m unittest discover -s tests
```

All assertions use exact `fractions.Fraction` / `int` arithmetic with self-certified Machin $\pi$ bounds (`width 7.95e-20`) and alternating Taylor trig intervals (`6/6` checks pass in `1.68s`, plus `25/25` repository tests).
