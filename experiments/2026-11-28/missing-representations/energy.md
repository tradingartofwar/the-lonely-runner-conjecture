# Signed subset sums can certify simultaneous clearance

**Question.** Can arithmetic coincidences among the speeds alone certify a lonely time, including in a lineup that defeats a chosen clock? This test returns an existence certificate for a specified observer. It does not return the time. The scored method uses integer polynomial coefficients and no time search.

**Scope and status.** The $N$ runners have a common start. The $m=N-1$ opponents have positive integer absolute relative speeds $V$ relative to the fixed observer. The inequalities below are AI-assisted proof candidates for review. The finite comparisons are **OBSERVED** on the stated panel. The universal bound is **OPEN**.

## The integer certificate

For an integer $r\ge1$ form
$$
P_V(z)=\prod_{v\in V}(1-z^v),\qquad
E_r(V)=\sum_s \left([z^s]P_V(z)^r\right)^2,\qquad
R_r(V)=\frac{E_r(V)}{\sum_{v\in V} E_r(V\setminus\{v\})}.
$$
At $r=1$, the coefficient at $s$ is the number of even-cardinality subsets with sum $s$ minus the number of odd-cardinality subsets with that sum. Squaring after cancellation makes the total sensitive to *which* sums coincide. At $r=2$, each speed contributes coefficients $1,-2,1$ at $0,v,2v$ before multiplication. This exposes additional relations with coefficients of magnitude two.

Let $h=\max_t\min_{v\in V}\|vt\|$ and $A=4\sin^2(\pi/N)$. Then
$$
4\sin^2(\pi h)\ \ge\ R_r(V)^{1/r}.
$$
To see this, set $x_v(t)=|1-e^{2\pi i vt}|^2$ and $H=\max_t\min_v x_v(t)$. At each time choose an index with smallest $x_v$. Then
$$
\prod_v x_v^r\ \le\ H^r \sum_{w\in V}\prod_{v\ne w}x_v^r .
$$
Integration over one period and the orthogonality of the integer frequencies give the numerator and denominator of $R_r$. Since $4\sin^2(\pi d)$ increases for circular distances $0\le d\le1/2$, the inequality follows. In the frozen experiment we compare $R_r$ with $(44/(7N))^{2r}$, a conservative rational cutoff because $\sin x<x$ for $x>0$ and $\pi<22/7$.

For $r=1$ an even smaller record suffices. Let $C_j$ count the signed relations $\sum_i\epsilon_i v_i=0$ with $\epsilon_i\in\{-1,0,1\}$ and exactly $j$ nonzero entries. In particular $C_0=1$. Multiplying out the constant term of $\prod_i(2-z^{v_i}-z^{-v_i})$ gives
$$
E_1(V)=\sum_j C_j(-1)^j2^{m-j},\qquad
\sum_i E_1(V\setminus\{v_i\})=
\frac12\sum_j(m-j)C_j(-1)^j2^{m-j}.
$$
A relation survives removal of exactly $m-j$ speeds. Thus the histogram of signed relation lengths alone determines this certificate. When all subset sums are distinct, $R_1=2/m$. For $N\ge19$, $2/(N-1)>(44/(7N))^2$, as follows at $N=19$ and by monotonicity of $N^2/(N-1)$. This supplies an unbounded class on which the first certificate suffices.

## Calibration and the held-out comparison

The nine-runner exception and earlier four-jump miss informed the design. The energy bound at $r=2$ certifies both without consulting their known times.

| Moving speeds | $R_1$ | $R_2$ | Frozen cutoff at $r=2$ |
|---|---:|---:|---|
| 2, 8, 9, 17, 18, 19, 20, 21 | 67/346 | 154579/459266 | Pass |
| 3, 39, 53, 69, 420, 4620 | 1/3 | 1 | Pass, hence clearance at least 1/6 against a target of 1/7 |
| 1 through 8 | 17/145 | 395/6073 | Abstain |

We applied the [frozen protocol](PROTOCOL.md) on the first 32 rows at each size from the shared generator. The special prime grid is blocked for the chosen observer in all these rows. Each successful inequality was checked by a separate direct calculation. For that check we looked at every runner's candidate threshold-entry times $(Nk+1)/(Nv)$, stopping at the first passing candidate encountered in the enumeration. Every nonempty feasible component begins at such a time, including an isolated point.

| Total runners | Rows | $r=1$ certificates | $r=2$ certificates | Both abstain | Physical witness found |
|---:|---:|---:|---:|---:|---:|
| 7 | 32 | 0 | 21 | 11 | 32 |
| 10 | 32 | 0 | 30 | 2 | 32 |
| 16 | 32 | 4 | 32 | 0 | 32 |
| 22 | 32 | 9 | 31 | 1 | 32 |
| **Total** | **128** | **13** | **114** | **14** | **128** |

All first-power successes passed the second-power test in this panel. For a concrete abstention at both powers, the six speeds $40,44,54,81,87,98$ have ratios $2/7$ and $2578/4283$ respectively. The time $1/280$ attains clearance $1/7$. The [replay](energy.py) regenerates the [counts and controls](energy-results.json) using Python integers. Dense storage here uses $1+r\sum_v v$ coefficients for the full product. No computational advantage over checking times was measured.

## The equality obstruction and a proof target

A finite energy test has a structural limitation. Whenever all phases are nonzero and $m\ge2$, summing over all deleted speeds makes the displayed pointwise inequality strict. These times have full measure. Hence $R_r^{1/r}<4\sin^2(\pi h)$ for every finite $r$. For the consecutive speeds $1,\ldots,N-1$, $h=1/N$: at each time a pair among $0,t,\ldots,(N-1)t$ is at circular distance at most $1/N$, and $t=1/N$ attains the bound. No finite unweighted test at the true target certifies this tight family.

There is a way to formulate the closed-threshold question in coefficient space. For a nonzero polynomial $G$, replace every coefficient norm in the ratio by the squared coefficient norm of the same product multiplied by $G$. Call the resulting ratio $R_r(G;V)$. The common multiplier weights time by $|G(e^{2\pi it})|^2$. At each time with positive $x_v$, the ratio of the two integrands is $(\sum_v x_v^{-r})^{-1}$. Its $r$th root is between $m^{-1/r}\min_v x_v$ and $\min_v x_v$. The supremum over $G$ equals the maximum of the integrand ratio since normalized squared geometric sums (Fejér kernels) can concentrate near any maximizing time. A maximizing time with positive clearance exists. It follows that
$$
H=\lim_{r\to\infty}\sup_G R_r(G;V)^{1/r}.
$$
In particular $h\ge1/N$ is equivalent to the following statement: **for every integer $r\ge1$, some finite multiplier $G$ has $R_r(G;V)>A^r/(2m)$**. If $H\ge A$, concentration gives a ratio arbitrarily close to at least $A^r/m$. Conversely these inequalities force $H\ge A/(2m)^{1/r}$ for every $r$.

This reformulation covers equality in the limit. Constructing suitable multipliers from the speed relations for every lineup, without already knowing a qualifying time, is the missing proof step. Harmonic approaches have substantial precedent, including Gonçalves and Ramos's trigonometric linear-programming bounds and Bedert's use of Riesz products. The particular certificate and numerical comparisons here carry no priority claim. [Gonçalves and Ramos, 2020](https://arxiv.org/abs/2010.02271) · [Bedert, 2025](https://arxiv.org/abs/2511.16636)
