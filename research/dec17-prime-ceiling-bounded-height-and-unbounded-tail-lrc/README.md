# Prime-Ceiling Bounded-Height Theorem & Universal Unbounded-Tail Semi-Bounded LRC

This directory contains an elementary, zero-compactness, exact-arithmetic study establishing:
1. **Theorem 1 (Prime-Ceiling Bounded-Height Theorem):** For every integer $n \ge 5$ (and $n \in \{1,2,3\}$) with largest prime $p = 2n + 1 - 2g \le 2n + 1$, every $n$-element set $V \subset \{1, \dots, p - 1\}$ (and $\{1, \dots, 2n\}$ when $g = 0$) satisfies full LRC at an explicit closed-form rational witness using a single shifted residue $a_r \equiv -p^{-1} \pmod r$ and Hole-to-Double Pairing mod $p$.
2. **Corollary 1 (Effective All-$n$ Constants, Zero $n_0$):** Unconditional full LRC for $\max V \le \lfloor \frac{22}{13} n \rfloor$ ($\approx 1.6923 n$) for **every $n \ge 1$**, rising to $1.80 n$ ($n \ge 18$), $1.90 n$ ($n \ge 74$), $1.95 n$ ($n \ge 270$), $1.99 n$ ($n \ge 2811$), $1.999 n$ ($n \ge 78{,}003$), and $2n - O(n^{0.525})$ asymptotically.
3. **Theorems 2A–2B (Universal Semi-Bounded + Unbounded-Tail LRC):** Every arbitrary core $V_{\mathrm{core}} \subset \{1, \dots, p - 1\}$ of size $n - k$ ($k \ge 1$) admits a safe interval $|I| \ge \frac{1}{p(p-1)(n+1)}$, certifying positive lonely measure $g(V; \frac{1}{n+1}) > 0$ and full LRC when paired with up to **$49\%$ arbitrary unbounded tail speeds** (verified up to $10^{50} + 7$).

## Files

- `PRIME_CEILING_BOUNDED_HEIGHT_AND_UNBOUNDED_TAIL_LRC.md` — full statements, proofs (`HYPOTHESIS`), literature context (`LITERATURE`), and exact boundary analysis (`OPEN QUESTION`).
- `check_prime_ceiling_bounded_height_and_unbounded_tail_lrc.py` — 100% pure `int`/`Fraction` verifier (`6/6` checks, `1,188,616` exhaustive composite-$(2n+1)$ subsets + `70` $n=4$ closure + prime sieve $n \le 200{,}000$ + `10^50` tail benchmarks).

## Reproduce

```bash
python3 -W error research/dec17-prime-ceiling-bounded-height-and-unbounded-tail-lrc/check_prime_ceiling_bounded_height_and_unbounded_tail_lrc.py
python3 -m unittest discover -s tests
```
