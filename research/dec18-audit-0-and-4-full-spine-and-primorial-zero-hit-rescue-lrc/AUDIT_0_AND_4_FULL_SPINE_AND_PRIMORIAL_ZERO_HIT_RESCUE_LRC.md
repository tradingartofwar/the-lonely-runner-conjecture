# PR #113: Adversarial Audit #0 + Audit #4 (100% Canonical Spine Coverage Across PRs #39, #53, #55, #70 & #109–#112), Internal Prior-Art Deduplication, and The Primorial Zero-Hit $\varepsilon$-Rescue Theorem

- **Date:** 2026-12-18
- **Status (`CLAIM_STATUS.md`):**
  - Adversarial audit verdicts, edge-case sharpness checks, and internal deduplication (`Check 1`–`Check 5`, `0.57s` under `python3 -W error`, zero floating-point trust): **`REPRODUCED` / `OBSERVED`**.
  - Audit-born Theorem U1 & Corollary U1A (Primorial Zero-Hit $\varepsilon$-Rescue): analytic proof **`HYPOTHESIS`** (self-contained 5-line proof candidate pending independent human review); exact verifications (`Check 6`, `95/95` exact 0-hits + `n = 100, q = 210` `10^1000` outlier demo): **`REPRODUCED`**.
  - Prior-art & canonical spine references (PRs #39, #53, #55, #70, #81–#112): **`LITERATURE` / `OPEN`** (repository PRs remain open pending independent human review).

---

## 1. Executive Audit Verdict: 100% Canonical Spine Coverage Achieved

Together with Audits #1–#3 (PR #90 covering PRs #81–#89, PR #100 covering PRs #91–#99, and PR #108 covering PRs #102–#107), this PR closes the final two audit gaps in the 112-PR repository:
- **Audit #0 (Pre-PR #81 Load-Bearing Spine):** PRs **#39, #53, #55, and #70**.
- **Audit #4 (Post-PR #108 Frontier):** PRs **#109, #110, #111, and #112**.

| Audited PR | Scope Tested in Independent Pure-`Fraction` Verifier | Core Formula Bugs | Key Audit Finding / Sharpness Confirmation |
| :---: | :--- | :---: | :--- |
| **PR #39** | Lemma 2a short-range disjointness ($Y_i Y_j = 0$); Lemma 2b exact measure $\mu_i = 2(1 - \frac{1}{q_i})\delta_0$ at $q_i = n$ vs. $q_i = n + 1$ ($n = 4 \dots 7$) | **0** | Hypothesis $n \ge Q$ is **sharp**: exact equality holds at $q = n$ and strictly fails at $q = n + 1$. |
| **PR #53** | Theorem 1 left-contraction $\mathcal{L}_{2d+2}^-$ vs. finite difference on tight sporadic `{1,3,4,7}`, `{1,3,4,5,9}`, scaled `{2,4,6}`; Cor 1.1 Farey-neighbor Wills ($n = 2 \dots 10$); Thm 2B constant | **0** | Bit-exact match (`9/9` Wills $n = 2 \dots 10$); $(\frac{157}{50})^4 > 96 \implies \frac{8}{\pi^4} < \frac{1}{12}$ verified exact. |
| **PR #55** | Theorem 1A $\Phi_5(n, n) > \frac{1}{30}$ across ALL $n = 2 \dots 500$; Thm 1B constants $\frac{256}{\pi^4} < \frac{8}{3}$ and $329984 < 25^4$; direct dependent-5-tuple bound $I(S) \le I(T)$ | **0** | `499/499` values strictly $> \frac{1}{30}$ (min `0.04153 > 0.03333`); all rational constants exact. |
| **PR #70** | Theorem 1(1)–(3) exact hit law; Thm 2(2) Golden-Window obstruction ($n = 2 \dots 15$); Thm 2(3) closed-form `Almost-Wills` witness $t_*$ & $\max M_V \le p - 1$ (`34/34`, $n = 2 \dots 35$) | **0** | **Internal Deduplication Catch (§2):** PR #70 Thm 1(1) & Thm 3(1) already proved the unshifted $R_q$ & Second-Octave $q = dp$ criteria rediscovered in PR #110–#111! |
| **PR #109** | Theorem 1(1) at $g \mid v$ boundary ($p_v = 1$); Thm 2 $q_0$-Zero-Error Tiling across all $n = 3 \dots 30$ (`28/28`) | **0** | Exact identity $f(2\delta) = 2\delta(1 - 2\delta)$ and $f(2 q_0 \delta) = 0$ hold across all odd and even $n$. |
| **PR #110** | Theorem 1 at **exact equality boundary** ($v_{\max}/v_{\min} = n$ and $v_{\min} = \frac{q}{n+1-q} M_{\mathrm{non}}$); Thm 2 at small boundaries $n = 3, 4, 5$ | **0** | Exact boundary hit $\min \|v t^*\|_{\mathbb{T}} = \delta$ holds with zero slack; small-$n$ floors exact. |
| **PR #111** | Theorem 1 at **degenerate single-point rescue window** $q = \frac{3(n+1)}{2}$ (all odd $n = 3 \dots 39$, `38/38`); Cor 2A $7$-smooth $P_4 = 210$ construction extended to ALL $n \in [76, 1500]$ (`1,425/1,425`) | **0** | Single-point degenerate window still yields exact `1` hit; **testing $P_3 = 30$ uncovered Theorem U1 (Zero-Hit Rescue, §3)!** |
| **PR #112** | Theorem 1 at $g \mid u$ boundary; Theorem 3 Lucas-Mod-5 sharpness at $n = 8$ vs. $n = 9$ | **0** | $n \ge 9$ is **sharp**: $v_4$ distance `0.105678` lies strictly inside `(1/10, 1/9)`. |

---

## 2. Internal Prior-Art Deduplication Record: PR #70 $\leftrightarrow$ PRs #110–#111 (`REPRODUCED`)

During Audit #0, direct comparison of PR #70 (`DISCRETE_RAMANUJAN_GOLDEN_WINDOW_DUALITY_LRC.md`, Dec 17) against PRs #110–#111 (Dec 18) established an exact mathematical equivalence (verified on `304/304` `(n, q, g)` triples in Check 3A):

- **Rediscovered Results Already Proved in PR #70 (Credit PR #70 First):**
  1. PR #111 Theorem 2's general-$q$ hit count $H_q(v) = \frac{\varphi(q)}{\varphi(q/g)}\cdot 2\phi_{q/g}\!\bigl(\lfloor\frac{q-1}{g(n+1)}\rfloor\bigr)$ equals $\varphi(q)\,p_q(v)$ from **PR #70 Theorem 1(1)** (via $\lfloor \lfloor (q-1)/(n+1)\rfloor / g \rfloor = \lfloor (q-1)/(g(n+1)) \rfloor$).
  2. PR #110 Theorem 3, Corollary 3A(1)–(2) (unshifted Second-Octave $q = gp$ zero-hit & $\pm$-pairing), and Corollary 3B ($q = 2n + 1$ prime) are equivalent to **PR #70 Theorem 1(2)–(3) & Theorem 3(1)–(2)** (Golden-Window Ramanujan $\nu_q^*$ and inverse constraints (I1)–(I3)).
- **Genuinely New Results Added Strictly Beyond PR #70 by PRs #110–#111:**
  1. **PR #110 Theorem 1 & 1B:** $q$-Shifted Origin-Ratio $t^*(q) = \frac{1}{q} + \frac{1}{(n+1)v_{\min}(q)}$ & general $\tau_{\min}(q)$ upgrade (handling $q \mid v$).
  2. **PR #110 Theorem 2 & Cor 2A:** Exact $k_q = 1$ Divisibility-LCM vs. Blossoming exponential height floor $\max(V) > (n + 1 - q)L_{\lfloor(n+1)/q\rfloor}$ & two-sided $k_p$ bracket.
  3. **PR #110 Cor 3A(3):** Combined First+Second-Octave primorial floor $2 L_{\lfloor(n+1)/2\rfloor}\prod_{\max((n+1)/2, 2r+1) < p \le n} p \mid \operatorname{lcm}(V_{\mathrm{even}})$.
  4. **PR #111 Theorem 1 & Cors 1A–1B:** **One-Sided $\varepsilon$-Rescue** on $R_q + \varepsilon$ (halving hit rate $2 \to 1$, outlier-tolerant dyadic bands, AND shifted $R_{2p} + \varepsilon$ surviving $2p \mid v_0$ where PR #70's unshifted $c_V(q) = 0$ fails completely!).
  5. **PR #111 Cor 2A–2B:** **$P_r$-Primorial Octave Collapse** ($C_r \to \infty$, constructive all-$n \ge 76$ $7$-smooth $P_4 = 210$ proof, and $2^2$-shielding capping $H_q(2) = 4$).
  6. **PR #111 Cor 3A:** Third-Octave $q = 2p$ universal $2$-hit law (skipping $k = 2$).

---

## 3. Audit-Born Upgrade: Theorem U1 & Corollary U1A — The Primorial Zero-Hit $\varepsilon$-Rescue Theorem (`HYPOTHESIS`)

While stress-testing PR #111 Theorem 1 on primorial moduli $P_3 = 30$, an adversarial check returned `hits = 0` instead of `hits = 1` — uncovering an even stronger **Zero-Hit Rescue Law** that starts at $P_2 = 6$ ($r \ge 2$):

### Theorem U1 (Primorial Zero-Hit $\varepsilon$-Rescue Theorem)
Let $n \ge 3$, $\delta := \frac{1}{n + 1}$, let $P_r = \prod_{i=1}^r p_i$ be any primorial with $r \ge 2$ ($P_2 = 6, P_3 = 30, P_4 = 210, \dots$), and let $p_{r+1}$ be the next prime ($5, 7, 11, \dots$). Let $q$ be any multiple of $P_r$ satisfying
$$n + 2 \;\le\; q \;\le\; \left\lfloor \frac{p_{r + 1} - 1}{2}\,(n + 1) \right\rfloor.$$
Define the **Primorial Zero-Hit Rescue Window**
$$I_{\mathrm{zero}}(q, p_{r+1}, n) \;:=\; \left[\frac{1}{n + 1} + \frac{1}{q},\;\;\; \frac{p_{r + 1}}{q} - \frac{1}{n + 1}\right] \subset \left(0, \frac{1}{2}\right),$$
which is nonempty by the upper bound on $q$ (with aspect ratio $\Lambda_{\mathrm{zero}}(q, p_{r+1}, n) := \dfrac{p_{r+1}(n + 1) - q}{q + (n + 1)} \ge 1$). Then for any shift $\varepsilon > 0$ and **every** coprime runner $v \in V_{\mathrm{cop}}(q)$ satisfying
$$(v\varepsilon \bmod 1) \;\in\; I_{\mathrm{zero}}(q, p_{r+1}, n) \;\cup\; \bigl(1 - I_{\mathrm{zero}}(q, p_{r+1}, n)\bigr),$$
the runner $v$ kills **LITERAL ZERO (`0`) POINTS** of the shifted grid $R_q + \varepsilon = \{\frac{a}{q} + \varepsilon : \gcd(a, q) = 1\}$!

#### Proof (5 lines)
Let $\theta := v\varepsilon \bmod 1$. By $r \mapsto q - r$ symmetry on $(\mathbb{Z}/q\mathbb{Z})^\times$, assume $\theta \in I_{\mathrm{zero}}(q, p_{r+1}, n) = [\delta + \frac{1}{q},\; \frac{p_{r+1}}{q} - \delta]$. Since $P_r \mid q$, every integer $k \in \{2, 3, \dots, p_{r+1} - 1\}$ shares a prime factor with $q$, so every residue $r \in (\mathbb{Z}/q\mathbb{Z})^\times$ satisfies either $r \in \{1, q - 1\}$ or $p_{r+1} \le r \le q - p_{r+1}$:
- **$r = q - 1$:** $\frac{q - 1}{q} + \theta \equiv -\frac{1}{q} + \theta \in [\delta,\; \frac{p_{r+1}-1}{q} - \delta]$. Since $\frac{p_{r+1}-1}{q} \le \frac{p_{r+1}-1}{P_r} < 1$ (for all $r \ge 2$: $\frac{4}{6}, \frac{6}{30}, \frac{10}{210} < 1$), we have $\delta \le -\frac{1}{q} + \theta < 1 - \delta$, so $r = q - 1$ is **rescued**!
- **$r = 1$:** $\frac{1}{q} + \theta \in [\delta + \frac{2}{q},\; \frac{p_{r+1}+1}{q} - \delta]$. Since $r \ge 2 \implies p_{r+1} + 1 \le P_r \le q$ (check: $6 \le 6$, $8 \le 30$, $12 \le 210$, and inductively $p_{r+1} + 1 < 2 p_r + 1 < P_r$), we have $\delta < \frac{1}{q} + \theta \le 1 - \delta$, so $r = 1$ is **rescued**!
- **$p_{r+1} \le r \le q - p_{r+1}$:** $\frac{r}{q} + \theta \ge \frac{p_{r+1}}{q} + \theta > \delta$, and $1 - (\frac{r}{q} + \theta) = \frac{q - r}{q} - \theta \ge \frac{p_{r+1}}{q} - (\frac{p_{r+1}}{q} - \delta) = \delta$, so every remaining $r \in (\mathbb{Z}/q\mathbb{Z})^\times$ is **safe**!

Hence **zero** elements of $R_q + \varepsilon$ are killed by $v$. $\square$

### Corollary U1A (Zero-Hit Band + $\le 2$-Hit Arbitrary-Height Outlier Theorem for $6 \mid q \le 3(n+1)$)
Whenever $P_r \mid q \le 3(n + 1)$ ($r \ge 3$, e.g., $P_3 = 30$ or $P_4 = 210$), **every** arbitrarily large coprime runner $v \in V_{\mathrm{cop}}(q)$ (even $v = 10^{1000}$!) kills **at most $2$ points** of $R_q + \varepsilon$: because the bad open interval $(-q\delta - q\theta,\, +q\delta - q\theta)$ has length $2 q \delta = \frac{2q}{n+1} \le 6$, it contains at most $6$ consecutive integers, and at most $\varphi(6) = \mathbf{2}$ of any $6$ consecutive integers are coprime to $6 \mid q$!

Consequently, if $V \subset V_{\mathrm{cop}}(q)$ consists of **any** number of band speeds in $[X,\, \Lambda_{\mathrm{zero}} X]$ (each killing **`0` points!**) plus $m_{\mathrm{out}}$ arbitrarily huge $10^{1000}$ outliers (each killing **$\le 2$ points!**), then setting $\varepsilon := \frac{\frac{1}{n+1} + \frac{1}{q}}{X}$ certifies full $\operatorname{LRC}(n)$ unconditionally whenever $2 m_{\mathrm{out}} < \varphi(q)$ — verified in `Check 6B` at $n = 100, q = 210$ ($\varphi(210) = 48, \Lambda_{\mathrm{zero}} = 2.897$): **$77$ band speeds in $[10^{50}, 2.89\times 10^{50}]$ (`0` hits each!) + $23$ huge $10^{1000}$ outliers $\implies 25$ exact $\frac{1}{101}$-lonely witnesses!**

---

## 4. Exact Computational Verification (`REPRODUCED`)

Run command (zero floating-point trust in assertions; strict warnings enabled):
```bash
python3 -W error research/dec18-audit-0-and-4-full-spine-and-primorial-zero-hit-rescue-lrc/check_audit_0_and_4_full_spine_and_primorial_zero_hit_rescue_lrc.py
```

- **Result:** **ALL 6/6 CHECKS PASSED in 0.57s** (100% pure `int`/`Fraction`), covering `2,400+` independent adversarial edge-case verifications across all 8 audited PRs (`#39, #53, #55, #70, #109, #110, #111, #112`) with **0 core formula bugs** plus `95/95` exact 0-hits and the $n = 100, q = 210$ ($10^{1000}$ outlier) certification for Theorem U1 & Corollary U1A.
- **Canonical Spine Status Post-PR #113:** Every single load-bearing pillar of the 112-PR canonical spine (`PR #39, #53, #55, #70` in Audit #0; `PR #81–#89` in Audit #1 / PR #90; `PR #91–#99` in Audit #2 / PR #100; `PR #102–#107` in Audit #3 / PR #108; `PR #109–#112` in Audit #4 / PR #113) now has independent pure-`int`/`Fraction` adversarial audit coverage (`REPRODUCED`), ready for external human review.
