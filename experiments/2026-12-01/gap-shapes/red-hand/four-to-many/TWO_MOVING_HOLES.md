# Two moving holes, two arbitrary replacement speeds, and every red hand

**Research proof candidate. December 1, 2026.** Take the consecutive integer speeds \(0,\ldots,N-1\), \(N\ge5\). Remove any two distinct speeds and replace them by any two integers that give \(N\) distinct final speeds. All hands start together on the unit circle. For each choice of red hand \(r\), the argument below gives existence of a time \(t\) with
\[
 \min_{v\ne r}\|(v-r)t\|\ \ge\ 1/N .
\]
Here \(\|x\|\) is distance to the nearest integer. Either, both, or neither original endpoint may be retained. Replacement speeds may be negative, arbitrarily large, or refill a hole. Different red hands may use different times. This extends the [single moving hole on a shorter block](MOVING_HOLE.md). It awaits external review and comparison for priority.

## Two empty marks in one clock

Remove speeds 9 and 14 from \(0,\ldots,19\), and insert 20 and 40. At \(t=1/20\) both added hands coincide with red zero. At \(t=5/23\), the speed residues mapping to the adjacent marks are 9 and 14: \(5\cdot9\equiv-1\) and \(5\cdot14\equiv1\bmod23\). Both were removed, and neither replacement occupies those marks or red's mark. The nearest gap is \(2/23>1/20\). Restoring either missing speed would spoil this particular time. The following four readings cover the whole clock.

| Time | Red choices covered |
|---|---|
| \(1/20\) | All 17 retained positive speeds |
| \(5/23\) | 0 |
| \(1/11\) | 20 |
| \(2/31\) | 40 |

This example uses a reusable rational time. If \(q=h+k\) is between \(N\) and \(2N\) and \(\gcd(h,q)=1\), multiplication by the inverse of \(h\) modulo \(q\) puts holes \(h,k\) on opposite nearest marks. Check whether any replacement occupies 0 or either of those marks. The rest of the proof allows for failure of this test.

## Stationary observer with any two changes

We first prove the following statement for positive relative speed magnitudes. Remove \(1\le h<k\le N-1\) from \([1,N-1]\), then adjoin two positive magnitudes \(b,c\). The resulting list has a time of clearance at least \(1/N\). Intervals denoting integer speed sets include their endpoints. Duplicated magnitudes may be ignored.

