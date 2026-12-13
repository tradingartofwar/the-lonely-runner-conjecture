# A five-line leave-one-out wave engine for short Lonely Runner relations

**Date:** December 13, 2026  
**Status:** Proof candidates for independent mathematical review; all finite rational/integer certificates **REPRODUCED** / **OBSERVED**. Literature comparison dated December 13, 2026; no novelty claim or general LRC proof is implied.  
**Context:** Direct continuation of [LR7's rank-induction note](../../experiments/2026-12-01/gap-shapes/red-hand/four-to-many/GENERAL_PROOF_ATTEMPT.md) and Vance's empty-space wave intuition, compared against Beck–Everett (`arXiv:2609.06259v3`, November 24, 2026), Yi–Gill–Bu (`arXiv:2610.40694v2`, October 2026), and Malikiosis–Santos–Schymura (`arXiv:2411.06903v2`, *Forum of Mathematics, Sigma* 2025).

Run from the repository root (Python 3.10+, standard library only):

```bash
python3 research/dec13-empty-space-relations/check_leave_one_out_relations.py
```

---

## 1. Motivation: breaking the $(2L+1)^k$ curse of dimensionality

In `GENERAL_PROOF_ATTEMPT.md`, a clock of $N$ total runners ($k = N - 1$ nonzero real relative speeds $d_1, \dots, d_k$) with no strict opening at $1/N$ is forced to satisfy at least $j = \max(\lfloor k/2 \rfloor, s)$ linearly independent short integer relations $m \cdot d = 0$ with $|m_i| \le L$. There, averaging the product $F(x) = \prod_{i=1}^k \cos^{2L}(\pi(x_i - y_i))$ paid a factor $(2L+1)^{-k}$ in its lower bound while gaining $\cos^{2L}(\pi\delta)$ from only a single failing coordinate, forcing $L = N^6$ (so at $N = 15$, $L = 11{,}390{,}625$; at $N = 100$, $L = 10^{12}$).

Here we eliminate the $(2L+1)^k$ curse completely by comparing the full product $W(x) = \prod_{i=1}^k J(x_i - y_i)$ directly against its **$k$ leave-one-out products** $W_{\setminus \ell}(x) = \prod_{i \ne \ell} J(x_i - y_i)$. When $J \ge 0$ has nonnegative Fourier coefficients normalized to $\widehat{J}(0) = 1$, every surviving frequency of $W_{\setminus \ell}$ appears inside $W$ with the **identical** nonnegative weight, yielding $\mathbb{E}_t[W_{\setminus \ell}(td)] \le \mathbb{E}_t[W(td)]$ with zero exponential loss in $k$.

Combining this five-line engine with:
1. $J_1(u) = 1 + \cos(2\pi u) = 2\cos^2(\pi u)$ at $y = (1/2, \dots, 1/2)$ yields a four-line proof that for **every $N \ge 19$**, any real clock with no strict opening ($H(d) \le 1/N$) must satisfy a nonzero **odd-sum relation with coefficients strictly in $\{-1, 0, +1\}$** (and in $\{-2, \dots, 2\}$ for all $N \ge 6$) — and conversely, any clock without such a relation achieves loneliness strictly above $\frac{1}{\pi}\arcsin(1/\sqrt{2(N-1)})$.
2. The **$r$-fold Fejér kernel** $J_{m, r}(u) = K_m(u)^r / \widehat{K_m^r}(0)$ (degree $M = r m$) yields a **rank-by-rank hierarchy** of forced relations and slashes the full-rank bound from $L = N^6$ down to **$M = O(N^2 \log N)$** — a $14{,}418\times$ reduction at $N = 15$ (`790` vs. `11,390,625`) and a $15{,}802{,}781\times$ reduction at $N = 100$ (`63,280` vs. `10^12`).

---

## 2. Theorem 1 — The Leave-One-Out Kernel Engine

Let $N \ge 3$, $k = N - 1$, and let $d = (d_1, \dots, d_k) \in (\mathbb{R} \setminus \{0\})^k$ be arbitrary nonzero real relative speeds (not necessarily integral or distinct in magnitude). Define the ergodic time average $\mathbb{E}_t[f(t)] = \lim_{T \to \infty} \frac{1}{T} \int_0^T f(t)\,dt$.

### Statement

Let $J(u) = \sum_{|n| \le M} c_n e^{2\pi i n u}$ be a trigonometric polynomial of degree $M \ge 1$ satisfying:

1. $J(u) \ge 0$ for all $u \in \mathbb{R}$;
2. $c_n \ge 0$ for all $|n| \le M$, with $c_0 = 1$.

For any $\delta \in (0, 1/2)$, set $\eta(J, \delta) := \sup_{\|u\| \ge \delta} J(u)$. Suppose there exists a target point $y = (y_1, \dots, y_k) \in \mathbb{R}^k$ such that:

- $\min_{1 \le i \le k} \|y_i\| \ge \frac{1}{N} + \delta$,
- $k \cdot \eta(J, \delta) < 1$, and
- every integer relation $m \in [-M, M]^k$ with $m \cdot d = 0$ satisfies $m \cdot y \in \mathbb{Z}$.

Then there exists a positive real time $t > 0$ with **strict** clearance $\min_{1 \le i \le k} \|t d_i\| > \frac{1}{N}$.

### Proof

Suppose for contradiction that $\min_{1 \le i \le k} \|t d_i\| \le \frac{1}{N}$ for all $t \in \mathbb{R}$ (note $\|{-t d_i}\| = \|t d_i\|$ and $\|0\| = 0$, so ruling out $t > 0$ rules out all $t \in \mathbb{R}$). Define

$$W(x) = \prod_{i=1}^k J(x_i - y_i), \qquad W_{\setminus \ell}(x) = \prod_{i \ne \ell} J(x_i - y_i) \quad (1 \le \ell \le k).$$

At any $t \in \mathbb{R}$, pick an index $\ell = \ell(t)$ with $\|t d_\ell\| \le 1/N$. By the triangle inequality on $\mathbb{R}/\mathbb{Z}$, $\|t d_\ell - y_\ell\| \ge \|y_\ell\| - \|t d_\ell\| \ge \delta$, so $J(t d_\ell - y_\ell) \le \eta(J, \delta)$. Since every $W_{\setminus j} \ge 0$,

$$W(t d) = J(t d_\ell - y_\ell) W_{\setminus \ell}(t d) \;\le\; \eta(J, \delta) \sum_{j=1}^k W_{\setminus j}(t d) \qquad \forall\, t \in \mathbb{R}.$$

Expanding $W(td)$ as a finite sum of exponentials and applying $\mathbb{E}_t[e^{2\pi i \omega t}] = \mathbf{1}_{\omega = 0}$,

$$\mathbb{E}_t[W(t d)] = \sum_{\substack{m \in [-M, M]^k \\ m \cdot d = 0}} \left(\prod_{i=1}^k c_{m_i}\right) e^{-2\pi i m \cdot y} = \sum_{\substack{m \in [-M, M]^k \\ m \cdot d = 0}} \prod_{i=1}^k c_{m_i} \;\ge\; c_0^k = 1,$$

because every surviving $m$ satisfies $m \cdot y \in \mathbb{Z}$ (so $e^{-2\pi i m \cdot y} = 1$) and every $c_n \ge 0$. For each $j \in \{1, \dots, k\}$, the frequencies of $W_{\setminus j}(x)$ are precisely $\{m \in [-M, M]^k : m_j = 0\}$, and since $c_0 = 1$, their coefficients coincide with $\prod_{i=1}^k c_{m_i}$. Because this index set is a subset of the nonnegative sum for $\mathbb{E}_t[W(td)]$,

$$\mathbb{E}_t[W_{\setminus j}(t d)] \;\le\; \mathbb{E}_t[W(t d)] \qquad (1 \le j \le k).$$

Averaging the pointwise inequality over $t$ gives

$$\mathbb{E}_t[W(t d)] \;\le\; \eta(J, \delta) \sum_{j=1}^k \mathbb{E}_t[W_{\setminus j}(t d)] \;\le\; k \cdot \eta(J, \delta)\, \mathbb{E}_t[W(t d)].$$

Dividing by $\mathbb{E}_t[W(td)] \ge 1$ yields $1 \le k \cdot \eta(J, \delta) < 1$, a contradiction. $\square$

*(Remark on shifted starts: if runners have arbitrary initial phases $s \in \mathbb{R}^k$, replacing $y$ by $y - s$ in the phase alignment hypothesis shows that if there is **no** nonzero relation of any parity in $[-M, M]^k$, then $m = 0$ is the only surviving term and a strict shifted opening is guaranteed for every $s \in \mathbb{R}^k$.)*

---

## 3. Theorem 2 — Forced $\{-1, 0, +1\}$ odd-sum relations ($N \ge 19$)

Take $y = (1/2, \dots, 1/2)$, so $\min_i \|y_i\| = 1/2$ and $m \cdot y \in \mathbb{Z}$ if and only if $\sum_{i=1}^k m_i$ is **even**. Apply Theorem 1 with the normalized cosine-power kernel of degree $r$:

$$J_r(u) = \frac{4^r}{\binom{2r}{r}} \cos^{2r}(\pi u) = \sum_{|n| \le r} \frac{\binom{2r}{r-n}}{\binom{2r}{r}} e^{2\pi i n u}.$$

Clearly $J_r(u) \ge 0$, all Fourier coefficients are positive, and $c_0 = 1$. At target clearance $\lambda \in (0, 1/2)$, $\delta = \frac{1}{2} - \lambda$, so

$$\eta(J_r, \delta) = \frac{4^r}{\binom{2r}{r}} \sin^{2r}(\pi \lambda).$$

### Corollary 2.1 (Sharp odd-sum coefficient bounds for all $N \ge 4$)

For any nonzero real relative speeds $d_1, \dots, d_{N-1}$, if there is no strict opening at $1/N$, then there exists a nonzero integer relation $m \cdot d = 0$ with **odd** sum $\sum_{i=1}^{N-1} m_i$ and:

- **$\|m\|_\infty = 1$** (all $m_i \in \{-1, 0, +1\}$, i.e., two disjoint subsets of opposite parity with equal speed sums) for **every $N \ge 19$** (taking $r = 1$: $2(N-1)\sin^2(\pi/N) < 1$ for $N = 19$, and $2(N-1)\sin^2(\pi/N) < 2\pi^2/N < 1$ for all $N \ge 20$; sharp at $N = 18$ where $2 \cdot 17 \sin^2(\pi/18) > 1.025$);
- **$\|m\|_\infty \le 2$** for **every $N \ge 6$** (taking $r = 2$: $\frac{8}{3} \cdot 5 \sin^4(\pi/6) = 5/6 < 1$ at $N = 6$, and $\frac{8}{3}\pi^4/N^3 < 1$ for all $N \ge 7$);
- **$\|m\|_\infty \le 3$** for $N = 5$ ($r = 3$, $\le 0.5279 < 1$) and **$\|m\|_\infty \le 4$** for $N = 4$ ($r = 4$, exact $24/35 < 1$).

### Corollary 2.2 (Super-linear loneliness without $\{-1, 0, +1\}$ odd-sum relations)

For every $N \ge 4$, if $d_1, \dots, d_{N-1} \in \mathbb{R} \setminus \{0\}$ admit **no** odd-sum relation with coefficients in $\{-1, 0, +1\}$, then choosing $\lambda$ with $2(N-1)\sin^2(\pi \lambda) < 1$ gives

$$\sup_{t > 0} \min_{1 \le i \le N-1} \|t d_i\| \;\ge\; \frac{1}{\pi} \arcsin\!\left(\frac{1}{\sqrt{2(N-1)}}\right) \;>\; \frac{1}{\pi \sqrt{2(N-1)}}.$$

At $N = 100$ this exceeds $2.26 \times (1/N)$; at $N = 1000$ it exceeds $7.12 \times (1/N)$.

---

## 4. Theorem 3 — Rank-by-rank hierarchy and $O(N^2 \log N)$ full-rank collapse

For arbitrary $\delta \in (0, 1/2)$, define the normalized **$r$-fold Fejér kernel** of degree $M = r m$:

$$K_m(u) = \frac{1}{m+1}\left(\frac{\sin(\pi(m+1)u)}{\sin(\pi u)}\right)^2 = \sum_{|n| \le m}\left(1 - \frac{|n|}{m+1}\right) e^{2\pi i n u}, \qquad J_{m, r}(u) = \frac{K_m(u)^r}{c_0(m, r)},$$

where $c_0(m, r) = \int_0^1 K_m(u)^r\,du > 0$. Because the $r$-fold convolution of nonnegative Fourier coefficients is nonnegative, $J_{m, r}$ satisfies the hypotheses of Theorem 1 with degree $M = r m$.

### Elementary closed-form tail bound

1. **Lower bound on $c_0(m, r)$:** For $|u| \le \frac{1}{2(m+1)}$, $\sin(\pi u) \le \pi u$ and $\frac{\sin(\pi(m+1)u)}{\pi(m+1)u} \ge \frac{2}{\pi}$, so $K_m(u) \ge \frac{4}{\pi^2}(m+1)$ on an interval of length $\frac{1}{m+1}$. Hence $c_0(m, r) \ge \left(\frac{4}{\pi^2}\right)^r (m+1)^{r-1}$. *(For sharper finite-$N$ constants, integrating over $[-1/(m+1), 1/(m+1)]$ yields $c_0(m, r) \ge (m+1)^{r-1} I_r$, where $I_r = \int_{-1}^{1} (\frac{\sin(\pi x)}{\pi x})^{2r}\,dx$.)*
2. **Upper bound for $\|u\| \ge \delta$:** Since $\sin(\pi \|u\|) \ge 2\delta$, $K_m(u)^r \le \big(4(m+1)\delta^2\big)^{-r}$.
3. **Ratio:**
   $$\eta(J_{m, r}, \delta) \;\le\; \frac{m + 1}{\left(\frac{16}{\pi^2}(m+1)^2 \delta^2\right)^r}.$$
4. **Parameter choice:** Set $m + 1 = \lceil \pi / (2\delta) \rceil$, so $\frac{16}{\pi^2}(m+1)^2\delta^2 \ge 4$, and choose $r = \lfloor \log_4(k(m+1)) \rfloor + 1$, giving $k \cdot \eta(J_{m,r}, \delta) \le k(m+1)/4^r < 1$. Thus

$$M(N, \delta) \;=\; r m \;\le\; \left(\left\lfloor \log_4\!\left(k\left\lceil \frac{\pi}{2\delta} \right\rceil\right) \right\rfloor + 1\right)\left\lceil \frac{\pi}{2\delta} \right\rceil \;=\; O\!\left(\frac{\log(N/\delta)}{\delta}\right).$$

### Combining with rank induction (`GENERAL_PROOF_ATTEMPT.md` Sections 1 & 4)

Let $\mathcal{R}_M = \{m \in [-M, M]^k : m \cdot d = 0\}$ and $U = (\operatorname{span}_{\mathbb{R}} \mathcal{R}_M)^\perp$.
- By the pivot-grouping construction in `GENERAL_PROOF_ATTEMPT.md` Section 1, if $\operatorname{rank}(\mathcal{R}_M) \le s < \lfloor k/2 \rfloor$, there exists $y \in U$ with $\min_i \|y_i\| \ge \frac{1}{2(s+1)}$, giving $\delta_s = \frac{1}{2(s+1)} - \frac{1}{N} > 0$.
- By Yi–Gill–Bu (`arXiv:2610.40694v2`, Lemma 11.2, cited in `GENERAL_PROOF_ATTEMPT.md` Section 4), if LRC holds for up to $s_0$ moving speeds ($s_0 < k$) and $\operatorname{rank}(\mathcal{R}_M) < s_0$, there exists $y \in U$ with $\min_i \|y_i\| \ge \frac{1}{s_0 + 1} \ge \frac{1}{k}$, giving $\delta = \frac{1}{k} - \frac{1}{N} = \frac{1}{N(N-1)}$.

Applying Theorem 1 immediately yields:

1. **Rank-by-rank forced relation hierarchy:** If $d$ has no strict opening at $1/N$, then for **every** $s < \lfloor k/2 \rfloor$, $d$ satisfies at least $s + 1$ linearly independent integer relations with $\|m\|_\infty \le M(N, \delta_s) = O(\delta_s^{-1}\log(N/\delta_s))$.
2. **Full inductive rank bound ($O(N^2 \log N)$ vs. $N^6$):** At $\delta = \frac{1}{N(N-1)}$, $d$ satisfies at least $\max(\lfloor k/2 \rfloor, s_0)$ linearly independent integer relations with $\|m\|_\infty \le M_{\mathrm{full}}(N) = O(N^2 \log N)$. In particular, any **least counterexample** at $N$ runners has $N - 2$ linearly independent integer relations with $\|m\|_\infty \le M_{\mathrm{full}}(N)$, pinning its primitive direction via $(N-2) \times (N-2)$ minors of size at most $(\sqrt{N-2}\, M_{\mathrm{full}}(N))^{N-2} = (c\, N^{2.5}\log N)^{N-2}$ (Hadamard's inequality).
3. **All-Red Newcomer improvement (`GENERAL_PROOF_ATTEMPT.md` Section 3):** Replacing $L = N^6$ by $M_{\mathrm{full}}(N) = O(N^2 \log N)$ lowers the required core affine-relation threshold $B = (h+1)!(k L)^{h+1}$ from $N^{7(h+1)}$ scale to $(N^3 \log N)^{h+1}$ scale.

### Certified exact bounds (`check_leave_one_out_relations.py`)

All values below are certified using pure-integer outward-rounded Machin/Taylor $\sin$ enclosures and rigorous lower Riemann bounds on $I_r$:

| $N$ | Forced rank condition | Certified $\|m\|_\infty \le$ | Parameters $(m, r)$ | Comparison vs. `GENERAL_PROOF_ATTEMPT.md` ($N^6$) |
| ---: | --- | ---: | :---: | --- |
| $8$ | Rank $\ge 1$ (odd-sum) | **$2$** | $(1, 2)$ | — |
| $8$ | Rank $\ge 2$ ($\delta_1 = 1/8$) | **$14$** | $(7, 2)$ | — |
| $8$ | Full inductive ($\delta = 1/56$) | **$159$** | $(53, 3)$ | $1{,}648\times$ smaller than $8^6 = 262{,}144$ |
| $15$ | Rank $\ge 1$ (odd-sum) | **$2$** | $(1, 2)$ | — |
| $15$ | Rank $\ge 2$ ($\delta_1 = 11/60$) | **$9$** | $(3, 3)$ | — |
| $15$ | Rank $\ge 3$ ($\delta_2 = 1/10$) | **$21$** | $(7, 3)$ | — |
| $15$ | Rank $\ge 4$ ($\delta_3 = 7/120$) | **$42$** | $(14, 3)$ | — |
| $15$ | Full inductive ($\delta = 1/210$) | **$790$** | $(158, 5)$ | **$14{,}418\times$ smaller** than $15^6 = 11{,}390{,}625$ |
| $100$ | Rank $\ge 1$ (odd-sum) | **$1$** | $(1, 1)$ | All coefficients in $\{-1, 0, +1\}$ |
| $100$ | Rank $\ge 2$ ($\delta_1 = 6/25$) | **$10$** | $(2, 5)$ | — |
| $100$ | Rank $\ge 3$ ($\delta_2 = 47/300$) | **$18$** | $(6, 3)$ | — |
| $100$ | Rank $\ge 24$ ($\delta_{23} = 13/1200$) | **$395$** | $(79, 5)$ | — |
| $100$ | Full inductive ($\delta = 1/9900$) | **$63{,}280$** | $(7910, 8)$ | **$15{,}802{,}781\times$ smaller** than $100^6 = 10^{12}$ |

---

## 5. Literature comparison and open boundary (checked December 13, 2026)

- **Beck & Everett (`arXiv:2609.06259v3`, November 24, 2026):** Proved via a smooth compactly-supported window centered at $(1/2,\dots,1/2)$ and zonotopal flatness that any counterexample or tight instance has a single odd-sum ("harmful") relation with $\|m\|_1 \le \min(2k+3,\, \frac{k+1}{k-1}\operatorname{flt}(k))$. Our Theorem 2 is complementary in norm and much simpler in proof: in four lines it bounds $\|m\|_\infty = 1$ (for $N \ge 19$) and gives the super-linear loneliness bonus $H > \frac{1}{\pi\sqrt{2(N-1)}}$ in its absence, while Theorem 3 extends from rank $1$ to the full rank hierarchy up to $N - 2$ independent relations.
- **Malikiosis, Santos & Schymura (`arXiv:2411.06903v2`, FMS 2025):** Proved the sharper zonotopal finite-checking speed bound $\binom{k+1}{2}^{k-1} \le k^{2k}$ (compared to our elementary Fourier minor bound $(c\, N^{2.5}\log N)^{N-2}$, which is within a $N^{0.5}\log N$ base factor while using only 5 lines of elementary harmonic analysis and zero geometry of numbers).
- **Remaining gap (`OPEN`):** Like Beck–Everett and `GENERAL_PROOF_ATTEMPT.md`, Theorems 1–3 force **strict** openings ($> 1/N$) and therefore cannot rule out tight clocks ($H = 1/N$) that already possess $N-2$ short relations (such as $\{1, \dots, N-1\}$). Distinguishing **exact boundary contact ($H = 1/N$)** from **complete failure ($H < 1/N$)** inside the high-rank short-relation regime remains the central open obstacle to the general conjecture.
