# Which added speeds can prevent a strict opening?

**Research proof candidate.** Fix one red hand. The old relative speeds may be arbitrary nonzero real numbers. Suppose the smaller clock has a qualifying time T. If an added hand prevents every opening with *strictly more* than one new ruler of clearance, its relative speed belongs to an explicit finite list of signed combinations of the old relative speeds. The same conclusion holds for several multiples of that speed. An initial phase offset for the newcomer is allowed.

The list is usually very large. Its value is that its description uses only the existing speeds and the hand count. Resonant speeds and qualifying instants with equality still need analysis. [Companion approach using whole laps and closed windows](LAP_EQUATIONS.md)

## Statement

Let N≥5 be the final number of hands and m=N−2 the number of old opponents. Write ‖x‖ for the distance from x to the nearest integer and assume ‖uᵢT‖≥1/(N−1) for every old relative speed uᵢ. Define

$$
 L=N(N-1),\qquad b=\lceil\log_2(2N)\rceil,\qquad s=4Nb,\qquad K=s(L-1).
$$

For any newcomer with phase wt+φ relative to red, assume there is no time t≥0 at which all m old hands and the newcomer are simultaneously at distance **strictly larger** than 1/N. For every integer ℓ with 1≤ℓ<N/4 there must then be an integer vector a (it may depend on ℓ) such that

$$
 \ell w=\sum_{i=1}^m a_i u_i,\qquad |a_i|\le K.
$$

In particular ℓ=1 occurs for every N≥5. A newcomer outside this list always permits a strict opening for the chosen red. The implication also applies if a single tested multiple ℓw is outside the list. It does not require all old speeds to share a common unit.

## Proof

Let e(x)=exp(2πix). Use the periodic function

$$
 f_L(x)=\left|L^{-1}\sum_{j=0}^{L-1} e(jx)\right|^2 .
$$

It takes values in [0,1], has nonnegative, symmetric Fourier coefficients, and equals one at zero. For ‖x‖≥1/L, the geometric sum formula and |sin(πx)|≥2‖x‖ give f_L(x)≤1/(4L²‖x‖²)≤1/4. Write g=f_L^s, supported in Fourier degrees −K,…,K. Its coefficients are nonnegative and sum to one. Since g is nonnegative pointwise, the absolute value of any Fourier coefficient is at most its constant coefficient, so the latter is at least 1/(2K+1).

Form the weight

$$
 P(t)=\prod_i g\big(u_i(t-T)\big).
$$

If any old hand is at distance at most 1/N, the reverse triangle inequality for the circle gives ‖uᵢ(t−T)‖≥1/(N−1)−1/N=1/L, and therefore P(t)≤4^(−s). Thus P concentrates on times where the old hands are strictly clear of red.

Before the shift by T, the product is a finite exponential sum. For each real frequency ξ let F(ξ) be the sum of all coefficient products contributing that frequency; take F(ξ)=0 if there are none. These numbers are nonnegative and symmetric and sum to one. Its frequencies all have the form Σaᵢuᵢ with |aᵢ|≤K, and F(0)≥(2K+1)^(−m) from the all-zero vector. Averaging over [0,R] and letting R tend to infinity kills each nonzero frequency, even for real old speeds. The mean M of P is F(0).

Take c=cos(2πℓ/N)>0. At every time when the old hands are strictly clear, the failure hypothesis puts the newcomer at distance at most 1/N. Hence cos(2πℓ(wt+φ))≥c there. Elsewhere P≤4^(−s), so everywhere

$$
 P(t)\cos(2\pi\ell(wt+\phi))\ \ge\ cP(t)-(1+c)4^{-s}.
$$

Its mean is positive. Indeed c≥sin(π/(2N))≥1/N since N−4ℓ is a positive integer. We have b≤N, 2K+1≤8N⁴≤2^(4b−1), and (2K+1)^m/4^s<2^(−4Nb)<1/(N+1)≤c/(1+c). Direct averaging of the same expression on the left gives F(ℓw) cos(2πℓ(wT+φ)). Positivity forces F(ℓw)>0 and thus gives the required exact representation. This proves the statement.

## Two controls

- A speed on the list may still give strict room. At N=5 with old speeds 1,2,3 and newcomer 6=3+3, t=1/4 gives old distances 1/4,1/2,1/4 and a newcomer distance of 1/2. Every distance exceeds 1/5.
- Equality can carry the entire result. At N=6 with old speeds 1,2,3,4 and newcomer 5=1+4, the six-hand clock at t=1/6 qualifies. No strictly qualifying time exists, since every pair difference is among the five checked speeds and six circular gaps sum to one. This is why the strict-opening result complements the whole-lap argument.

For an example outside the list, at N=5 choose B divisible by 12 with B>3K, and take old speeds 1,2,2B and newcomer B. If B=a₁+2a₂+2Ba₃ with |aᵢ|≤K, then B|1−2a₃|≤3K, impossible. At T=1/3+1/(8B) the old hands meet the parent threshold 1/4, whereas the newcomer is only 1/8 from red. Moving to 1/3+5/(8B) gives the old hand at speed 2B distance 1/4 and the newcomer distance 3/8, with the other old hands also strictly past 1/5.

## Scope and precedent

Fourier localization, short integer relations and finite reductions have precedents in Lonely Runner research. This note gives the explicit conditional implication with coefficient one on the newcomer; we have not established its priority. For the project, a remaining question is whether additional structure in those signed combinations can help settle the exceptional cases at the closed threshold. [Tao, *Some remarks on the lonely runner conjecture*](https://arxiv.org/abs/1701.02048) · [Earlier work on shared phases](SHARED_PHASES.md)
