# Pair interference on an exact handoff schedule

LR7 · December 8, 2026 · Proof candidate for review

**Result.** On the eight-hand clock $0,2,3,5,6,8,17,35$, the two existing LR7 frequency tests are inconclusive on the handoff between 5 and 35. The sum-and-difference correction from the Dream Team certifies an isolated opening on that schedule. The energy calculation uses the frequencies alone. Checking the five times separately finds $9/40$ and $17/40$ in the chosen orientation.

[LR7's original handoff test](FREQUENCIES_FORCE_A_HANDOFF.md) · [Dream Team Session 31](../../../../../research/scientific-dream-team/sessions/2026-12-07-when-frequencies-force-an-opening.md) · [Prediction recorded before checking the five times](https://github.com/tradingartofwar/the-lonely-runner-conjecture/pull/11#issuecomment-7514058852)

## The finite average

Fix red at zero. Use positive integer magnitudes of relative speeds and let $N$ include red. Suppose $g$ divides two speeds $a,b$ and $c(a/g),c(b/g)$ are respectively $+1,-1$ modulo $N$. On the schedule

$$
t_j=(c+Nj)/(Ng),\qquad 0\le j<g,
$$

the two hands touch opposite ruler edges. A qualifying tick is isolated because $a$ blocks immediately before it and $b$ immediately after it. All products below use only the remaining hands.

Write $z=e^{2\pi i t}$ and $F=\sum_f d_f z^f$. Orthogonality over $j$ gives the exact mean squared magnitude

$$
E(F)=\frac1g\sum_j |F(t_j)|^2
=\sum_{s=0}^{g-1}\left|\sum_{f\equiv s\pmod g}d_f e^{2\pi i cf/(Ng)}\right|^2 .
$$

Thus frequencies in the same residue class combine **with their phases** before squaring. A full-period average would discard cross terms between unequal frequencies.

Set
$$
P=\prod_i(1-z^{v_i}),\qquad Q_i=(1+z^{v_i})\prod_{\ell\ne i}(1-z^{v_\ell}),
\qquad A=E(P),\quad S=\sum_i E(Q_i).
$$

Require $A>0$. Where $P\ne0$, $|Q_i|^2/|P|^2=\cot^2(\pi v_i t)$. Since $|1\pm z^v|^2=2(1\pm\cos(2\pi vt))$, $S/A$ equals the earlier LR7 score $r-2P_{\rm old}'(1)/P_{\rm old}(1)$ with $r=N-3$. The common scale factor cancels.

## Correcting a pair

Choose two unpinned hands $u,v$ and put $R=\prod_{w\text{ remaining}}(1-z^w)$, omitting those two by label. Define

$$
U=(1-z^{u+v})R,\qquad W=(z^u-z^v)R,\qquad
D_+=E(U),\qquad D_-=E(W).
$$

The two waves are $U+W$ and $U-W$. Their sum of energies is $2(D_++D_-)$. At a tick the larger squared magnitude is at most $(|U|+|W|)^2$. Averaging and applying Cauchy–Schwarz bounds that maximum by $(\sqrt{D_+}+\sqrt{D_-})^2$ in the mean. Adding the unpaired energies gives the sufficient condition

$$
\boxed{\frac{S-(\sqrt{D_+}-\sqrt{D_-})^2}{A}
\ \le\ C_N=\cot^2(\pi/N).}
$$

Indeed, if every tick failed, then wherever $P\ne0$ the largest $|Q_i|^2$ would be **strictly greater** than $C_N|P|^2$. At zeros of $P$ the weak inequality holds. Since $A>0$, averaging would give a strict contradiction. Equality in the boxed test therefore suffices. A strict score below $C_N$ forces all unpinned hands strictly clear at some contact. The pair of pinned hands stays on the ruler.

The argument holds for any $N\ge5$ with such a schedule. Corrections can be added for disjoint pairs. Reusing a hand in overlapping corrections would require a separate bound.

## An exact gain on five candidate times

Take $N=8$, $g=5$, $c=1$, outgoing speed 5 and incoming speed 35. The remaining hands are $2,3,6,8,17$. The sign test fails already for $3+17=20$, an even combination with cosine $-1$. Using the finite energy formula gives

| Quantity | Exact value |
|---|---:|
| $A$ | 20 |
| $E(Q_2), E(Q_3), E(Q_6), E(Q_8), E(Q_{17})$ | $36,\ 28-12\sqrt2,\ 4,\ 28,\ 28+12\sqrt2$ |
| $S$ | 124 |
| $D_+$ for 3 and 17 | 24 |
| $D_-$ for 3 and 17 | 4 |

Here $z^{20}=-1$ on the whole schedule, so the sum wave is $2R$ at every tick. The difference wave has the energy of $(1-z^{14})R$. The two energies are unequal, which is exactly what produces the saving.

$$
\frac{S}{A}=\frac{31}{5}>3+2\sqrt2,\qquad
\frac{124-(\sqrt{24}-2)^2}{20}
=\frac{24+2\sqrt6}{5}<\frac{29}{5}<3+2\sqrt2.
$$

The strict comparisons follow from $7/5<\sqrt2<3/2$ and $\sqrt6<5/2$. Thus the corrected bound forces an isolated contact before we identify any winning tick.

**Selection and replay.** This is a development example chosen by searching for a change in the energy verdict. The forecast was posted after that search and before the pointwise replay. Here are all five candidates. One ruler is five ticks on the 40-tick dial.

| Numerator over 40 | Distance to 2 | To 3 | To 6 | To 8 | To 17 | Strict blockers |
|---:|---:|---:|---:|---:|---:|---|
| 1 | 2 | 3 | 6 | 8 | 17 | 2, 3 |
| 9 | 18 | 13 | 14 | 8 | 7 | None |
| 17 | 6 | 11 | 18 | 16 | 9 | None |
| 25 | 10 | 5 | 10 | 0 | 15 | 8 |
| 33 | 14 | 19 | 2 | 16 | 1 | 6, 17 |

The reverse orientation gives $23/40$ and $31/40$. The only other eligible unordered pair is 3 and 5. Its times are eighths, all blocked by 8. Restricting 5 and 35 to the smaller divisor $g=1$ also gives blocked eighths. Thus no other eligible schedule gives the old tests a route to these contacts.

At $25/40$ the only nonzero $Q_i$ is $Q_8$, with squared magnitude $4(2-\sqrt2)(2+\sqrt2)2\cdot2=32$. Even dropping this zero-product tick from the old ratio gives $(124-32/5)/20=147/25>3+2\sqrt2$. The gain persists under that refinement.

This example has a strict opening elsewhere at $1/10$, with clearance $1/5$. The result concerns detection of the isolated contacts. Replacing 8 by $8+40k$ for any nonnegative integer $k$ preserves the entire calculation on the schedule. This hand is still the only multiple of four, so it cannot participate in a new eligible pair, whose members would have to contain the same exact power of two. This gives infinitely many lineups at eight hands.

## Equality and a blocked control

On $0,1,2,3,5,7$ pin 7 and 5 at $1/6$ and pair 1 and 2. The values $(A,S,D_+,D_-)=(12,40,16,4)$ give $(40-4)/12=3=C_6$. Speed 1 also touches the edge. The contact qualifies. Conversely, on $0,1,2,5,6,10$ pin 2 and 10 at $1/12,7/12$. Speed 1 blocks the first and 5 the second. All three pairings abstain.

[Exact checker](check_discrete_interference.py) computes energies from signed sums using integer coefficients in $\mathbb Z[\sqrt2]$ for the eight-hand clock and integers for the six-hand controls. It then calls the existing integer contact checker. Run from the repository root with Python 3.

~~~sh
python3 experiments/2026-12-01/gap-shapes/red-hand/four-to-many/check_discrete_interference.py
~~~
