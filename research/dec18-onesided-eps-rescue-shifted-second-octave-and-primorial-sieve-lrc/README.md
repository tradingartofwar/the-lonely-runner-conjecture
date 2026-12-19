# PR #111: One-Sided $\varepsilon$-Rescue, Shifted Second-Octave $q = 2p$ Kill Switch, Universal Multi-Octave Partial-GCD Formula, and the $P_r$-Primorial Octave Sieve

## Contents

- [`ONESIDED_EPS_RESCUE_SHIFTED_SECOND_OCTAVE_AND_PRIMORIAL_SIEVE_LRC.md`](ONESIDED_EPS_RESCUE_SHIFTED_SECOND_OCTAVE_AND_PRIMORIAL_SIEVE_LRC.md): Full self-contained statements, proofs (`HYPOTHESIS`), verified tables (`REPRODUCED`), and honest remaining open boundaries (`OPEN QUESTION`).
- [`check_onesided_eps_rescue_shifted_second_octave_and_primorial_sieve_lrc.py`](check_onesided_eps_rescue_shifted_second_octave_and_primorial_sieve_lrc.py): Zero-float-trust pure-`int`/`Fraction` verifier covering all 6 checks (`0.41s`).

## Reproduce

```bash
python3 -W error research/dec18-onesided-eps-rescue-shifted-second-octave-and-primorial-sieve-lrc/check_onesided_eps_rescue_shifted_second_octave_and_primorial_sieve_lrc.py
python3 -m unittest discover -s tests
```

## Highlights

1. **Theorem 1 & Cor 1A (One-Sided $\varepsilon$-Rescue & Outlier-Tolerant Dyadic Bands):** Halves the Second-Octave coprime kill rate from $2$ to $1$ on $R_q + \varepsilon$ ($q \in [n+2, \lfloor \frac{3(n+1)}{2}\rfloor]$) while capping arbitrarily huge $10^{1000}$ outliers at $\le 3$ hits — certifying dyadic clusters + tiny & huge outliers (`m_low + 2*m_out < phi(q) - n`).
2. **Corollary 1B (Shifted Second-Octave $q = 2p$ Kill Switch):** Directly closes PR #110 Check 6's $2p \mid v_0$ barrier (`n = 40, q = 58` with $3$ multiples of $58$ + $9$ huge $10^{100}$ odds $\implies 19$ exact witnesses where PR #110 got $0$).
3. **Theorem 2 & Cors 2A–2B (Universal Multi-Octave Partial-GCD & $P_r$-Primorial Octave Sieve):** Proves exact $H_q(v) = \frac{\varphi(q)}{\varphi(q/g)} \cdot 2\phi_{q/g}\!\bigl(\lfloor \frac{q-1}{g(n+1)}\rfloor\bigr)$ across all octaves; proves $P_4 = 210$ crosses $C_4 = \frac{44}{35} = 1.25714 > 1$ with a 5-line constructive $7$-smooth proof for all $n \ge 76$ plus $2^2$-shielding (`H_q(2) = 4`).
4. **Theorem 3 & Cor 3A (Third-Octave $q = 2p$ Universal $2$-Hit Law):** Because $2 \mid 2p$ skips $k = 2$, both coprime odds and evens ($2p \nmid v$) kill at most $2$ points in the third octave, certifying up to $\sim \frac{3}{4} n$ distinct $\pm$-classes.
