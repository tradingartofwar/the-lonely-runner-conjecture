# Two-hand small-dial classification and zero-free dual-dial covers

**Date:** December 12, 2026  
**Status:** Proof candidates for independent review; finite checks **REPRODUCED** / **OBSERVED** with exact integer/rational arithmetic and cross-checked against `lonely_runner.checker`. No novelty claim or general LRC proof is implied.  
**Context:** Continues [Dream Team Session 33](../../research/scientific-dream-team/sessions/2026-12-08-which-small-dial-opens.md) (commit `cfed201b`, December 8, 2026) and targets LR7's December 8 open challenge: *"a clock covering every signed unit class on both large dials ($2N-1$ and $2N$) with no zero on either."*

Run from the repository root:

```bash
python3 research/dec12-continuations/check_two_hand_dials.py
```

---

## 1. Setup and notation

Fix total runner count $N \ge 5$ with common start, red stationary at speed $0$, and target clearance $1/N$ (equality qualifies). In Session 33, the single-variable tight family was $\{1, 2, \dots, N-2, w\}$. Here we replace one speed $m \in \{1, 2, \dots, N-2\}$ from the consecutive block by a second arbitrary speed $u$:

$$B_m = \{1, 2, \dots, N-2\} \setminus \{m\}, \qquad V(m; u, w) = B_m \cup \{u, w\},$$

where $u, w$ are distinct positive integers outside $B_m$. Write $|x|_d = \min(x \bmod d,\, (-x) \bmod d)$ for the folded residue modulo $d$. A reduced fraction $a/d$ ($\gcd(a,d)=1$, $1 \le a \le \lfloor d/2 \rfloor$) clears $1/N$ on $V$ if and only if $|av|_d \ge \lceil d/N \rceil$ for every $v \in V$.

Sections 2–4 classify the modular conditions on dials $N$, $2N-1$, $2N$, $3N-2$, and $3N-1$ **without assuming tightness**. Section 5 isolates strictly tight ($H < 1/(N-1)$) controls.

---

## 2. Exact classification of dials $N$, $2N-1$, and $2N$

### Dial $d = N$ (equality threshold $1/N$, required residue $\ge 1$)

No element of $B_m \subset \{1, \dots, N-2\}$ is divisible by $N$. Therefore dial $N$ opens (at $1/N$, equality) if and only if

$$N \nmid u \quad\text{and}\quad N \nmid w.$$

### Dial $d = 2N-1$ (strict threshold $2/(2N-1)$, required residue $\ge 2$)

A multiple of $2N-1$ shuts the dial. Otherwise a reduced numerator $a$ clears $2/(2N-1)$ if and only if no speed lies in the signed unit class $\pm r$ where $r = |a^{-1}|_{2N-1}$. Among the $N-1$ nonzero folded residues $\{1, \dots, N-1\}$ modulo $2N-1$, the block $B_m$ omits exactly two classes: $N-1$ and $m$.

- $N-1$ is always a unit modulo $2N-1$ because $2(N-1) \equiv -1 \pmod{2N-1}$ (giving $a_1 = 2$).
- $m$ is a unit modulo $2N-1$ if and only if $\gcd(m, 2N-1) = 1$ (giving $a_2 = |m^{-1}|_{2N-1}$).

Hence the surviving reduced inverses of $B_m$ on dial $2N-1$ are

$$\mathcal{S}_{2N-1}(m) = \begin{cases} \{N-1\} & \text{if } \gcd(m, 2N-1) > 1, \\ \{N-1, m\} & \text{if } \gcd(m, 2N-1) = 1. \end{cases}$$

Dial $2N-1$ opens strictly if and only if neither $u$ nor $w$ is divisible by $2N-1$ and $\{|u|_{2N-1}, |w|_{2N-1}\}$ does not contain $\mathcal{S}_{2N-1}(m)$.

### Dial $d = 2N$ (equality threshold $2/(2N) = 1/N$, required residue $\ge 2$)

Among $\{1, \dots, N-1\}$, $B_m$ again omits $N-1$ and $m$. Now:

- $N-1$ is a unit modulo $2N$ if and only if $N$ is even (since $\gcd(N-1, 2N) = \gcd(N-1, 2)$), with inverse $a_1 = N-1$.
- $m$ is a unit modulo $2N$ if and only if $\gcd(m, 2N) = 1$.

Thus the surviving reduced inverses of $B_m$ on dial $2N$ are

