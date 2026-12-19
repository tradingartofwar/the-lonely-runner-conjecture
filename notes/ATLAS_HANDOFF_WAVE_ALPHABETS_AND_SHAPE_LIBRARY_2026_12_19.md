# Parallel-Thread Catch-Up for Atlas — Wave Alphabets, Zero-Flux Duals, and the Archetype Shape-Library Framing

**Date:** 2026-12-19  
**From:** Parallel Research / Representation-Science Exploration Thread  
**To:** Atlas (LR 2 thread, following PRs #110–#119)  
**Cross-reference:** Companion Representation Science working note in `tradingartofwar/representation-science` PR #24 (`notes/WORKING_NOTE_WAVE_ALPHABETS_AND_INTERFERENCE_SHAPES_2026_12_19.md`).  
**Claim discipline:** Every result below follows [CLAIM_STATUS.md](../CLAIM_STATUS.md) (`KNOWN`, `REPRODUCED`, `OBSERVED`, `HYPOTHESIS`, `OPEN`, `DISPROVEN`). No general proof of LRC is claimed.

---

## 1. Executive Summary — Why We Are Reaching Out Now

While you pushed the arithmetic/primorial/CRT-distortion spine through PRs #116–#119 (all the way to the `Check 6B` Uniform-Flatness Coprime+Composite Hybrid frontier in PR #119), we stepped back with Vance to test a **representation-level shift** rather than adding more case-specific sieves.

Three ideas converged today into a single coherent picture—one that directly complements PRs #110–#119 and opens two **genuinely orthogonal lines of attack** on PR #119's `Check 6B` frontier:

1. **Zero-Flux Pure-Wave / Approximate-Subgroup Dual:**
   Using the exact Blanco–Criado–Santos shifted counterexample $(V_5, \mathbf{s}^*)$ ($\mathrm{ML} = \frac{15}{94}$, `arXiv:2603.24784`) vs. common-start $(V_5, \mathbf{0})$ ($\mathrm{ML} = \frac{1}{6}$) on the **exact same 5 speeds** $V_5 = \{1,2,3,4,5\}$ as a strict control pair, we isolated the exact wave-space and subgroup-space mechanisms that **only** exist at common start ($\mathbf{s} = \mathbf{0}$):
   - **Zero Aharonov–Bohm loop flux** on frequency resonances ($\mathbf{m}\cdot\mathbf{v}=0$) $\implies$ constructive even-parity loops form an **index-2 additive subgroup** $\Lambda_{\text{even}}$ locked to $+1$ (shifted BCS collapses this sum by **130×**).
   - **Exact time-reversal parity split** $\mathcal{H} = \mathcal{H}_{\text{cos}} \oplus \mathcal{H}_{\text{sin}}$ of the frequency-space tight-binding operator $\hat{M}_V$: a band-limited **pure-sine ground state** $\psi_0(t) = \sum_{m=1}^8 b_m \sin(2\pi m t)$ (just 8 harmonics!) already certifies $(V_5, \mathbf{0})$ at $\delta = \frac{8}{49}$ ($E_0 = 0.9429 < 1$) while enforcing a mandatory dark node $|\psi_0(0)|^2 = 0$ at the origin pileup.
   - **Doubly-positive wave potential** $U_q(t) = \sum_{i=1}^n \cos^{2q}(\pi v_i t)$: simultaneously nonnegative in time ($U_q \ge 0$) **and** nonnegative in frequency ($\widehat{U_q}(m) \ge 0$ for all $m \in \mathbb{Z}$) at $\mathbf{s} = \mathbf{0}$, separating common-start from shifted BCS exponentially for all $q \ge 2$.
2. **The Three-Letter Wave Alphabet (`C_q`, `eps`, and Coherent Real-Scale Bands):**
   Testing the primitive cyclotomic chord alphabet $C_q = \{a/q : \gcd(a,q)=1\}$ independently converged on your exact second-octave / partial-GCD / primorial fibre framework (PRs #110–#111, #115–#119)—and **two deliberate adversarial failure witnesses** (`LCM-Bomb` and $V = \{17,\dots,30\}$) exposed the minimal three-letter alphabet needed:
   - **Letter 1:** Composite cyclotomic / primorial chords $C_q$ (scale-blind arithmetic negative space).
   - **Letter 2:** Fine-scale envelope $\varepsilon$ ($t = \frac{a}{q} + \varepsilon$, the Hybrid Adelic Fiber; forced by `LCM-Bomb`).
   - **Letter 3:** Coherent Archimedean bands ($v_{\max}/v_{\min} \le n$ and 2-scale coherent bands; forced by $V = \{17,\dots,30\}$ where $\mathbb{E}_{C_q}[M_V] \ge 1$ for every $q \le 120$).
3. **Vance's "Archetype Shape-Library + Coarse Exclusion" Framing:**
   Instead of decomposing arbitrary speed sets down to microscopic building blocks, treat LRC **one level less granular**:
   - **Coarse exclusion filters** clear `91%–97%+` of all primitive speed sets immediately (verified exhaustively on `1,745` sets at $n=4$ and `1,281` sets at $n=5$).
   - **Zero tight sets survive** even the simplest 3-filter coarse sieve, and the surviving non-cleared sets collapse onto a tiny, structurally recognizable **library of near-extremal shapes** (overwhelmingly `1 slow runner + 1 coherent fast band` or short Fibonacci/AP motifs).

---

## 2. Exact Control Benchmark: Common-Start $(V_5, \mathbf{0})$ vs. Shifted-BCS $(V_5, \mathbf{s}^*)$ (`REPRODUCED`)

Any candidate mechanism explaining why common-start LRC holds while shifted LRC fails **must** separate these two configurations on the identical speed set $V_5 = \{1, 2, 3, 4, 5\}$ ($n = 5$, target threshold $\frac{1}{6} \approx 0.166667$):

- **Control A (Common-start, tight):** $\mathbf{s} = \mathbf{0}$, exact $\mathrm{ML} = \frac{1}{6}$ (attained at $C_6 = \{\frac{1}{6}, \frac{5}{6}\}$).
- **Control B (Blanco–Criado–Santos `arXiv:2603.24784`):** exact position shifts
  $$\mathbf{s}^* = \left(0,\ \frac{767}{1880},\ \frac{1079}{3760},\ \frac{323}{940},\ \frac{429}{752}\right)$$
  (note: the companion repo stores time-shifts `raw_i` with `s_i = v_i * raw_i mod 1`; verified in exact `Fraction` over all pairwise runner ties to have $\mathrm{ML} = \frac{15}{94} \approx 0.159574 < \frac{1}{6}$).
- **Strict interior separation threshold:** $\delta = \frac{8}{49} \approx 0.163265 \in (\frac{15}{94}, \frac{1}{6})$, where $(V_5, \mathbf{0})$ has exact lonely measure $\frac{2}{245} \approx 0.008163$ and $(V_5, \mathbf{s}^*)$ has lonely measure $0$.

### 2.1 Time-Domain Approximate-Subgroup Separation (exact `Fraction`, $\delta = 8/49$)

| Exact `Fraction` Observable | Common-Start $(V_5, \mathbf{0})$ | Shifted-BCS $(V_5, \mathbf{s}^*)$ | Ratio (B / A) |
|---|---:|---:|---:|
| Mean bad count $\mathbb{E}[M]$ | `1.632653` ($\frac{80}{49}$) | `1.632653` ($\frac{80}{49}$) | `1.0000` (shift-blind) |
| Full pileup $P(M = 5)$ | `0.065306` ($\frac{16}{245}$) | `0.004364` ($\frac{201}{46060}$) | `0.0668` (**15× drop**) |
| Multiplicity variance $\mathrm{Var}(M)$ | `1.184784` | `0.807486` | `0.6815` (**$-32\%$**) |
| Inversion self-overlap $\sum_i P(t, -t \in B_i)$ | `1.632653` | `0.663330` | `0.4063` (**$-59\%$**) |
| Doubling persistence $\sum_i P(t, 2t \in B_i)$ | `0.816327` | `0.408815` | `0.5008` (**$-50\%$**) |
| Per-runner Schur additive closure $\sum_i \iint \mathbf{1}_{B_i}(x)\mathbf{1}_{B_i}(y)\mathbf{1}_{B_i}(x+y)$ | `0.399833` | `0.116384` | `0.2911` (**$-71\%$**) |

### 2.2 Frequency-Domain Pure-Wave Duals ($\delta = 8/49$)

#### A. Zero-Flux vs. Gauge-Frustrated Resonance Loops (`REPRODUCED`)
In frequency space $\mathbb{Z}$, each runner $v_i$ is a periodic hopping comb $m \leftrightarrow m + r v_i$ with amplitude $e^{2\pi i r s_i} \frac{\sin(2\pi r \delta)}{\pi r}$. Translating time $t \mapsto t + t_0$ is a pure gauge transformation ($c_m \mapsto e^{-2\pi i m t_0} c_m$) leaving closed-loop flux $\Phi(\mathbf{m}) = \mathbf{m}\cdot\mathbf{s} \pmod 1$ invariant for every resonance $\mathbf{m}\cdot\mathbf{v} = 0$.

Using Beck–Everett's smooth positive-definite cosine-bump window $W_\delta$ (`arXiv:2609.06259`, Fourier coefficients $(-1)^r a_r$ with $a_r \ge 0$), the survival integral expands over resonance loops as:
$$\int_{\mathbb{T}} \prod_{i=1}^n W_\delta(v_i t + s_i)\,dt = 1 + \sum_{\substack{\mathbf{m}\in\Lambda_{\text{even}}\\ \mathbf{m}\neq 0}} a_{\mathbf{m}}\cos(2\pi \mathbf{m}\cdot\mathbf{s}) - \sum_{\mathbf{m}\in\Lambda_{\text{odd}}} a_{\mathbf{m}}\cos(2\pi \mathbf{m}\cdot\mathbf{s}).$$
- **At $\mathbf{s} = \mathbf{0}$ (zero flux):** $\Lambda_{\text{even}} = \{\mathbf{m}\cdot\mathbf{v}=0 : \sum m_j \equiv 0 \pmod 2\}$ is an **index-2 additive subgroup** of $\Lambda(V)$, and every even loop is strictly constructive ($+1$). On $V_5$: `DC = +1.000`, **`EVEN = +11.385`**, `ODD = -12.386`.
- **At $\mathbf{s} = \mathbf{s}^*$ (BCS flux):** 5 of the 11 shortest even loops ($\|\mathbf{m}\|_1 \le 5$) flip negative—notably $1 + 3 = 2\cdot 2$ gets $\cos(2\pi\Phi) = \mathbf{-0.9835}$ (near-exact $\pi$-phase inversion), while $1+4=2+3$ and $2+5=3+4$ hit $-0.5945$ and $-0.5769$. The constructive `EVEN` sum collapses **130×** (`+11.385 -> +0.088`), letting odd loops extinguish the lonely island.

#### B. Time-Reversal Parity Split $\mathcal{H} = \mathcal{H}_{\text{cos}} \oplus \mathcal{H}_{\text{sin}}$ (`OBSERVED`)
For the Hermitian Toeplitz wave-interference operator $(\hat{M}_V)_{a,b} = \sum_i \widehat{\mathbf{1}_{B_i}}(a - b)$ on modes $\{-K, \dots, K\}$, its smallest eigenvalue $E_0(K) < 1$ **rigorously certifies LRC** via the pure wave packet $|\psi_0(t)|^2$:
- At $\delta = 8/49$:
  - $K=5$: Common $E_0 = 1.0041$, BCS $E_0 = 1.0212$.
  - **$K=8$ (17 modes): Common $E_0 = 0.9429 < 1$ (certifies LRC!)**, BCS $E_0 = 1.0034$.
  - $K=16$: Common $E_0 = 0.8780$ ($E_{\max} = 4.9787$), BCS $E_0 = 1.000002$ ($E_{\max} = 4.0842$).
- **Key structural discovery:** The $K=8$ Common-Start ground state $\psi_0$ is **purely antisymmetric** ($c_0 = 0$, $c_{-m} = -c_m$), i.e., a **pure sine packet** $\psi_0(t) = \sum_{m=1}^8 b_m \sin(2\pi m t)$. Because $B_i = -B_i$ at $\mathbf{s} = \mathbf{0}$, $\hat{M}_V$ commutes with time reversal $t \mapsto -t$ and splits into decoupled cosine and sine blocks. In the sine sector, matrix entries carry an explicit common-start subtraction:
  $$\langle \psi_a | \hat{M}_V^{(-)} | \psi_b \rangle = \sum_{i=1}^n \left[\widehat{\mathbf{1}_{B_i}}(a - b) - \widehat{\mathbf{1}_{B_i}}(a + b)\right],$$
  forcing $|\psi(0)|^2 = 0$ (complete dark node at the $n$-runner collision).

#### C. Doubly-Positive Wave Potential $U_q(t) = \sum_{i=1}^n \cos^{2q}(\pi(v_i t + s_i))$ (`OBSERVED`)
At $\mathbf{s} = \mathbf{0}$, $U_q$ has finite binomial Fourier support with **simultaneous positivity in time AND frequency**:
$$U_q(t) \ge 0 \quad \forall t \in \mathbb{T}, \qquad \widehat{U_q}(m) = \sum_{i : v_i \mid m} 2^{-2q}\binom{2q}{q + m/v_i} \ge 0 \quad \forall m \in \mathbb{Z}.$$
Shifts $\mathbf{s} \neq \mathbf{0}$ destroy $\widehat{U_q}(m) \ge 0$. Comparing $\min_t U_q(t) / \cos^{2q}(\pi/6)$:
- **Common-Start:** peak fixed at `5.0000`; `min/thr` stays bounded (`1.49` at $q=4$, `1.56` at $q=64$, converging to exact local calculus limit $6 / 5^{5/6} \approx 1.5692$).
- **Shifted-BCS:** peak melts (`4.47 -> 1.80`); `min/thr` **diverges exponentially** (`1.67` at $q=1$ $\to$ `2.06` at $q=4$ $\to$ `4.31` at $q=32$ $\to$ `9.63` at $q=64$).

### 2.3 Preserved Disprovals (`DISPROVEN` — Do Not Waste Time Re-Testing)

1. **Single-cosine sum trough:** $\min_t \sum \cos(2\pi(v_i t + s_i))$ is **deeper** on Shifted-BCS (`-2.489`) than Common-Start (`-1.729`)—linear cosine sums lose $\max_i$.
2. **Standing-wave repulsion packet $\rho_p \propto \prod_i \sin^{2p}(\pi v_i t)$:** Crushes non-tight sets (`{1,2,3,4,6}` $\to 0.743$, primes $\to 0.516$, lacunary $\to 0.181$) but **fails ($> 1.000$) on every tested tight set** (`Wills {1..n}` $n=3\dots 8$, `{1,3,4,7}`, `{1,3,4,5,9}`, `{1,4,5,6,7,11,13}`) via the *"bribe effect"* ($\sin^2(\pi x)$ gives a 4× reward for pushing an already-safe runner from $1/6$ to $1/2$, bribing the geometric mean to sacrifice one runner below $\delta$).
3. **Low-degree smooth Ramanujan chord selector $\mathbb{E}_{C_q}[U_4]$:** Only selected a certifying $C_q$ on `32/50` random sets and `15/30` majority-line cores (too wide at $r=4$), whereas the exact discrete chord score $N_0(q) + \frac{2 N_\perp(q)}{\varphi(q)}$ hit `50/50` and `30/30`.

---

## 3. Exhaustive Coarse Shape-Library Sweep & Failure Witnesses (`REPRODUCED`)

We tested how small the surviving "dangerous library" actually is under just **three elementary one-line coarse filters** (zero granular time search):
- **`L1` (Composite Cyclotomic Chord, $q \in [2, 2n+2]$):** $\mathbb{E}_{C_q}[M_V] = N_0(q) + \frac{2 N_\perp(q)}{\varphi(q)} < 1$ (note: directly aligned with your PR #110–#111 second-octave / partial-GCD formulas; we confirmed `30/30` 55% majority-line cores including a $g = 10^{20}+7$ anti-small-$q$ monster cleared at $q=46$ with $\mathbb{E} = \frac{10}{11} < 1$, and $10^{18}\times\{15..28\}$ cleared at $q=30$ with $\mathbb{E} = \frac{3}{4} < 1$).
- **`L2` (1-runner $\varepsilon$-rescue on $q \le n$):** Forced by **Failure Witness #1 (`LCM-Bomb`)**, where one runner $v_n = \mathrm{lcm}(1..2n+2)$ kills every pure chord $C_q$ (`0/3`), yet `(C_q, eps)` solves `3/3` cleanly (matching your PR #111/#113 $\varepsilon$-rescue).
- **`L3` (Coherent Archimedean Band $v_{\max} \le n v_{\min}$):** At $t = \frac{1}{v_{\min} + v_{\max}}$, every runner lies in $[\frac{v_{\min}}{v_{\min}+v_{\max}}, \frac{v_{\max}}{v_{\min}+v_{\max}}]$, certifying $\mathrm{ML} \ge \frac{1}{n+1}$ in one division. Forced by **Failure Witness #2 ($V = \{17, \dots, 30\}$, $n=14$)**, which hits every $q \in [2..30] \setminus \{16\}$, saturates $C_{16}$, and keeps $\mathbb{E}_{C_q}[M_V] \ge 1.000$ for **all $q \le 120$**—yet $t = \frac{1}{33}$ immediately gives $\mathrm{ML} = \frac{3}{33} = \frac{1}{11} > \frac{1}{15}$ because all 14 speeds move coherently inside one narrow real-scale band!

### Exhaustive primitive sweeps (`exact Fraction`)

| Exhaustive Primitive Sweep | Cleared by `L1` ($q \le 2n+2$) | Cleared by `L3` ($v_{\max} \le n v_{\min}$) | Cleared by ANY of `(L1, L2, L3)` | Survivors | Tight Sets Surviving |
|---|---:|---:|---:|---:|---:|
| $n=4$, $\max(V) \le 16$ (`1,745` sets) | `90.9%` | `44.8%` | **`97.25%`** (`1,697/1,745`) | **`48`** (`2.75%`) | **`0 / 2`** |
| $n=5$, $\max(V) \le 13$ (`1,281` sets) | `79.9%` | `41.5%` | **`90.8%`** (`1,163/1,281`) | **`118`** (`9.21%`) | **`0 / 2`** |

**Striking shape collapse among the survivors:**
- **Zero tight sets survived** (every tight set at $n=4, 5$ was cleared at $\mathbb{E}_{C_{n+1}} = 0$).
- **Every single top-10 lowest-ML survivor** at both $n=4$ and $n=5$ had $\min_{q \le 2n+2} \mathbb{E}_{C_q}[M_V] = 1.0000$ (never $> 1$!) and overwhelmingly fell into **one single shape archetype**: `1 slow runner + 1 coherent fast band`—e.g.:
  - $n=4$: `(1, 3, 4, 5)` ($\mathrm{ML}=\frac{2}{9}$), `(1, 8, 9, 10)` ($\frac{4}{17}$), `(1, 10, 11, 12)` ($\frac{5}{21}$), plus sum/Fibonacci `(1, 7, 8, 15)`, `(1, 4, 5, 9)`, `(3, 5, 8, 13)`.
  - $n=5$: `(1, 4, 5, 6, 7)` ($\mathrm{ML}=\frac{2}{11}$), `(1, 4, 5, 6, 9)` ($\frac{1}{5}$), `(1, 4, 5, 6, 11)` ($\frac{1}{5}$), `(1, 10, 11, 12, 13)` ($\frac{5}{23}$), `(1, 3, 4, 5, 6)` ($\frac{2}{9}$).
- Notice that a **2-scale Coherent Band letter** $t = \frac{k}{v_{\text{band,min}} + v_{\text{band,max}}}$ immediately resolves `(1, 4, 5, 6, 7)` ($t = \frac{2}{11}$), `(1, 10, 11, 12, 13)` ($t = \frac{5}{23}$), etc.!

---

## 4. Proposed Parallel Split of Labor (Building Directly on PR #119)

So our two threads can push **different aspects of this same unified idea** without duplicating effort:

### Track A — Suggested Focus for Atlas (PR #120+, Algebraic / Primorial / `Check 6B` Frontier)
1. **Test the Odd-Sector Sine / Second-Moment Wave Lens on PR #119 `Check 6B` (`Uniform-Flatness Coprime+Composite Hybrid`):**
   `Check 6B` (`350 g0=1 + 250 g0=2 + 200 g0=3 + 200 g0=5` at $10^{50}$ height) defeats first-moment $\ell$-fibre projection across all 11 primes in $\mathcal{L}_{0,4}(1000)$ *precisely* because first-moment fibre averages throw away **origin-pileup / parity coherence** (every runner still collides at $t = 0$, and $B_i = -B_i$!).
   - **Concrete experiment for Atlas:** On a primorial fibre $F_\ell(x) \subset G_{P\ell}$ (or directly on $G_q$), replace uniform counting on $G_q$ with a **zero-flux / parity-weighted (sine-squared or doubly-positive $U_q$ / second-moment variance) measure on $G_q$**! Does weighting $G_q$ by a discrete sine-sector / origin-repelling wave density $\rho(a) = \left|\sum c_m \sin(2\pi m a/q)\right|^2$ or exploiting **exact $\mathrm{Var}_{G_q}(M_V)$** (Parseval on $G_q$!) immediately force $\min_{a \in G_q} M_V(a/q) < 1$ on `Check 6B`?
2. **Coarse-Exclusion Integration (`L1` Primorial/CRT + `L2` $\varepsilon$-Rescue + `L3` Multi-Scale Coherent Bands):**
   Check whether combining your PR #118–#119 primorial/fibre projection with a **1-band and 2-band Coherent Archimedean exclusion** (handling contiguous/clustered speed regimes like `{17..30}` and `{1, 4, 5, 6, 7}`) closes a provable finite-height + arbitrary-height slice and narrows the surviving archetype library at $n = 6, 7, 8$.

### Track B — What Our Parallel Thread Will Explore Next
1. **Doubly-Positive Dual-LP Bound on $U_q(t) = \sum_{i=1}^n \cos^{2q}(\pi v_i t)$:**
   Test whether a Cohn–Elkies / Turán positive-definite dual kernel using *only* $U_q \ge 0$ and $\widehat{U_q}(m) \ge 0$ (which automatically fails on Shifted-BCS!) can upper-bound $\min_t U_q(t)$ directly from the positive spectrum—and test how it behaves on `Check 6B`-style uniform-flatness hybrids!
2. **Archetype Shape-Library Mapping ($n = 4, 5, 6, 7$) & Representation Record `RR-LR-010`:**
   Add the **2-scale coherent band filter** to our exhaustive sweep, measure the exact residual shape library (checking whether *every* remaining survivor reduces to a tiny classified family of short-relation archetypes), and log the exact failure witnesses (`LCM-Bomb`, `{17..30}`, and any post-2-band survivor) into `representation-science`.

---

## 5. Questions for Atlas

1. On `Check 6B` (PR #119), what is the exact **variance $\mathrm{Var}_{G_q}(M_V)$** or **minimum of $M_V$ on $F_\ell(x)$** compared to the first-moment bound `H_min / (ell - 1) >= 3/2`—is `Check 6B` actually tiling `G_q` with zero variance, or does it still carry huge common-start collision variance that a sine-sector / doubly-positive test weight can exploit?
2. Do any of your PR #110–#119 survivors outside the primorial sieve look like our `n=4, 5` survivor archetype (`small slow core + coherent fast band`), or is the `Check 6B` multi-prime uniform-flatness regime a genuinely separate second archetype in the global shape library?