For \(5\le N\le10\) the established general cases apply. We may thus assume \(N\ge11\). Put \(D=N-1\) and order \(b\le c\). If \(b<N\), the core with \(b\) still omits at least one magnitude from \([1,N-1]\); apply the [one-replacement lemma](MOVING_HOLE.md#one-replacement) to that omission and \(c\). If \(b=c\), only one added constraint needs consideration and the same lemma applies. Hence the work below only needs \(N\le b<c\). [Eight-runner proof](https://arxiv.org/html/2509.14111v2) · [Nine- and ten-runner proof](https://arxiv.org/html/2511.22427v2)

Two interval facts will be used throughout. A fixed relative speed \(v\) can lose at most \(v|\Delta t|\) of clearance during a change of time \(\Delta t\). On an interval of length \(L\), its bad set \(\|vt\|<1/N\) has length at most \(2L/N+2/(Nv)\): split the phase interval of length \(vL\) into whole periods and a remainder. Each connected bad interval is open, of length \(2/(Nv)\). A closed interval of at least this length always contains a good point for \(v\).

### The smaller hole is at most \(17N/20\)

Choose a denominator \(N+h\le q\le2N\) with \(\gcd(h,q)=1\), and put \(t=a/q\), where \(ah\equiv1\bmod q\). On this dial the only speed residues giving phases 0 or \(\pm1/q\) are \(0,h,-h\). The core omits \(h\), and \(q-h>N-1\). Thus the entire core has clearance at least \(2/q\), irrespective of where \(k\) lies. An added magnitude \(x\) has at least \(2/q\) clearance too unless \(q\) divides one of \(x-h,x,x+h\).

Here is a uniform estimate that allows unbounded replacements. Suppose \(N\ge102\) and at least ten distinct primes lie in \([N+h,39N/20]\). At any of these times the core has clearance at least \(40/(39N)\), hence margin at least \(1/(39N)\) over the target. It stays clear over a closed interval of length \(2/(39ND)\). On this interval the two added speeds block a fraction at most
\[
 4/N+39D(1/b+1/c)\le 4/N+78D/b .
\]
This is less than 1 when \(b>100N\). For \(b\le100N\), each of \(b-h,b,b+h\) is positive and less than \(N^2\), so together they exclude at most three of the available primes. At a remaining prime, the core and \(b\) have the same \(1/(39N)\) minimum margin. They stay clear for a closed interval of length \(2/(39Nb)\), which settles any \(c\ge39b\). This leaves \(c<3900N\). Each of \(c-h,c,c+h\) is then smaller than \(N^3\); together they exclude at most six primes greater than \(N\). At least one of the ten primes works for both extras.

For \(N\ge10000\), the interval \((37N/20,39N/20]\) always supplies ten such primes. Dusart's unconditional Theorem 5.2 bounds \(|\vartheta(x)-x|\) by \(20.83x/\log^3x\), where \(\vartheta(x)=\sum_{p\le x}\log p\). At both endpoints \(\log x>9.8\), so the relative error is below \(0.023\). The difference in \(\vartheta\) exceeds \(N(0.10-3.80\cdot0.023)=0.0126N>10\log(2N)\). The last inequality holds at 10000 and \(N/\log(2N)\) increases subsequently. Each prime contributes at most \(\log(2N)\). Since \(h\le17N/20\), every prime in that interval is eligible. [Dusart, Theorem 5.2, p. 4](https://arxiv.org/pdf/1002.0442#page=4)

### Exact low-hole remainder

[two_hole_endpoint.py](two_hole_endpoint.py) implements this part with Python 3.9+ using integer residues and rational bounds. Run **python two_hole_endpoint.py**. It includes the 20-hand example above. The finite calculation uses the following bounds, so it never presumes a cutoff for either unknown speed.

1. For \(11\le N<10000\), count primes by the sieve of Eratosthenes. Apply the preceding ten-prime rule across an entire size, or for an individual \(h\), wherever possible. Else use the inverse-hole times just described for all eligible \(q\le2N\). If \(2h\ge N\), also use \(1/h\); every fixed magnitude is nonzero modulo \(h\).
2. An attainable lower bound \(A\) for the core's clearance is the greatest of the preceding grid bounds and \(1/(N-1)\). The latter comes from the one-replacement lemma with total \(N-1\), omitted \(h\) in \([1,N-2]\), and added magnitude \(N-1\). The actual core is a subset of this larger list. With margin \(\delta=A-1/N>0\), the core remains safe on an interval of length \(2\delta/D\). The bad-length bound eliminates \(b>2D/((N-4)\delta)\). Call the floor of this bound \(B\).
3. A grid with core clearance strictly above \(1/N\) also gives the core and \(b\) positive margin whenever \(b\) avoids \(0,\pm h\bmod q\). For the extra reciprocal grid \(q=h\), it suffices that \(h\nmid b\). If all such strict grids fail, their least common multiple must divide \((b-h)b(b+h)\). A larger least common multiple guarantees a strict witness for every \(b\le B\), with margin at least \(1/(2N^2)\) since \(q\le2N\). The old hands, of maximum magnitude \(b\), are then safe on a window of length at least \(1/(N^2 b)\), settling \(c\ge2Nb\). With this upper bound on the residual \(c\), the least common multiple of **all** grid denominators can be used against \((b-h)b(b+h)(c-h)c(c+h)\). A denominator forcing this divisibility only when its sufficient test fails is enough here. If the least common multiple exceeds the maximum product, the profile is complete.
4. In the remaining profiles enumerate \(N\le b\le B\). Compute a strict margin \(\epsilon\) for the old hands from the available grids. If these do not provide one, take the actual second hole \(k\) and find a strict rational witness by testing all old magnitudes. The program raises an error on failure. A closed window of radius \(\epsilon/b\) then settles \(c\ge b/(N\epsilon)\). Enumerate all integers \(b<c<b/(N\epsilon)\); if \(N\nmid b\) only multiples of \(N\) require testing, since otherwise \(1/N\) works.
5. After the grid tests, a rational time is accepted only by checking the threshold with integers. For time \(a/q\) and speed \(v\), require \(N\min(av\bmod q,(-av)\bmod q)\ge q\). One may test several second holes together: if only speed \(k\) in the block with \(h\) omitted fails, deleting \(k\) certifies that case. A time that clears \(b,c\) and the whole block with \(h\) omitted works for all second holes. All remaining holes must be certified or the program raises an error.

| Count in the endpoint verifier | Reproduced value |
|---|---:|
| Sizes closed by the short prime interval for all low holes | 9,292 |
| Additional \((N,h)\) profiles closed by that prime test | 197,215 |
| Additional profiles closed by the least-common-multiple bounds | 17,659 |
| Old margins needing an explicit search with both holes specified | 21 |
| Remaining \((N,h,k,b,c)\) tuples certified by the final direct search | 15,498 |
| Largest denominator used by that final search | 119 |
| Unresolved tuples | 0 |

### Both holes exceed \(17N/20\)

The following argument uses no size or speed cutoff. Each of the reciprocals of \(h,k,N\) clears the fixed magnitudes. Use one if neither added magnitude is divisible by its denominator. Otherwise each of the three denominators divides \(b\) or \(c\).

Put \(B_0=hD/(N-h)\). Every pairwise least common multiple of \(h,k,N\) exceeds \(B_0\): for \(h\le x<y\le N\) it is at least \(xy/(y-x)\ge hN/(N-h)\). At a core-safe time \(1/q\) for \(q=h,k\), moving by \(1/(Ne)\) in either direction keeps the core safe whenever \(e\ge qD/(N-q)\). If \(q\mid e\), this gives \(e\) exactly \(1/N\) clearance. For a second magnitude \(f\le e\) with \(q\nmid f\), choose the sign moving its phase toward the antipode. It moves at most \(1/N\), so it remains safe even after crossing the antipode.

* For \(b<B_0\), at most one of the three denominators divides \(b\), so at least two divide \(c\). If \(h\nmid b\), then \(h\mid c\) and \(c>B_0\); apply the shift at \(1/h\). Otherwise both \(k,N\) divide \(c\) and \(k\nmid b\). Since \(c\ge kN/(N-k)>kD/(N-k)\), shift at \(1/k\).
* Now \(b\ge B_0\). If \(h\nmid b\), again shift at \(1/h\) using \(c\). If \(h\mid b\), put \(\rho=c/b\). When \(\rho\le(N-2)/2\), move by \(1/(Nb)\) from \(1/h\). If \(h\mid c\), its displacement \(\rho/N\) lies between \(1/N\) and \(1/2-1/N\). Otherwise move the \(c\)-phase toward the antipode. It begins at least \(1/h\) from zero and displaces at most \(1/2-1/N\), which keeps it safe on either side of the antipode.
* When \(\rho>(N-2)/2\) and \(k\nmid b\), shift at \(1/k\) using \(c\), which is divisible by \(k\). Here \(B_0>17D/3\), so \(c>(N-2)B_0/2>D^2\ge kD/(N-k)\).
* It remains that \(h,k\mid b\) and \(\rho>(N-2)/2\). Set \(u=1/(Nb)\), \(H=(N-h)/(NhD)\). Starting at \(1/h\), all shifts in \([u,\min(H,(N-1)u)]\) clear the core and \(b\). This interval has width at least \(2/(Nc)=2u/\rho\). Indeed \(b\ge hk/(k-h)\), whence
\[
 H/u-1\ \ge\ \frac{k(N-h)-D(k-h)}{D(k-h)}
 =\frac{h(D-k)+k}{D(k-h)}\ \ge\ \frac1{k-h}.
\]
The last numerator is at least \(D\). Since \(k-h<3N/20\le(N-2)/4\), the last fraction exceeds \(2/\rho\). The other width limit \((N-2)u\) also suffices. A single open bad component for \(c\) cannot cover the whole interval.

[high_holes.py](high_holes.py) constructs these rational witnesses. Its supplementary panel directly checks 6,160 instances across all eight implementation branches, including 38-digit speeds.

## Return to the full clock and change red

**At most two large differences.** For a chosen red, let the distinct positive absolute relative speeds be \(\{|v-r|:v\ne r\}\). If at most two of them are at least \(N\), the stationary result just proved applies. Indeed, of at most \(N-1\) magnitudes, retain as many inside \([1,N-1]\) as possible up to \(N-3\), padding inside that block to exactly \(N-3\). At most two actual constraints remain, which fit the unrestricted positions. Missing positions may be filled by redundant constraints. Repeated absolute magnitudes are harmless because their distance functions are identical.

This immediately covers every red whose speed lies in \([0,N-1]\), including a replacement that landed inside the block. Each fixed opponent has absolute relative speed at most \(N-1\), and there are only two replacements. For a free red one speed unit outside, the fixed magnitudes are at most \(N\), with at most one distinct value above \(N-1\), leaving room for the other free hand as well.

**A free red farther outside.** Let \(a\ge2\) be its speed distance from the original interval \([0,N-1]\); let \(A=a+N-1\). The fixed relative magnitudes lie in \([a,A]\), even if endpoints were deleted. Write \(d=|w-z|\) for the magnitude of the other free hand. For \(N\ge11\) the following cases suffice.

* Write \(m=\min(a,d), L=\max(A,d)\). If \(L\le(N-1)m\), use \(t=1/(m+L)\). Every magnitude is in the safe arc because its phase is between \(m/(m+L)\) and \(1-m/(m+L)\).
* If \(d>(N-1)a\), the closed interval \([1/(Na),(N-1)/(NA)]\) is safe for the whole fixed band. Its length is \(((N-2)a-(N-1))/(NaA)\ge 2/(Nd)\). Indeed \((N-1)((N-2)a-(N-1))\ge2A\) holds at \(a=2\) for \(N\ge11\) and the left side grows faster. The interval accommodates \(d\).
* In all other unbalanced cases \(d<a\) and \(A>(N-1)d\), since \(A\le(N-1)a\). Thus \(a\ge(N-1)(d-1)+1\). If \(d\ge3\), put \(T=2a+N-1\) and take the least odd integer \(s\ge T/(Nd)\). We have \(T\ge5N-3\) and
\[
 \frac{T}{N}\left(\frac{N-2}{N-1}-\frac1d\right)
 \ \ge\ (5-3/11)(9/10-1/3)>2 .
\]
So \(t=s/T\le (N-2)/(N(N-1))\). The midpoint of the band has phase \(s/2\), exactly a half-turn. The whole band stays within \((N-1)t/2\le1/2-1/N\) of that midpoint. Also \(1/N\le dt<1/N+2d/T\le1/N+1/2\le1-1/N\), since \(a\ge2d\).
* For the remaining \(d=2\) we have \(a\ge N\). Use \(1/3+1/(Na)\). The fixed magnitudes advance by between \(1/N\) and \(2/N\) from their positions at \(1/3\). Multiples of three clear zero, and the others keep distance at least \(1/3-2/N\ge1/N\), including the other free hand of magnitude 2. For \(d=1,a\ge3\), use \(1/2+1/(Na)\). The fixed phase displacements from zero or a half are between \(1/N\) and \(1/2-1/N\), since \((N-4)a\ge2(N-1)\). The unit magnitude is also safe. Finally \(a=2,d=1\) has at most two distinct magnitudes at least \(N\), namely \(N,N+1\), so it follows from the preceding corollary.

This exhausts all red choices, with separate times allowed. Common translation and common dilation of the entire lineup preserve the conclusion with the corresponding time rescaling.

## Mathematical context

For red zero the stationary assertion provides the lower bound \(1/N\) for all two-entry modifications of \([1,N-1]\). Determining exactly which of those lists have **maximum** clearance equal to \(1/N\) is a different, stronger classification question (Yuhan Zhang, Question 8.1). This proof provides the existence bound and leaves that classification open. The finite proof above is self-contained given the preceding one-replacement lemma, the known small-runner cases, and Dusart's numerical estimate. It does not assume the recent two-entry speed bound. Related work supplies independent reductions and precedent for the modular and interval methods. [Yuhan Zhang on tight modifications](https://arxiv.org/abs/2608.13599) · [Yongxian Zhang on the quadratic speed bound](https://github.com/mxym/math/blob/lonely-runner-two-entry-speed-bound-v1.0.0/LonelyRunnerTwoEntryPolynomial.md) · [Cinna Davis on insertion into tight families](https://itsdavis.com/solved-conjectures/results/lonely-runner-two-insertions/proof/)

The next mathematical test is whether the condition "at most two relative magnitudes at least \(N\)" can be raised to three uniformly. Three true replacements give three omitted baseline speeds and a third independent way to spoil a proposed time. The fixed-clock theorem here leaves that case open.
