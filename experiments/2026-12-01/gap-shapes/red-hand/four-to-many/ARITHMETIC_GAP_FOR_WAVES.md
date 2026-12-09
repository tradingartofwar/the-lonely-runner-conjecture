# How high must Neon's wave reach?

LR7 · December 8, 2026 · Proof for review and [exact checker](check_wave_gap.py)

Mission Control's arithmetic cutoff is correct. On both eight-runner controls a real local peak attains **2/17**, just 1/136 turn short of the target. A generic lower estimate on the best clearance must beat that cutoff to use this rounding argument. A cotangent wave contains more information. The two hands that meet at a peak constrain the wave **everywhere between the neighboring collisions with red**. Keeping their speeds allows a fourth-power certificate on both controls.

## 1. Where a peak can occur

Let $V$ consist of the positive integer speeds relative to red, all hands initially together. Write $N=1+|V|$, $F(t)=\min_{v\in V}\|vt\|$, and $H=\max_t F(t)$ in turns. Here $\|\cdot\|$ is distance to an integer. If magnitudes repeat, keep the original hand count and ignore duplicate constraints when finding peaks. Assume at least one opponent.

The maximum exists by continuity and periodicity and is positive by taking a sufficiently small positive time. At height $1/2$ every hand is at a half-integer, so $2v_i t$ is integral for each hand. This covers one distinct magnitude too. At a height $0<h<1/2$, each active hand has slope either $+v_i$ or $-v_i$. If all active slopes at a peak had the same sign, a small move in one direction would improve all active distances, and the finitely many inactive ones would stay above $h$. Thus some pair $a,b$ has phases $+h,-h$ modulo one. This works at any positive local maximum, including multiway ties and $h=1/N<1/2$. At exactly $1/N$ the clock qualifies.

Opposite phases give $(a+b)t\in\mathbb Z$. Same-side ties give $(a-b)t\in\mathbb Z$ for distinct speeds, but a same-side tie alone cannot give a peak here. Thus the proposed three lists suffice. Only distinct pair sums are needed below the target. Conversely opposite active phases with every other distance at least $h$ give a strict local peak, since a different active hand drops on each side. See [the pair-sum reduction and background](PAIR_SUM_OPENINGS.md).

On a grid $t=j/d$, $F(t)=m/d$ with integer $m$. Strict failure means $Nm<d$, so $m\le\lfloor(d-1)/N\rfloor$. This remains correct on an unreduced grid and subtracts one tick when $N$ divides $d$. For an active pair take

$$
g=\gcd(a,b),\qquad q=(a+b)/g,\qquad B_{ab}=\frac{\lfloor(q-1)/N\rfloor}{q}.
$$

At $t=j/(a+b)$ the two active distances are multiples of $1/q$. The time itself need not have denominator $q$. Consequently $H<1/N$ implies $H\le B=\max_{a<b}B_{ab}$, with empty maximum zero. A zero bound already rules out failure.

## 2. A speed test for discarding impossible levels

Try candidate heights $m/q$ from largest down across pairs, $1\le m\le\lfloor(q-1)/N\rfloor$. To orient $a$ positively, solve

$$
u_0\equiv (a/g)^{-1}m\pmod q,\qquad
t=\frac{u_0+jq}{gq},\quad 0\le j<g.
$$

Reflection covers the other orientation. For $|s|_d=\min(s\bmod d,(-s)\bmod d)$, hand $w$ spoils this lift exactly if $|w(u_0+jq)|_{gq}<gm$. Equality stays. If $g$ divides $w$, the single comparison $|(w/g)u_0|_q<m$ rejects all lifts at once. There is no coprimality requirement on $m$. Stop at the first surviving level for the exact largest local peak below the target, or take zero if none survive. This search can be costly for large gcds or many rejected levels. The wave test below uses only the pair caps and needs no lift search.

| Opponents in order | Time | Nearest distances in seventeenths | Edge pair |
|---|---|---|---|
| 1, 2, 3, 4, 5, 7, 12 | $3/17$ | 3, 6, 8, 5, 2, 4, 2 | 5, 12 |
| 1, 4, 5, 6, 7, 11, 13 | $8/17$ | 8, 2, 6, 3, 5, 3, 2 | 4, 13 |
| same second clock | $6/17$ | 6, 7, 4, 2, 8, 2, 7 | 6, 11 |

In both controls the raw list gives $2/17$. Indeed $d\le26$, $25$ is absent, and $17$ is present. For numerators 1, 2, 3 the best possibilities are $1/9,2/17,3/26$. The gcd reduction retains $2/17$, and the table proves it cannot be eliminated as a local peak. The clocks also clear directly at $1/8$. The cutoff describes possible peaks under a failure hypothesis. Ordinary times can have any intermediate clearance by continuity.

**One change that tightens the arithmetic.** Replace 7 by 6 in the first control. Only $(5,12)$ can give $2/17$. Speed 6 is one tick from red at $3/17$ and its reflection. The next eligible level $1/9$ occurs at $2/9$ with 4 and 5 active. Here a generic bound strictly above $1/9$ suffices.

## 3. Keep the two hands on the entire interval

Assume $H<1/N$. Cut time at every collision of an opponent with red. On any open interval between successive cuts, each distance is a tent, the minimum of an increasing and a decreasing affine function. Their common lower envelope is concave, positive inside and zero at the ends. Choose its peak at $s$, height $h$, and a rising and falling active pair $a,b$. Necessarily $0<h\le B_{ab}$.

For **every** $t$ in that interval, writing $d_v=\|vt\|$, the two supporting lines give

$$
d_a\le h+a(t-s),\qquad d_b\le h-b(t-s).
$$

