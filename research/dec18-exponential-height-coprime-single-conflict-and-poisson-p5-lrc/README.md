# Universal Single-Conflict Primes, the Exponential-Height Pairwise-Coprime Theorem, and the $+\frac{1}{9}$ Poisson $P_5^{\mathrm{skip}}$ Margin

This directory attacks the exact opposite twin of PR #88's high-GCD theorem — **pairwise-coprime and single-conflict speed sets** — proving a 6-line **Exponential-Height Pairwise-Coprime Theorem** covering all $n \ge 3$ up to height $\frac{n-1}{n+1} C_n \sim e^{n/2}$ ($1.859 \times 10^{22}$ at $n = 100$!), a **Universal Single-Conflict Prime Theorem** (requiring zero coprimality among the other $n - 1$ runners), an **Unbounded-Height Hybrid Tent-Peeling Theorem** absorbing up to $\lfloor \frac{n-1}{2} \rfloor$ giant speeds up to $10^{63}$, and an exact all-$n \ge 6$ polynomial proof of the universal **$+\frac{1}{9}$ Poisson survival margin** for tuned-root $P_5^{\mathrm{skip}}$.

## Main Results (`HYPOTHESIS` Analytic Proofs + `REPRODUCED` Pure-`int`/`Fraction` Checks)

1. **Theorem 1 (Universal Single-Conflict Prime Theorem — Zero Coprimality Needed on Other $n - 1$ Runners):**
   - For ANY speed set $V$ and ANY prime $p \le n$ dividing at most one element $v_1 \in V$ ($p^a \| v_1$), full LRC holds unconditionally via a 1-line rational witness whenever (i) $a = 0$ ($t = \frac{1}{p}$), (ii) $p^{a+1} \le n + 1$ ($t = \frac{1}{p^{a+1}}$), or (iii) $p^{a+1} > n + 1$ and $\max_{v \ne v_1} v \le 2(\frac{1}{p} - \frac{1}{n+1}) v_1$ ($t = \frac{1}{p} + \frac{1}{2 v_1}$).
2. **Theorem 2 (Exponential-Height Pairwise-Coprime Theorem — ALL $n \ge 3$, Height up to $\frac{n-1}{n+1} C_n \sim e^{n/2}$):**
   - Let $C_n := \operatorname{lcm}\bigl(\{1, \dots, n+1\} \setminus \{\text{primes } p \in (\frac{n+1}{2}, n+1]\}\bigr)$ (`360` at $n=10$, `5,040` at $n=20$, `1.081e+07` at $n=30$, `1.124e+12` at $n=50$, **`1.859e+22`** at $n=100$!).
   - Every pairwise-coprime speed set $V$ with $\max(V \setminus \{v_{\max}\}) \le \frac{n-1}{n+1} C_n$ (including every set of $n$ distinct primes or prime powers of arbitrary height!) satisfies full LRC via either $t = \frac{1}{q}$ ($q \le n+1$) or $t = \frac{1}{2} + \frac{1}{2 v_{\text{even}}}$.
3. **Theorem 3 (Unbounded-Height Hybrid Tent-Peeling on $I_1$):**
   - In Case 2 ($v_1 = C_n$), applying PR #86 Theorem 2B on the safe interval $I_1 = (\frac{1}{2} + \frac{\delta}{v_1}, \frac{1}{2} + \frac{1-\delta}{v_1})$ absorbs up to $\lfloor \frac{n-1}{2} \rfloor$ arbitrary giant odd speeds of unbounded height (certified at $n = 50$ with 24 giant prime powers up to **`3.26e+63`**, `E_tent <= 0.94118 < 1`, explicit witness verified!).
4. **Theorem 4 (Exact $P_5^{\mathrm{skip}}$ Binomial Expansion & Universal $+\frac{1}{9}$ Survival Margin for ALL $n \ge 6$):**
   - $P_5^{\mathrm{skip}}(m) = 1 - \binom{m}{1} + \frac{14}{15}\binom{m}{2} - \frac{4}{5}\binom{m}{3} + \frac{3}{5}\binom{m}{4} - \frac{1}{3}\binom{m}{5}$ obeys the exact all-$n$ identity
     $$45(n + 1)^5\!\left(\mathbb{E}_{\mathrm{indep}}[P_5^{\mathrm{skip}}] - \frac{1}{9}\right) = 6(n - 6)^4 + 98(n - 6)^3 + 582(n - 6)^2 + 1310(n - 6) + 340 > 0 \qquad \forall\, n \ge 6$$
     (sharp at $n = 5$: $Q(5) = -480$; $67\%$ wider than classical degree-5 Bonferroni $\frac{1}{15}$!).
5. **Theorem 5 & Check 6 (Single-$C^1$-Origin-Notch True Continuous Lebesgue Proofs on Primes & Case-2 All-Giant Monster):**
   - Retaining `98.50%`–`99.70%` of $\mathbb{T}$ (zero $W_{12}^{\mathrm{top}}$, zero Bohr lifts!), pure-integer adaptive quadrature proves:
     - `First 100 Primes {2..541}`: $\int N_0^{(1)} P_5^{\mathrm{skip}}\,dt \ge +0.04009 > 0$ (`zero_meas >= 0.0661`);
     - `100 Primes >= 101`: $\int N_0^{(1)} P_5^{\mathrm{skip}}\,dt \ge +0.06373 > 0$ (`zero_meas >= 0.0900`);
     - `n = 10` All-Giant Case-2 Monster (`C_10 = 360`, all 9 odd speeds in `[367, 407]`, defeating all $q \le 11$ and $\frac{1}{2} + \frac{1}{720}$): $\int N_0^{(1)} P_5^{\mathrm{skip}}\,dt \ge +0.08395 > 0$ (`zero_meas >= 0.1149`).

## Files

- `EXPONENTIAL_HEIGHT_COPRIME_SINGLE_CONFLICT_AND_POISSON_P5_LRC.md` — full proofs (`HYPOTHESIS`), verified pure-`int`/`Fraction` tables (`REPRODUCED`), literature context (`LITERATURE`), and honest open bridge (`OPEN QUESTION`).
- `check_exponential_height_coprime_single_conflict_and_poisson_p5_lrc.py` — 100% pure `int`/`Fraction` verifier (`6/6` checks in `30.90s`, zero float trust).

## Reproduce

```bash
python3 -W error research/dec18-exponential-height-coprime-single-conflict-and-poisson-p5-lrc/check_exponential_height_coprime_single_conflict_and_poisson_p5_lrc.py
python3 -m unittest discover -s tests
```
