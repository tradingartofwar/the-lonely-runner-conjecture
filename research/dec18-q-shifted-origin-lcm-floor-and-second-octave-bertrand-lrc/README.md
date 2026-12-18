# PR #110: $q$-Shifted Origin-Ratio Theorem, Exact $k_q = 1$ Divisibility-LCM Floor, and Second-Octave $\pm$-Pairing / $q = g p$ Sub-$50\%$ Kill Switches

## Contents

- [`Q_SHIFTED_ORIGIN_LCM_FLOOR_AND_SECOND_OCTAVE_BERTRAND_LRC.md`](Q_SHIFTED_ORIGIN_LCM_FLOOR_AND_SECOND_OCTAVE_BERTRAND_LRC.md): Full self-contained statements, proofs (`HYPOTHESIS`), verified tables (`REPRODUCED`), and honest remaining open boundaries (`OPEN QUESTION`).
- [`check_q_shifted_origin_lcm_floor_and_second_octave_bertrand_lrc.py`](check_q_shifted_origin_lcm_floor_and_second_octave_bertrand_lrc.py): Zero-float-trust pure-`int`/`Fraction` verifier covering all 6 checks (`0.39s`).

## Reproduce

```bash
python3 -W error research/dec18-q-shifted-origin-lcm-floor-and-second-octave-bertrand-lrc/check_q_shifted_origin_lcm_floor_and_second_octave_bertrand_lrc.py
python3 -m unittest discover -s tests
```

## Highlights

1. **Theorem 1 & 1B ($q$-Shifted Origin-Ratio & $\tau_{\min}(q)$ Upgrade):** Generalizes PR #91 from $q = 1$ to all $q \in \{1, \dots, n\}$; crushes interleaved $10^{50}$ bosses where $\max(V)/\min(V) \gg n$ and $(n + 1) \mid v_0$.
2. **Theorem 2 & Cor 2A (Exact $k_q = 1$ Divisibility-LCM Floor):** Forces $\max(V) > (n + 1 - q)\, L_{\lfloor(n+1)/q\rfloor}$ whenever $|V_{\mathrm{div}}(q)| = 1$ ($> 3.068 \times 10^{23}$ at $n = 100, q = 2$) and brackets $k_p$ from both sides on minimal counterexamples.
3. **Theorem 3 & Cors 3A–3B (Second-Octave $\pm$-Pairing & $q = gp$ Sub-$50\%$ Kill Switch):** Every $1 < \gcd(v, q) < q$ runner kills $0$ points of $R_q$ for $q \in [n+2, 2n+1]$; every coprime runner kills at most $2$ (paired via $\pm v \bmod q$). Certifies up to $42.5\%$ odd runners at $g = 2, n = 40$ AND **sub-$50\%$** $g = 3$ cores ($35\%$ multiples of $3$ at $n = 100, q = 201$), and combines First+Second Octaves to force $\operatorname{lcm}(V_{\mathrm{even}}) \ge 2.324 \times 10^{40}$ at $n = 100, |V_{\mathrm{odd}}| = 20$.