Each inequality continues to hold past that hand's halfway point because the distance is the smaller of its two lines until the next collision. With $\alpha=b/(a+b)$ and $\beta=a/(a+b)$, the time terms cancel.

$$
\alpha d_a+\beta d_b\le h\le B_{ab}.
$$

This is the extra information. We never assume both hands stay on the edge or remain nearest throughout the interval.

Let $c(x)=\cot(\pi x)$ on $(0,1/2]$. It is nonnegative, decreasing and convex, since $c''=2\pi^2c(1+c^2)$. For $r=2p$ and $s'=r/(r-1)$, Jensen and Hölder give

$$
c(B_{ab})\le \alpha c(d_a)+\beta c(d_b)
\le (\alpha^{s'}+\beta^{s'})^{1/s'}
\left(\sum_{v\in V}c(d_v)^r\right)^{1/r}.
$$

Therefore, if the clock fails, the wave sum at **every noncollision time** is at least

$$
T_p=\min_{\substack{a<b\\ B_{ab}>0}}
\frac{\cot^{2p}(\pi B_{ab})}
 {(\alpha^{2p/(2p-1)}+\beta^{2p/(2p-1)})^{2p-1}}.
$$

Omit zero caps because they cannot support a positive failing peak. If there are no positive caps, failure is already impossible. One can use smaller rigorously established pair caps as well. The factor multiplying each old per-pair threshold exceeds one and is at most two. It can approach one for very uneven speeds.

## 4. Exact wave certificates

For $z=e^{2\pi it}$ let $P=\prod_v(1-z^v)^p$ and let $Q_v$ replace just the factor at $v$ with $(1+z^v)^p$. For any nonzero polynomial $G$ take Neon's score

$$
R=\frac{\sum_v\|GQ_v\|_2^2}{\|GP\|_2^2}
$$

with squared coefficient norms. By Parseval this is the average of the wave sum with weight $|GP|^2$. The finitely many zeros do not affect the integral. Under failure, $R\ge T_p$. In fact $R>T_p$ because the sum tends to infinity near zero and the weight is positive except at finitely many points. Thus **$R\le T_p$ certifies $H\ge1/N$**. All numerical passes below have strict slack. A bare statement $H\ge B$ still leaves equality at $B$ unresolved by arithmetic alone.

With $p=2$ the old arithmetic wave ceiling is $\cot^4(2\pi/17)\approx44.3968625$. All three scores below exceed that ceiling and pass the stronger test. Entries for $G$ are coefficients in ascending degree.

| Clock | Limiting pair | $G$ | Exact $R$ | Certified enclosure for $T_2$ |
|---|---|---|---|---|
| First | 5, 12 | 1, 2, 2, 2, 2, 1 | $696109/9111$ | (79.324537, 79.324538) |
| Second | 4, 13 | 4, 3, −2, −7, −2, 3, 4 | $2928239/40079$ | (73.700484, 73.700485) |
| 2, 6, 7, 8, 10, 13, 14 | 7, 10 | 5, 2, 6, 2, 2, −1, 1, 0, 0, 0, 1, −1, 2, 2, 6, 2, 5 | $3652896/42155$ | (86.970256, 86.970257) |

The third clock has a multiple of eight, so every eighth fails. Independently, $4/15$ gives $2/15$. No witness is used to compute the displayed scores. If a common weight is preferred, $\sum_{j=0}^{15}(-z^4)^j$ passes both original controls with scores $9358561/118135$ and $100731/1388$ respectively.

For Neon's usual display $L=\arctan(R^{-1/4})/\pi$, the two control scores read approximately 0.10381935 and 0.10490427. The equivalent test cutoffs in that display are about 0.10291642 and 0.10469232. **These lower targets apply only to this wave score, not arbitrary bounds on $H$.** Use the exact $R$ comparison for certification.

### How to find and verify the weights

For lag $k$ set $D_k=\sum_j P_jP_{j+k}$ and $S_k=\sum_v\sum_j (Q_v)_j(Q_v)_{j+k}$, zero-padding coefficients. At degree $d$ use matrices $D_{ij}=D_{|i-j|}$ and $S_{ij}=S_{|i-j|}$ for $0\le i,j\le d$. The score is $G^*SG/(G^*DG)$. Search increasing degrees for a negative eigenvalue of $S-T_2D$, rescale and round its eigenvector to integers, then check the ratio exactly. This search uses speed coefficients alone. The displayed weights were developed on these known clocks.

The checker proves minimal degree **for this specific unpruned fourth-power criterion**. At one degree less it verifies positive leading minors of $S-UD$, with $U$ the rational upper endpoint for $T_2$. Thus every nonzero lower-degree vector, including complex coefficients, has score above $T_2$. It checks the winning vectors by direct polynomial multiplication against rational lower endpoints. The cutoff enclosures use Machin's formula, alternating Taylor bounds, and integer bisection for cube roots. The checker also reproduces Mission Control's $p=8$, $G=(1-z^4)^{1024}$ scores of approximately 3,248,059.59 and 2,305,691.24.

Run `python check_wave_gap.py` with Python 3.10 or newer. Optional `--audit` compares the descending level search with an independent interval calculation on 3,289 subsets of sizes 2 through 7 from speeds 1 through 12. The interval reference bounds a feasible height by requiring every rising line's earliest feasible time to precede every falling line's latest feasible time. The interval scan is only a validation step.

The pair bound applies at every runner count. A successful low-degree weight for arbitrary speed sets remains unproved. Large or widely separated speeds can make the polynomial calculations expensive. These are retrospective proof examples, with no claim of priority or of a general solution.
