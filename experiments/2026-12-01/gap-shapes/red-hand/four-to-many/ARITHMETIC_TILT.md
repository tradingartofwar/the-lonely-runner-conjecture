# An explicit all-red perturbation of an arbitrary integer clock

Let $N\ge4$, $k=N-1$, and begin with **any** $N$ distinct integer speeds. There is an explicit ordering $m_0,\ldots,m_k$, chosen from just two orders below, with the following property. For each $i$ give hand $i$ speed $m_i+i\eta$, with all hands starting together. Every red has a time of **strict** clearance $>1/N$ if either

* $\eta$ is irrational, or
* $\eta=P/Q$ in lowest terms with $Q>kN(6N+1)/2$.

No upper bound on the original speeds or their spread is imposed. In the rational case the time is constructed by modular inversion. Equivalently, the integer clock $Qm_i+iP$ qualifies after rescaling time. The same order works for every permitted $\eta$ and every red. In particular $P=1$ and large $Q$ give arbitrarily small rational perturbations. Related residue results for specific prime parameters and primitive integer speeds appear in [Sungkawichai and Trakulthongchai](https://arxiv.org/abs/2604.23906v3). The construction here chooses an order for the given inputs and uses two parameters to give strict witnesses.

## Choosing the order

Write the sorted input as $s_0<\cdots<s_k$ and $H=s_k-s_0$. Try the order formed by swapping the first two and the last two sorted entries. Use it if both endpoint determinants below have absolute value at least $H/2$. Otherwise use sorted order.

For red at the left endpoint put $a_j=m_j-m_0$; for red at the right endpoint use $a_j=m_k-m_{k-j}$. In either orientation the determinant is $D=k a_1-a_k$. To check the selection rule, write $A=s_1-s_0$, $B=s_{k-1}-s_1$, $C=s_k-s_{k-1}$, so $A+B+C=H$. The swapped order has absolute determinants $kA+B,kC+B$. If, for example, $kA+B<H/2$, then $kA<H/2$ and $C>H/2$. The sorted order has determinants $kA-H$ and $kC-H$, both of absolute value at least $H/2$ since $k\ge3$. The other case is symmetric.

## A target phase with a uniform margin

Use the two phase coordinates $(x,y)=(t,\eta t)\pmod1$. Relative to red $r$, hand $i$ has phase $(m_i-m_r)x+(i-r)y$. At an interior red set $K=\max(r,k-r)$ and use $(0,1/(K+1))$. The nearest gap is $1/(K+1)\ge1/(N-1)$.

For either endpoint use the orientation above. The harmonic target $(0,1/N)$ puts $j=1$ at the lower ruler boundary and $j=k$ at the upper boundary. Move in direction
$$
 u_x=N/D,\qquad u_y=-(a_k+a_1)/D .
$$
Then $a_1u_x+u_y=1$ and $a_ku_x+ku_y=-1$. Put
$$
 C_* = \max_{1\le j\le k}|a_j u_x+j u_y|,\qquad
 e=\frac1{N(C_*+1)} .
$$
At $(x_*,y_*)=(eu_x,1/N+eu_y)$ the two boundary hands now clear $1/N+e$. Every other hand began at least $2/N$ away and moved by at most $C_*e$. It also clears $1/N+e$. Since $|D|\ge H/2$ and $|a_j|\le H$, we have $1\le C_*<6N$. Thus all reds have an ideal point with margin at least $e_0=1/[N(6N+1)]$ over one ruler. Parameters may be reduced modulo one since their coefficients are integers.

## Getting an actual positive time

Choose the representative $0\le x_*<1$ and try $t=x_*+l$ with integer $l\ge0$. This fixes the first phase exactly. For irrational $\eta$, the second phases are dense on the circle. For $\eta=P/Q$ they comprise a rotated grid with spacing $1/Q$. The nearest second phase is at distance at most $1/(2Q)$, and every relative hand moves from its ideal position by at most $k/(2Q)<e_0$. All hands actually clear strictly. To produce a rational witness, round $Q(y_*-\eta x_*)$ to an integer $b$ and take $l\equiv bP^{-1}\pmod Q$. Adding $Q$ if necessary makes the time positive. Each red may choose its own time.

## Where taking a limit loses information

Taking $\eta=0$ returns the unmodified clock and freezes the second phase at zero. The proof for large $Q$ cannot place that phase near an arbitrary target. For a direct illustration, take the five-hand ordering $(0,2,1,4,3)$ with red zero. For irrational $\eta$, the ideal parameters $(1/2,1/2)$ place every opponent at half a turn because $m_i+i$ is odd. Times of clearance at least $2/5$ exist by density. The original speeds are the consecutive set with maximum clearance $1/5$. The change at each time $t>0$ is at most $4|\eta|t$ in any hand, so a time with clearance $2/5$ requires $t\ge1/(20|\eta|)$. This illustrates loss of a fixed surplus at the limit. It does not exclude bounded times at exactly one ruler.

For the unmodified problem the open issue is to reach the threshold with the physical time parameter alone, including isolated boundary points. See [Which one-ruler openings survive?](BOUNDARY_OPENINGS.md).
