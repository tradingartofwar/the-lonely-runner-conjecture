# PR #112: Coherent Parseval–Bernoulli Linear $\Theta(n)$ Upgrade, Spanning-Path Forest-Component Sieve, and Exact Universal Lucas-Mod-5 Fibonacci-Chain Theorem

## Contents

- [`COHERENT_PARSEVAL_LINEAR_PATH_FOREST_SIEVE_AND_LUCAS_FIBONACCI_LRC.md`](COHERENT_PARSEVAL_LINEAR_PATH_FOREST_SIEVE_AND_LUCAS_FIBONACCI_LRC.md): Full self-contained statements, proofs (`HYPOTHESIS`), verified tables (`REPRODUCED`), and post-PR #112 open frontier & audit roadmap (`OPEN QUESTION`).
- [`check_coherent_parseval_linear_path_forest_sieve_and_lucas_fibonacci_lrc.py`](check_coherent_parseval_linear_path_forest_sieve_and_lucas_fibonacci_lrc.py): Zero-float-trust pure-`int`/`Fraction` verifier covering all 6 checks (`0.54s`).

## Reproduce

```bash
python3 -W error research/dec18-coherent-parseval-linear-path-forest-sieve-and-lucas-fibonacci-lrc/check_coherent_parseval_linear_path_forest_sieve_and_lucas_fibonacci_lrc.py
python3 -m unittest discover -s tests
```

## Highlights

1. **Theorem 1 & Cors 1A–1B (Coherent Parseval–Bernoulli Linear $\Theta(n)$ Upgrade):** Exact 1-line $L^2$ projected covariance identity (`140/140` exact matches vs. direct integration across $g = 2 \dots 6$), $q_0$-zero-error fusion, strictly negative destructive-interference off-diagonals, and exact universal linear fraction $x^*(g, \mu_S) = \frac{2+K-\sqrt{K^2+4K}}{4}$ ($19.1\%$ golden-ratio limit at $g = 2, \mu_S = 1/3$, upgrading PR #109 Cor 1A from $\Theta(\sqrt{n})$ to linear $\Theta(n)$ at $\max A = 10^{1000}$!).
2. **Theorem 2 & Cor 2A (Spanning-Path Forest-Component Sieve $\mathcal{H}_{3/5}^{(T)}$):** Proves $C_T(t) \le \alpha(T)$ is uniquely minimized over all trees by a spanning path ($\alpha(P_n) = \lceil n/2 \rceil$), eliminating hub-shattering (`max = 4` vs. `9` for MaxGCD hub), breaking the 1-tree wall on all-prime $V_{p8}$, and hitting literal zero slack at $P_5$.
3. **Theorem 3 & Cor 3A (Exact Universal Lucas-Mod-5 Fibonacci-Chain Theorem):** Closes PR #106 Open Question #1 for Fibonacci chains via $t^* = \frac{\sqrt{5}}{5(v_2 + \varphi^{-1} v_1)}$ ($\min_{j \ge 2}\|v_j t^*\|_{\mathbb{T}} \ge 1 - \frac{2}{\sqrt{5}} > 0.10557$ for all $0 < v_1 < v_2$), verified via 100% pure-`Fraction` rationalized convergents on ALL-$10^{50}$ chains of length $n = 30$.