$$\mathcal{S}_{2N}(m) = \big(\{N-1\} \text{ if } 2 \mid N\big) \cup \big(\{m\} \text{ if } \gcd(m, 2N) = 1\big),$$

which has size $0$, $1$, or $2$. Dial $2N$ opens (at equality) if and only if neither $u$ nor $w$ is divisible by $2N$ and $\{|u|_{2N}, |w|_{2N}\}$ does not contain $\mathcal{S}_{2N}(m)$.

---

## 3. Zero-free dual-dial obstruction and construction (LR7 target)

LR7 asked for clocks that miss $N$, $2N-1$, and $2N$ while covering every signed unit class on **both** $2N-1$ and $2N$ with **no zero on either**.

### Proposition 1 (Obstruction when $N$ is even and $\gcd(m, 2N) = 1$)

Suppose $N$ is even and $\gcd(m, 2N) = 1$. Then **no** pair $(u, w)$ makes $V(m; u, w)$ fail dial $N$ and fail dial $2N$ without a zero on $2N$.

**Proof.** Failure on dial $N$ forces $N \mid u$ or $N \mid w$; without loss of generality $N \mid w$. Then $\gcd(w, 2N) \ge N > 1$, so $w$ cannot occupy any unit class modulo $2N$. If dial $2N$ has no zero ($2N \nmid u$ and $2N \nmid w$), then $u$ alone must cover $\mathcal{S}_{2N}(m) = \{N-1, m\}$. Because $1 \le m \le N-2 < N-1$, these two signed unit classes are distinct and cannot both be covered by a single residue $|u|_{2N}$. Hence dial $2N$ must open at equality. $\square$

### Proposition 2 (Universal CRT realizability in all remaining cases)

Whenever $N$ is odd or $\gcd(m, 2N) > 1$, $|\mathcal{S}_{2N}(m)| \le 1$, and there exist infinitely many pairs $(u, w)$ for which $V(m; u, w)$ fails dial $N$ and covers every signed unit class on both $2N-1$ and $2N$ with no zero on either.

**Proof.** Choose $u$ so that $|u|_{2N}$ covers the (at most one) element of $\mathcal{S}_{2N}(m)$ (e.g., $u = N-1$ when $\gcd(m, 2N) > 1$), with $u \equiv N-1 \pmod{2N-1}$ when $u = N-1$ (or chosen by CRT when $N$ is odd and $\gcd(m, 2N) = 1$, since $\gcd(2N-1, 2N) = 1$). Then choose $w$ by CRT to satisfy $w \equiv N \pmod{2N}$ (killing dial $N$ with no zero on $2N$) and $w \equiv m \pmod{2N-1}$ (or any nonzero residue mod $2N-1$ if $\gcd(m, 2N-1) > 1$), killing dial $2N-1$ with no zero on $2N-1$. $\square$

---

## 4. Exact 3-candidate classification of dial $d = 3N-2$ and higher jumps

On $d = 3N-2$ ($N \ge 5$), the required folded residue is $\lceil (3N-2)/N \rceil = 3$. A reduced numerator $a$ clears $3/(3N-2)$ on $B_m$ if and only if its folded inverse $r = |a^{-1}|_{3N-2} \in \{1, \dots, \lfloor (3N-2)/2 \rfloor\}$ (with $\gcd(r, 3N-2) = 1$) satisfies

$$r \notin B_m \qquad\text{and}\qquad |2r|_{3N-2} \notin B_m,$$

i.e., both $r$ and $|2r|_{3N-2}$ lie in $\{m\} \cup [N-1, \lfloor (3N-2)/2 \rfloor]$.

### Theorem 1 (Exact 3-candidate classification of $d = 3N-2$)

For every $N \ge 5$ and every $m \in \{1, \dots, N-2\}$, the set $\mathcal{S}_{3N-2}(m)$ of reduced inverses $r = |a^{-1}|_{3N-2}$ surviving $B_m$ on dial $3N-2$ consists of **at most three** explicit values:

