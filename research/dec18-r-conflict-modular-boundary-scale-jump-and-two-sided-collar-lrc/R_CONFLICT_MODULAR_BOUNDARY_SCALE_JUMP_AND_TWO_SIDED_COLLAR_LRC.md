# Universal $r$-Conflict Modular Boundary, Origin-Window Scale-Jump, and Two-Sided Collar Peeling Theorem for the Lonely Runner Conjecture

**Date:** 2026-12-18  
**Branch:** `research/dec18-r-conflict-modular-boundary-scale-jump-and-two-sided-collar-lrc`  
**Status Summary (per `CLAIM_STATUS.md`):**
- **Analytic proofs of Theorems 1–3, Corollary 3A, and Two-Tier Unified Architecture (Theorem 4):** `HYPOTHESIS` (self-contained elementary analytic proofs pending independent human review)
- **Exact pure-`int`/`Fraction` certificates (`6/6` checks, `1.05s`, `python3 -W error`, zero floating-point trust):** `REPRODUCED`
- **Literature context (Wills 1967, Cusick 1973, Balister–Bollobás–Morris–Sahasrabudhe–Tiba 2022, Alon–Bucić–Davies 2026, Poliakova 2026, PRs #81–#90):** `LITERATURE`
- **Analytic BBMST common-start $L^2$-martingale proof closing the remaining all-forcing zero-jump intermediate-GCD core (Check 6):** `OPEN QUESTION`

---

## 1. Conventions and Motivation

Let $N = n + 1$ runners start at $0$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ with $n$ distinct positive integer relative speeds $V = \{v_1 < v_2 < \dots < v_n\} \subset \mathbb{Z}_{>0}$, full LRC target $\delta = \frac{1}{n+1}$, bad sets $B_v := \{t \in \mathbb{T} : \|v t\| < \delta\}$, $M_V(t) := \sum_{v \in V} B_v(t)$, and $g(V; \delta) := \operatorname{meas}\{t \in \mathbb{T} : M_V(t) = 0\}$.

Our PR #90 audit established two sharp structural lessons:
1. **The $g = 0$ Measure Wall:** No purely continuous-measure theorem ($g(V; \delta) > 0$) can cross Wills-like tight sets (where $g = 0$ is exact); a general architecture must pair **Tier-1 discrete modular/boundary anchors** (which certify $g = 0$ configurations) with **Tier-2 continuous positive-measure peeling engines** ($g > 0$).
2. **Untapped Factor of $\frac{n + 1}{2}$ at Rational Boundaries:** PR #89 Theorem 1 used the midpoint $t = \frac{1}{p} + \frac{1}{2 v_1}$, throwing away a factor of $\frac{n + 1}{2}$ in clearance height and restricting to $1$-conflict primes. Shifting to the exact boundary point $t_{q, a} = \frac{a}{q} + \frac{1}{(n + 1) v_{\min}(q)}$ simultaneously generalizes to **arbitrary $r$-conflict moduli $q \in \{2, \dots, n\}$**, proves a **universal counterexample forcing law**, and boosts PR #89's exponential pairwise-coprime ceiling by **$\frac{n + 1}{2}\times$** (from $\frac{n-1}{n+1} C_n$ to $\frac{n-1}{2} C_n$, reaching **$9.20 \times 10^{23}$** at $n = 100$).

---

## 2. Theorem 1: Universal $r$-Conflict Modular Boundary & Counterexample Forcing Law (`HYPOTHESIS`)

**Theorem 1.** Let $n \ge 2$, $\delta = \frac{1}{n+1}$, and let $V = \{v_1 < \dots < v_n\} \subset \mathbb{Z}_{>0}$ be **any** $n$-element speed set (no height, GCD, or coprimality assumption). For any integer $q \in \{2, 3, \dots, n\}$, write $V_q := \{v \in V : q \mid v\}$ and $V_{\not q} := V \setminus V_q$.
1. *(Universal $r$-Conflict Boundary Witness)* Suppose $V_q \neq \emptyset$, and set $v_{\min}(q) := \min V_q$, $v_{\max}(q) := \max V_q$, and $v_{\max}^{\not q} := \max V_{\not q}$ ($0$ if $V_{\not q} = \emptyset$). Whenever
   $$v_{\max}(q) \le n\, v_{\min}(q) \qquad \text{and} \qquad v_{\max}^{\not q} \le \left(\frac{n + 1}{q} - 1\right) v_{\min}(q),$$
   every residue $a \in (\mathbb{Z}/q\mathbb{Z})^\times$ yields an explicit 1-line full LRC witness
   $$t_{q, a} := \frac{a}{q} + \frac{1}{(n + 1)\, v_{\min}(q)}, \qquad \min_{v \in V} \|v\, t_{q, a}\| \ge \frac{1}{n + 1},$$
   with exact zero-slack sharpness whenever $v_{\max}^{\not q} = \left(\frac{n + 1}{q} - 1\right) v_{\min}(q)$ and $a v_{\max}^{\not q} \equiv -1 \pmod q$.
2. *(Universal Counterexample Forcing Law)* If $V$ is a hypothetical counterexample to full LRC ($n \ge 3$), then:
   - $v_1 < \frac{1}{n} v_n$;
   - every integer $q \in \{2, 3, \dots, n + 1\}$ divides at least one element of $V$; **and**
   - every integer $q \in \left\{2, 3, \dots, \lfloor \frac{n + 1}{2} \rfloor\right\}$ obeys the strict upper cap
     $$v_{\min}(q) < \frac{q}{n + 1 - q}\, v_{\max}.$$
3. *($\frac{n + 1}{2}\times$ Exponential-Height Pairwise-Coprime Upgrade)* For every $n \ge 3$, let $C_n := \operatorname{lcm}\!\bigl(\{1..n+1\} \setminus \{\text{primes in } (\frac{n+1}{2}, n+1]\}\bigr) \sim e^{n/2}$. Every pairwise-coprime speed set $V$ satisfying
   $$\max V \le \frac{n - 1}{2}\, C_n$$
   (more generally, $\max_{v \neq v_{\mathrm{even}}} v \le \frac{n - 1}{2}\, v_{\mathrm{even}}$ in Case 2) satisfies full LRC at either $t = \frac{1}{q}$ ($2 \le q \le n + 1$) or $t = \frac{1}{2} + \frac{1}{(n + 1) v_{\mathrm{even}}}$.

### Proof of Theorem 1
1. Fix $a \in (\mathbb{Z}/q\mathbb{Z})^\times$ and put $t := t_{q, a}$.
   - For $v \in V_q$: $\frac{v}{q} a \in \mathbb{Z}$, so $v t \equiv \frac{v}{(n + 1) v_{\min}(q)} \pmod 1$. Since $v_{\min}(q) \le v \le v_{\max}(q) \le n v_{\min}(q)$, this lies in $[\frac{1}{n+1}, \frac{n}{n+1}]$, giving $\|v t\| \ge \frac{1}{n+1}$.
   - For $v \in V_{\not q}$: let $d := (a v \bmod q) \in \{1, \dots, q - 1\}$. Then $v t \equiv \frac{d}{q} + \frac{v}{(n+1) v_{\min}(q)} \pmod 1$. Because $q \le n$, the lower bound is $> \frac{1}{q} > \frac{1}{n+1}$; and using $d \le q - 1$, the upper bound is
     $$\frac{q - 1}{q} + \frac{v_{\max}^{\not q}}{(n + 1) v_{\min}(q)} \le 1 - \frac{1}{q} + \frac{1}{q} - \frac{1}{n + 1} = 1 - \frac{1}{n + 1}.$$
     Hence $\|v t\| \ge \frac{1}{n + 1}$.
2. The first two statements follow from $t = \frac{1}{(n+1) v_1}$ and $t = \frac{1}{q}$ ($2 \le q \le n + 1$). For any $q \in \{2, \dots, \lfloor \frac{n+1}{2} \rfloor\}$, if $v_{\min}(q) \ge \frac{q}{n+1-q} v_{\max}$, then $v_{\max}^{\not q} \le v_{\max} \le \left(\frac{n+1}{q} - 1\right) v_{\min}(q)$ and (since $\frac{n+1}{q} - 1 \le \frac{n-1}{2} < n$) $v_{\max}(q) \le v_{\max} < n v_{\min}(q)$, so Part 1 certifies full LRC. (At $q = \frac{n+1}{2}$ for odd $n$, $\frac{q}{n+1-q} = 1$, so even $v_{\min}(q) = v_{\max}$ certifies full LRC!)
3. By PR #89 Theorem 2 (Part 1), if Case 1 ($t = \frac{1}{q}$) fails then $V$ has a unique even element $v_{\mathrm{even}}$ with $C_n \mid v_{\mathrm{even}}$, so $V_2 = \{v_{\mathrm{even}}\}$, $v_{\min}(2) = v_{\max}(2) = v_{\mathrm{even}} \ge C_n$, and $v_{\max}^{\not 2} \le \max V \le \frac{n - 1}{2} C_n \le \left(\frac{n+1}{2} - 1\right) v_{\min}(2)$. Applying Part 1 with $q = 2, a = 1$ completes the proof. $\square$

---

## 3. Theorem 2: Universal Scale-Ratio & Origin-Window Scale-Jump Theorem (`HYPOTHESIS`)

**Theorem 2.** Let $n \ge 2$, $\delta = \frac{1}{n+1}$, and let $V = \{v_1 < v_2 < \dots < v_n\} \subset \mathbb{Z}_{>0}$ be **any** $n$-element speed set (zero arithmetic, GCD, prime, or height assumptions).
1. *(Zero-Slack Origin Ratio)* If $v_n \le n v_1$, then $t_* = \frac{1}{(n + 1) v_1}$ certifies full LRC, with $g(V; \delta) \ge \frac{n v_1 - v_n}{(n + 1) v_1 v_n}$ whenever $v_n < n v_1$.
2. *(Origin-Window Scale-Jump Positive-Measure Theorem)* For any split index $m \in \left\{\lceil \frac{n}{2} \rceil, \dots, n - 1\right\}$ satisfying $v_m < n v_1$, put $I_0(m) := \left[\frac{\delta}{v_1},\, \frac{1 - \delta}{v_m}\right]$ (length $L_0(m) := \frac{n v_1 - v_m}{(n + 1) v_1 v_m} > 0$) and $\gamma_m := \frac{v_m}{n v_1} \in (0, 1)$. Then every $v \in \{v_1, \dots, v_m\}$ is lonely on all of $I_0(m)$, and
   $$\mathcal{E}_0(m) := \frac{2(n - m)}{n + 1} + \frac{2\delta(1 - 2\delta)}{L_0(m)^2} \sum_{j = m + 1}^{n} \frac{1}{v_j^2} < 1 \quad\Longrightarrow\quad g\!\left(V;\; \frac{1}{n + 1}\right) \ge \frac{L_0(m)}{2}\bigl(1 - \mathcal{E}_0(m)\bigr) > 0.$$
   In particular, **any** single jump satisfying the clean all-$n$ inequality
   $$\frac{v_{m + 1}}{v_m} \ge \frac{1}{1 - \gamma_m}\sqrt{\frac{2(n - m)}{2m + 1 - n}}$$
   (e.g., for $v_m \le \frac{n}{2} v_1$, a $4\times$ jump at $m = \lceil 0.60 n \rceil$ or a $6\times$ jump at $m = \lceil 0.55 n \rceil$) certifies full LRC and positive measure unconditionally for all $n \ge 2$.

### Proof of Theorem 2
On $I_0(m)$, every $v \in \{v_1, \dots, v_m\}$ satisfies $\delta = v_1 \frac{\delta}{v_1} \le v t \le v_m \frac{1 - \delta}{v_m} = 1 - \delta$. Applying PR #86 Theorem 2B (unaligned symmetric tent density $w_{\mathrm{tent}, I_0(m)}$, max $\frac{2}{L_0(m)}$) to $V_{\mathrm{fast}} = \{v_{m+1}, \dots, v_n\}$ gives $\mathbb{E}_{w_{\mathrm{tent}}}[M_{V_{\mathrm{fast}}}] \le \mathcal{E}_0(m) < 1$, proving $g(V; \delta) \ge \frac{L_0(m)}{2}(1 - \mathcal{E}_0(m)) > 0$. Bounding $\sum_{j=m+1}^n v_j^{-2} \le (n - m) v_{m+1}^{-2}$ and substituting $L_0(m) = \frac{n(1 - \gamma_m)}{(n+1) v_m}$ cancels $(n+1)^2$ identically:
$$\mathcal{E}_0(m) < 1 \;\Longleftarrow\; \left(\frac{v_{m+1}}{v_m}\right)^2 > \frac{2(n^2 - 1)(n - m)}{n^2 (1 - \gamma_m)^2 (2m + 1 - n)}.$$
Because $\frac{n^2 - 1}{n^2} < 1$, the stated square-root criterion implies strict inequality $\mathcal{E}_0(m) < 1$ for every $n \ge 2$. $\square$

---

## 4. Theorem 3 & Corollary 3A: Two-Sided Modular Collar Peeling (`HYPOTHESIS`)

**Theorem 3 (Two-Sided Modular Collar Peeling).** Let $n \ge 2$, $\delta = \frac{1}{n+1}$, $q \in \{2, \dots, n\}$, $a \in (\mathbb{Z}/q\mathbb{Z})^\times$, and let $I := \left[\frac{a}{q} + \varepsilon_{\mathrm{lo}},\, \frac{a}{q} + \varepsilon_{\mathrm{hi}}\right]$ be any non-degenerate collar ($0 \le \varepsilon_{\mathrm{lo}} < \varepsilon_{\mathrm{hi}}$, $L := \varepsilon_{\mathrm{hi}} - \varepsilon_{\mathrm{lo}} > 0$). Partition $V = V_{\mathrm{lock}}(I) \sqcup V_{\mathrm{free}}(I)$, where:
- $v \in V_q$ enters $V_{\mathrm{lock}}(I)$ if $v \varepsilon_{\mathrm{lo}} \ge \delta$ and $v \varepsilon_{\mathrm{hi}} \le 1 - \delta$;
- $v \in V_{\not q}$ enters $V_{\mathrm{lock}}(I)$ if $r_v := \frac{a v \bmod q}{q} \ge \delta$ and $r_v + v \varepsilon_{\mathrm{hi}} \le 1 - \delta$.

Then every $v \in V_{\mathrm{lock}}(I)$ satisfies $\|v t\| \ge \delta$ identically on $I$, and peeling **all** unlocked runners $V_{\mathrm{free}}(I)$ — **simultaneously absorbing giant multiples in $V_q$ AND arbitrary giant non-multiples in $V_{\not q}$** — via PR #86 Theorem 2B yields:
$$\mathcal{E}_{\mathrm{collar}}(I) := \frac{2|V_{\mathrm{free}}(I)|}{n + 1} + \frac{2\delta(1 - 2\delta)}{L^2} \sum_{v \in V_{\mathrm{free}}(I)} \frac{1}{v^2} < 1 \quad\Longrightarrow\quad g\!\left(V;\; \frac{1}{n + 1}\right) \ge \frac{L}{2}\bigl(1 - \mathcal{E}_{\mathrm{collar}}(I)\bigr) > 0.$$

**Proof.** On $I$, every $v \in V_q \cap V_{\mathrm{lock}}(I)$ has $v t \equiv v(t - \frac{a}{q}) \in [\delta, 1 - \delta] \pmod 1$, and every $v \in V_{\not q} \cap V_{\mathrm{lock}}(I)$ has $v t \equiv r_v + v(t - \frac{a}{q}) \in [\delta, 1 - \delta] \pmod 1$. Applying PR #86 Theorem 2B to $V_{\mathrm{free}}(I)$ on $I$ yields $\mathbb{E}_{w_{\mathrm{tent}, I}}[M_{V_{\mathrm{free}}}] \le \mathcal{E}_{\mathrm{collar}}(I) < 1$ and the Lebesgue measure lower bound. $\square$

*(Why this cures PR #82 Theorem 2: PR #82 required $\varepsilon_{\mathrm{hi}} \le \min_{v \in V_{\not q}} \frac{1 - \delta - r_v}{v}$, so a single $10^{50}$ non-multiple collapsed the collar to length $\sim 10^{-50}$; Theorem 3 peels giant non-multiples alongside giant multiples with $1/v^2$ decay.)*

**Corollary 3A (Continuous $\lambda$-Bridge for Case-2 Pairwise-Coprime Unbounded Tails).** In Case 2 of Theorem 1 ($n \ge 3$, $v_1 = v_{\mathrm{even}} \ge C_n$), for **any** $\lambda \in \left[\frac{n - 1}{2n},\, \frac{n - 1}{2}\right)$, partition $V \setminus \{v_1\} = V_{\mathrm{med}} \sqcup V_{\mathrm{giant}}$ where $v \le \lambda v_1$ for all $v \in V_{\mathrm{med}}$ and $|V_{\mathrm{giant}}| = k \le \lfloor \frac{n - 1}{2} \rfloor$. Whenever
$$\sum_{v \in V_{\mathrm{giant}}} \left(\frac{v_1}{v}\right)^2 < \frac{(n - 1 - 2\lambda)^2 (n + 1 - 2k)}{8\lambda^2 (n^2 - 1)},$$
full LRC holds with positive measure inside $I_\lambda := \left[\frac{1}{2} + \frac{\delta}{v_1},\, \frac{1}{2} + \frac{1/2 - \delta}{\lambda v_1}\right]$. At $\lambda = \frac{n - 1}{2n}$, the right-hand cap equals $\frac{(1 - 2\delta)(n + 1 - 2k)}{2}$, recovering PR #89 Theorem 3 identically, while $\lambda \to \frac{n - 1}{2}$ bridges continuously into Theorem 1 Part 3.

**Proof.** On $I_\lambda$ ($L_\lambda = \frac{n - 1 - 2\lambda}{2\lambda(n+1)v_1} > 0$), $v_1 \varepsilon_{\mathrm{hi}} = \frac{n - 1}{2\lambda(n+1)} \le \frac{n}{n+1} = 1 - \delta$ (since $\lambda \ge \frac{n - 1}{2n}$), and every odd $v \in V_{\mathrm{med}}$ satisfies $\frac{1}{2} + v \varepsilon_{\mathrm{hi}} \le 1 - \delta$. Substituting $L_\lambda$ into Theorem 3 cancels $(n + 1)^2$ identically and gives the exact cap. $\square$

---

## 5. Reproduced Pure-`int`/`Fraction` Certificates (`REPRODUCED`, 6/6 Checks in `1.05s`)

Running `python3 -W error research/dec18-r-conflict-modular-boundary-scale-jump-and-two-sided-collar-lrc/check_r_conflict_modular_boundary_scale_jump_and_two_sided_collar_lrc.py` certifies all `6/6` checks with zero floating-point trust:

| Check | Result Certified | Exact Verified Output |
|---|---|---|
| **Check 1** (Thm 1) | Zero-slack $r = 4$ boundary (`n=10, q=3`), sharp $q = \lfloor\frac{n+1}{2}\rfloor$ (`n=5, 21`), `n=100, q=5, r=20`, and $\frac{n+1}{2}\times$ coprime upgrade (`n=10..100`) | Zero slack `1/11 == 1/11`; coprime ceiling jumps `5.5x` (`n=10`), `10.5x` (`n=20`), `25.5x` (`n=50`), **`50.5x`** (`n=100`: **`9.204e+23`**) |
| **Check 2** (Thm 2) | Origin-window scale-jump tent peeling $I_0(m)$ (`n=60, 100, 200`, up to $10^{50}+19$) | `E_0 = 0.90127, 0.90187, 0.81126 < 1`; `g(V) >= 5.40e-04, 1.71e-04, 6.81e-04 > 0` + exact witnesses in $I_0(m)$ |
| **Check 3** (Thm 3) | Two-sided modular collar with giant multiples AND giant non-multiples up to $3 \times 10^{50}$ (`n=100, q=3` & `q=2`) | PR #82 collar **EMPTY** (`3.23e-51 < 3.30e-04`); Thm 3 certifies `k_free=35`, `E_collar = 0.69312, 0.69308 < 1`, `g >= 4.88e-04` + exact witnesses |
| **Check 4** (Cor 3A) | Exact identity at $\lambda = \frac{n-1}{2n}$ + `n=50` Case-2 coprime bridge (`23` med in `(C_50, 10 C_50]` + `20` giants to $10^{30}$) | Defeats BOTH PR #89 Thm 3 AND Thm 1; Cor 3A ($\lambda = 10$) gives `sum(C_50/v)^2 = 1.896e-15 < 0.0046`, `E_collar = 0.78431 < 1` + exact witness |
| **Check 5** (Thm 4) | Two-Tier Unified Certifier across `12` diverse adversarial bosses (`n = 20..160`), **strictly analytic** (zero lucky search) | **12/12 certified**, explicitly exercising all 6 analytic branches: `Tier1-Origin`, `Tier1-EmptyDiv`, `Tier1-Boundary`, `Tier2-OriginJump`, `Tier2-Collar`, `Tier2-PR88-GCDSwallow` |

---

## 6. Honest Exact Boundary: All-Forcing Zero-Jump Hard-Core Survivor (`Check 6`, `OPEN QUESTION`)

Check 6 explicitly constructs an $n = 40$ **All-Forcing Zero-Jump Survivor**
$$V_{\mathrm{hc}} = \{1, \dots, 19\} \cup \{41, 46, 48, 50, 52, 54, 56, 58, 60, 62, 63, 64, 66, 68, 70, 72, 74, 76, 78, 80, 99\}$$
($\max V_{\mathrm{hc}} = 99 > 2n = 80$) and verifies that it **simultaneously defeats all six analytic walls**:
1. Origin ratio ($99 > 40$);
2. Empty divisor $q \in \{2, \dots, 41\}$ (none);
3. Theorem 1 analytic forcing condition $v_{\min}(q) \ge \frac{q}{41 - q} v_{\max}$ (fails for **all** $q = 2, \dots, 20$);
4. Theorem 2 origin-window $I_0(m)$ ($v_{20} = 41 \ge 40 \cdot v_1$, empty for all $m \ge 20$);
5. Theorem 3 single-collar $a = 1$ tent peeling across all primes $q \le 19$ (fails);
6. PR #88 GCD Arc-Swallowing ($\frac{2}{41}\sum \rho_{\gcd} = 1.3385 > 1$, fails).

Yet **zero-discretization exact PR #86 BBMST conditioning** (`30 + 10` split) immediately certifies it with generous margin:
$$\operatorname{meas}(G_1) = 0.19003, \qquad \mathbb{E}_{\mathbb{P}_1}[M_{V_2}] = 0.81948 < 1 \quad\Longrightarrow\quad g\!\left(V_{\mathrm{hc}};\, \frac{1}{41}\right) \ge 0.03430 \le 0.05995 = g_{\mathrm{exact}},$$
with verified rational lonely witness $t^* = \frac{2159}{85280}$ ($\min_v \|v t^*\| = 0.02530 \ge \frac{1}{41} \approx 0.02439$).

**Exact Remaining Analytic Bridge (`OPEN QUESTION`):** Any speed set escaping our Two-Tier Unified Certifier must be an all-forcing, zero-jump, intermediate-GCD set like $V_{\mathrm{hc}}$ — obeying $v_{\min}(q) < \frac{q}{n+1-q} v_{\max}$ for every $q \le \lfloor \frac{n+1}{2} \rfloor$ yet having $\frac{1}{n}\sum \rho_{\gcd} \ge \frac{1}{2}$. Turning PR #86's exact BBMST common-start overlap harvest ($\mathbb{E}_{\mathbb{P}_{T-1}}[M_{V_T}] < 1$, which crushed $V_{\mathrm{hc}}$ at `0.81948`) into an analytic all-$n$ theorem on such all-forcing cores is the razor-sharp next target.

---

## 7. Reproducibility

```bash
python3 -W error research/dec18-r-conflict-modular-boundary-scale-jump-and-two-sided-collar-lrc/check_r_conflict_modular_boundary_scale_jump_and_two_sided_collar_lrc.py
python3 -m unittest discover -s tests
```
