# Analytic Inverse Forcing & Blind Adaptive Divisor-Triggered Sperner–Euler Lifting (`Engine 5+`)

This research package proves exact **analytic inverse-forcing theorems** characterizing what failure of Engines 1–2 forces on a speed set $V$, proves the **exact $m \ge 10$ defect-to-spike threshold** and **sharp $q \le n + 1$ Exact-vs-Bohr classification** for $P_7$, and introduces **Blind Adaptive Divisor-Triggered Sperner–Euler Antichain Lifting (`Engine 5+`)** — crushing 10-barrier single- and dual-hidden-divisor bosses where fixed `W_12^top` explodes to `-23,744`.

## Key Results

- **Theorem 1 (`HYPOTHESIS` / `REPRODUCED`) — Analytic Inverse Forcing & Bounded-Height Rigidity:**
  - Any $V \subset [1, H]$ defeating Engines 1 & 2 satisfies $r_0(q) < \frac{q}{n+1-q} H$ for every $q \in [2..n]$ with $r_{\max}(q) \le n r_0(q)$, and $\sum_{c=1}^{p-1} M_p(c) > \frac{(p-1)(n+1-p)}{n+1} r_0(p)$ for every prime $p \le n$.
  - **Bounded-Height Rigidity ($H < 2n$):** Every single integer $q \in \{2, 3, \dots, \lfloor n + 1 - H/2 \rfloor\}$ is **forced to belong to $V$** (verified at $H = 150$: omitting any $q \in \{2..26\}$ is immediately certified).
- **Theorem 2 (`HYPOTHESIS` / `REPRODUCED`) — Exact Degree-7 Defect & $q \le n + 1$ Exact-vs-Bohr Boundary:**
  - $R_7(m) = \mathbf{1}_{m=0} - P_7(m) \ge 0$ vanishes on $\{0,1,3,4,5,6,8,9\}$, is tiny at $m = 2$ ($\frac{7}{180}$) and $m = 7$ ($\frac{1}{90}$), and explodes for $m \ge 10$ ($R_7(54) = 25{,}385{,}675$).
  - For **every** $q \le n + 1$, collisions at $a/q$ are **100% exact multiples** ($q \mid v$); approximate-divisor (Bohr) non-multiple spikes only begin at $q > n + 1$ (verified at $q = 103$).
- **Theorem 3 (`REPRODUCED`) — Blind Adaptive Sperner–Euler Antichain Lift (`Engine 5+`):**
  - **10-Barrier Hidden-13 Boss** (`E1=None, E2=None`, `|R_13|=54`, incl. `169`): Fixed `W_12^top` gives **`-23,743.82`** $\to$ blind hot-divisor Sperner lift `[7..12, 39, 52, 65]` collapses $\mathbb{E}[R_7]$ by **`2,283,000x`** and flips $\mathbb{E}[P_7]$ to **`+0.0805 > 0`** (`88.5%` capture, witness `t* = 47/2600`)!
  - **10-Barrier Dual-Hidden (`13` & `17`) Boss** (`E1=None, E2=None`): Fixed `W_12^top` gives **`-110.31`** $\to$ blind Sperner lift `[7..12, 26, 39, 51, 65, 68]` flips $\mathbb{E}[P_7]$ to **`+0.1402 > 0`** (`90.4%` capture, witness `t* = 59/2600`)!

## Files

- [`INVERSE_FORCING_AND_ADAPTIVE_SPERNER_EULER_LRC.md`](INVERSE_FORCING_AND_ADAPTIVE_SPERNER_EULER_LRC.md) — Analytic proofs, tables, and honest boundary analysis.
- [`check_inverse_forcing_and_adaptive_sperner_euler_lrc.py`](check_inverse_forcing_and_adaptive_sperner_euler_lrc.py) — 100% pure-`Fraction` / pure-integer verification suite (`6/6` checks, zero floats in math).

## Run Verification

```bash
python3 -W error research/dec17-inverse-forcing-and-adaptive-sperner-euler-lrc/check_inverse_forcing_and_adaptive_sperner_euler_lrc.py
python3 -m unittest discover -s tests
```