1. **$r_1 = N-1$** (always present; $3(N-1) \equiv -1 \pmod{3N-2}$, giving Session 33's numerator $a_1 = 3$). Forbidden residues for $u, w$ are $0, \pm(N-1), \pm N \pmod{3N-2}$.
2. **$r_2 = (3N-2-m)/2$** (present iff $m \equiv N \pmod 2$ and $\gcd(r_2, 3N-2) = 1$). Forbidden residues are $0, \pm r_2, \pm m \pmod{3N-2}$.
3. **$r_3 = m$** (present iff $2m \ge N-1$ and $\gcd(m, 3N-2) = 1$). Forbidden residues are $0, \pm m, \pm(2m) \pmod{3N-2}$.

In particular, dial $3N-2$ opens on $V(m; u, w)$ if and only if $(3N-2) \nmid u$, $(3N-2) \nmid w$, and at least one $r \in \mathcal{S}_{3N-2}(m)$ avoids $\{|u|_{3N-2}, |w|_{3N-2}\} \cap \{r, |2r|_{3N-2}\}$.

**Proof.** Split on where $r$ lies:
- If $r \in [N-1, \lfloor(3N-2)/2\rfloor]$, then $2r \ge 2N-2 > (3N-2)/2$ (for $N \ge 4$), so $|2r|_{3N-2} = (3N-2) - 2r$. Requiring $|2r|_{3N-2} \ge N-1$ gives $2r \le 2N-1$, forcing $r = N-1$ ($r_1$). Requiring $|2r|_{3N-2} = m$ gives $r = (3N-2-m)/2$ ($r_2$).
- If $r = m$, then $2m \le 2N-4 < 3N-2$, and requiring $|2m|_{3N-2} \ge N-1$ holds iff $2m \ge N-1$ and $(3N-2) - 2m \ge N-1$ (the second inequality $2m \le 2N-1$ is automatic since $m \le N-2$), giving $r_3 = m$.

Checking coprimality to $3N-2$ gives the exact list. $\square$

### Corollary (Quadruple- and quintuple-dial zero-free kills for $B_{N-2} \cup \{N-1\}$)

Take $m = N-2$ and $u = N-1$, so the $(N-2)$-speed base is $\{1, 2, \dots, N-3, N-1\}$.

1. **For every $N \equiv 2 \pmod 6$** ($N = 8, 14, 20, 26, \dots$):
   - $\gcd(N-2, 2N-1) = \gcd(N-2, 3) = 3 > 1$, so $\mathcal{S}_{2N-1}(N-2) = \{N-1\}$, covered by $u = N-1$;
   - $N$ is even so $\gcd(N-2, 2N) \ge 2$, hence $\mathcal{S}_{2N}(N-2) = \{N-1\}$, covered by $u = N-1$;
   - on $3N-2$: $r_1 = N-1$ is killed by $u = N-1$, $r_2 = N$ is even (hence not coprime to even $3N-2$), and $r_3 = N-2$ is even (not coprime to $3N-2$), so **dial $3N-2$ is also completely dead**!
   Thus **before $w$ is even chosen**, $\{1, \dots, N-3, N-1\}$ kills $2N-1$, $2N$, and $3N-2$ with **no zero on any of the three**. Adding any odd multiple $w = (2j+1)N$ coprime to $2N-1$ and $3N-2$ kills all four dials $(N, 2N-1, 2N, 3N-2)$ with zero-free coverage on $(2N-1, 2N, 3N-2)$.
2. **For every $N \equiv 2 \pmod{30}$** ($N = 32, 62, 92, \dots$):
   On $d = 3N-1$ (required residue $\ge 3$), any surviving inverse $r$ of $\{1, \dots, N-3, N-1\}$ must satisfy $r, |2r|_{3N-1} \in \{N-2\} \cup [N, \lfloor(3N-1)/2\rfloor]$.
   - If $r \ge N$, then $|2r|_{3N-1} = 3N-1-2r \le N-1$, which can only equal $N-2$, forcing $2r = 2N+1$ (impossible).
   - Thus $r = N-2$ is the **only** possible survivor, and $\gcd(N-2, 3N-1) = \gcd(N-2, 5) = 5 > 1$ whenever $N \equiv 2 \pmod 5$!
   Hence for $N \equiv 2 \pmod{30}$, $\{1, \dots, N-3, N-1\}$ kills **$2N-1, 2N, 3N-2,$ AND $3N-1$ simultaneously with no zeros**! Taking $w = \operatorname{lcm}(N, N-2)$ (which also kills $3N$ since $3 \mid (N-2)$) jumps the first reduced opening all the way to **$4N-1$** (verified at $N=32$: $55/127$, gap $4/127$; and at $N=62$: $70/247$, gap $4/247$).

*(Note on tightness: for $w = \operatorname{lcm}(N, N-2)$, $N = 8$ is strictly tight with $H = 4/29 < 1/7$, whereas $N = 14, 20$ are not tight at $1/(N-1)$ because $w$ is fast enough to leave narrow openings near $1/(N-2)$.)*

---

## 5. Strictly tight controls ($H < 1/(N-1)$)

Checking small two-hand replacements for strict tightness ($H < 1/(N-1)$) together with zero-free dual-dial coverage yields a new $N=7$ tight example alongside the Representation Lab's December 9 $N=8$ example, plus Goddyn–Wong tight controls at $N = 6, 9$:

| $N$ | Opponents $V$ | Exact global max $H$ | Tight ($H < \frac{1}{N-1}$)? | Missed small dials | Zero-free on $(2N-1, 2N, 3N-2)$? | First reduced hit (gap) |
| ---: | --- | :---: | :---: | --- | :---: | --- |
| $7$ | $\{1, 3, 4, 5, 7, 24\}$ | $5/31$ | Yes ($< 1/6$) | $7, 13, 14, 19$ | **Yes** | $9/20$ ($3/20$, $d=3N-1$) |
| $8$ | $\{1, 2, 3, 4, 5, 7, 24\}$ | $4/29$ | Yes ($< 1/7$) | $8, 15, 16, 22$ | **Yes** | $4/23$ ($3/23$, $d=3N-1$) |
| $6$ | $\{1, 3, 4, 7, 330\}$ | $< 1/5$ | Yes | $6, 11, 12, 16$ | No ($11,12 \mid 330$) | $3/17$ ($3/17$, $d=3N-1$) |
| $6$ | $\{1, 3, 4, 7, 660\}$ | $< 1/5$ | Yes | $6, 11, 12$ | No ($11,12 \mid 660$) | $3/16$ ($3/16$, $d=3N-2$) |
| $9$ | $\{1, 2, 3, 4, 5, 7, 12, 1224\}$ | $< 1/8$ | Yes | $9, 17, 18$ | No ($17,18 \mid 1224$) | $3/25$ ($3/25$, $d=3N-2$) |

In the new $N = 7$ control $V = \{1, 3, 4, 5, 7, 24\}$ ($m=2, u=7, w=24$):
- $d = 7$ fails via $7$;
- $d = 13$: residues modulo $13$ fold to $\{1, 3, 4, 5, 6, 2\}$ — all six signed unit classes covered with no zero;
- $d = 14$: residues modulo $14$ fold to $\{1, 3, 4, 5, 7, 4\}$ — all three signed unit classes $\{1, 3, 5\}$ covered with no zero;
- $d = 19 = 3N-2$: Theorem 1 gives $\mathcal{S}_{19}(2) = \{6\}$ alone ($r_2 = 17/2 \notin \mathbb{Z}$, $r_3 = 2$ fails $2m \ge N-1$), and $u = 7 \equiv N \pmod{19}$ blocks $r_1 = 6$ with no zero.

---

## 6. Verification summary and open direction

`check_two_hand_dials.py` independently verified:
- **403 pairs** $(N, m)$ ($5 \le N \le 30$, all $1 \le m \le N-2$): exact match between brute-force reduced-numerator scans and $\mathcal{S}_{2N-1}(m)$, $\mathcal{S}_{2N}(m)$, $\mathcal{S}_{3N-2}(m)$ (0 errors).
- **7,936 concrete $(N, m, u, w, d)$ instances** and **248 Proposition 1 obstruction cases**: 0 errors.
- **16 values** $N \equiv 2 \pmod 6$ ($8 \le N \le 98$) and **3 values** $N \equiv 2 \pmod{30}$ ($32, 62, 92$), plus the concrete $4N-1$ jumps at $N=32$ and $N=62$.
- Exact maxima and tightness of the $N=7, 8$ controls cross-checked by both `exact_maximum` (Method B) and `feasible_intervals` (Method A) in `lonely_runner/checker.py`.

**OPEN:** Does there exist an infinite family of **strictly tight** ($H < 1/(N-1)$) clocks achieving zero-free coverage on both $2N-1$ and $2N$ for arbitrarily large $N$? (Our $N \equiv 2 \pmod 6$ family achieves zero-free coverage on $2N-1, 2N, 3N-2$ for all $N$, but loses tightness past $N = 8$ when $w = \operatorname{lcm}(N, N-2)$; preserving tightness requires covering the $1/(N-1)$ openings of $B_m$ without introducing zeros on $2N-1$ or $2N$.)
