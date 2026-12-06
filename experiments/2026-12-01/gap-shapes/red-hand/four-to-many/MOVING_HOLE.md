# An arbitrary hole and two unrestricted integer speeds

**Research proof candidate, December 1, 2026.** Start \(N\ge5\) hands together. Let \(D=N-2\). Keep all speeds \(0,1,\ldots,D\) except one chosen interior speed \(H\), and add any two distinct integers \(w,z\) outside that retained set. Either added speed can fill the hole. Every choice of red hand has a time when its nearest neighbor is at least \(1/N\) of a turn away. The proof allows negative speeds and equality. The qualifying time can depend on red.

The [previous argument](TWO_FREE_SPEEDS.md) treated \(H=N-3\). Moving the hole changes the modular witnesses for the fixed endpoints and some free-red cases. The interval argument for a free red far outside the fixed block survives. The new ingredient here is choosing the time so that the missing speed would have occupied the nearest grid mark. The work has been checked internally and awaits external mathematical review. Priority has not been determined.

## A clock that illustrates the change

Take \(N=20\), omit speed 7 from \(0,\ldots,18\), and insert 20 and 38. With zero red, \(1/20\) fails because of speed 20 and \(1/19\) fails because of speed 38. At \(4/29\), the two speeds that would occupy the nearest nonzero marks are 7 and 22 modulo 29, since \(4\cdot7\equiv-1\). Speed 7 is missing, and no hand has residue 22. The nearest gap from red is \(2/29>1/20\). All 20 red choices can be read off four snapshots.

| Time | Red hands certified (some times may certify additional hands) |
|---|---|
| \(1/20\) | The 16 retained speeds strictly between 0 and 18 |
| \(1/19\) | 18 |
| \(4/29\) | 0 |
| \(1/40\) | 20 and 38 |

## One replacement

For \(M\ge3\), \(1\le j<M\), and an arbitrary positive integer \(d\), the magnitudes \(([1,M-1]\setminus\{j\})\cup\{d\}\) admit clearance at least \(1/M\). Here and below integer intervals in a set of speeds include their endpoints. Duplicate magnitudes impose the same condition. Write \(\|x\|\) for distance to the nearest integer.

If \(M\nmid d\), use \(1/M\). Otherwise write \(d=Mm\).

* If \(2j>M-1\), the retained magnitudes are all nonzero modulo \(j\). Use \(1/j\) when \(j\nmid d\). If \(j\mid d\), use \(1/j+1/(Md)\). With \(g=\gcd(M,j)\le M-j\), one has \(d\ge Mj/g\), so \((M-1)/(Md)\le 1/j-1/M\). The newcomer reaches exactly \(1/M\).
* If \(2j\le M-1\), try \(1/j\pm1/(2jM)\). A retained nonmultiple of \(j\) has distance at least \(1/j-(M-1)/(2jM)>1/(2j)\). A retained multiple \(kj\), \(k\ge2\), has distance \(k/(2M)\ge1/M\). The two phases of \(d\) are \((2d\pm m)/(2j)\); any noninteger phase suffices because \(2j<M\). If both are integers, subtraction gives \(j\mid m\) and then \(2j\mid m\). Thus \(d\ge2jM\). Add \(1/(Md)\) to the positive trial time. The total movement from \(1/j\) of every retained phase is at most \((M-1)(1/(2jM)+1/(Md))<1/(2j)\). Nonmultiples keep the required gap, and multiples move at least \(1/M\) but less than half a turn. The added magnitude reaches exactly \(1/M\).

These formulas are implemented in [single_replacement.py](single_replacement.py). They give a direct sufficiency proof for the one-entry step. Yuhan Zhang studies the sharper equality and classification questions for one-entry modifications. [Zhang, 2026](https://arxiv.org/abs/2608.13599)

## Endpoint assertion

We prove a slightly more flexible fixed-red statement. For \(N\ge11\), every omitted magnitude \(1\le h\le D\) and all positive integers \(b\le c\), the magnitudes
\[
  ([1,D]\setminus\{h\})\cup\{b,c\}
\]
have a time with clearance at least \(1/N\). We include \(h=D\) to cover an interior red by containment. For \(5\le N\le10\) the established general theorems suffice, also when a magnitude is repeated. [Rosenfeld](https://arxiv.org/html/2509.14111v2) · [Trakulthongchai](https://arxiv.org/html/2511.22427v2)

**Reduce both unrestricted magnitudes.** If \(b<N\), the retained magnitudes together with \(b\) omit at least one member of \([1,N-1]\). Use the one-replacement lemma at \(M=N\) with \(c\).

The interval \(J=[1/N,(N-1)/(ND)]\) has length \(1/(ND)\) and is safe for all magnitudes in \([1,D]\). Within an arbitrary interval of length \(L\), the bad set for magnitude \(v\) has length at most \(2L/N+2/(Nv)\): in phase units split \(vL\) into whole periods and a remainder, which contributes at most \(2/N\). Thus the fraction of \(J\) blocked by \(b,c\) is at most \(4/N+4D/b\). This settles \(b>4ND/(N-4)\).

The one-replacement lemma at \(M=N-1\), hole \(h\), gives the fixed core and \(b\) an old witness with clearance at least \(1/(N-1)\). Since \(b\ge N>D\), every relative phase moves by at most \(1/[N(N-1)]\) within time \(1/[N(N-1)b]\) of that witness. The resulting closed interval is safe for the old hands at the new threshold. A single open bad interval for \(c\) has length \(2/(Nc)\), so cannot cover this whole interval if \(c\ge(N-1)b\), even at equality. Any unresolved pair now satisfies
\[
  N\le b\le B=\left\lfloor\frac{4ND}{N-4}\right\rfloor,\qquad
  b\le c<(N-1)b.
\]

**Use the missing speed.** For \(N+h-1\le q\le 2N\) with \(\gcd(h,q)=1\), choose \(k\) with \(kh\equiv1\pmod q\). At \(t=k/q\) the nearest nonzero marks to red correspond to the two speed residues \(h,-h\). The first is missing from the core. Its partner \(q-h\ge N-1\) lies beyond the core. No fixed magnitude collides with red. Thus every fixed magnitude clears at least \(2/q\ge1/N\). An extra magnitude also clears whenever its residue avoids \(0,h,q-h\). Failure of this sufficient test for both extras together therefore forces \(q\) to divide at least one of
\[
   b-h,\quad b,\quad b+h,\quad c-h,\quad c,\quad c+h.
\]
All six integers are positive in the reduced box. Ten distinct prime denominators greater than \(N\) in this range suffice. Indeed \(B<6N\) for \(N\ge11\), so the first three numbers are each smaller than \(N^2\) and the last three smaller than \(N^3\). The first three can each have at most one distinct prime factor exceeding \(N\), the last three at most two each. Together they can exclude at most nine such primes. For composite denominators the least common multiple of all excluded denominators must divide the product of the six numbers.

**Holes near the upper end.** Suppose \(2h>D\), so \(1/h,1/(N-1),1/N\) all clear the fixed magnitudes. Put
\[
 K=\min\{\operatorname{lcm}(N,h),\operatorname{lcm}(N-1,h),N(N-1)\}.
\]
If any denominator divides neither \(b\) nor \(c\), its reciprocal works. Otherwise, when \(b<K\) it hits at most one denominator. If \(h\nmid b\), then \(c\) is divisible by \(h\) and at least one of \(N,N-1\). Therefore \(c\ge Dh/(N-h)\): use \(\gcd(N,h)\le N-h\) or \(\gcd(N-1,h)\le N-1-h\), respectively. From \(1/h\), shift by \(+1/(Nc)\) or \(-1/(Nc)\), choosing the sign moving the phase of \(b\) toward the antipode. The core loses at most \(D/(Nc)\le1/h-1/N\); the phase of \(c\) ends at distance \(1/N\). The phase of \(b\) moves by at most \(1/N\) and remains safe even if it crosses the antipode. If \(h\mid b\), then \(N(N-1)\mid c\) and \(N-1\nmid b\). The same signed shift from \(1/(N-1)\) works by its margin \(1/[N(N-1)]\).

In particular all \(h>17N/20\) are settled by this test for \(N\ge100\). Indeed \(\operatorname{lcm}(N,h)\ge Nh/(N-h)>17N/3\) and \(\operatorname{lcm}(N-1,h)\ge (N-1)h/(N-1-h)>Nh/(N-h)\). Also \(N(N-1)>17N/3\) and \(B<5N\) in this range.

**Enough primes uniformly.** For \(h\le17N/20\) the prime range contains \((37N/20,2N]\). Write \(\vartheta(x)=\sum_{p\le x}\log p\). Dusart's Theorem 5.2, with \(k=3,\eta_3=20.83,x_3=2\), gives \(|\vartheta(x)-x|<20.83x/\log^3 x\) for \(x>2\). If \(N\ge6000\), both endpoints have logarithm above 9, so each error is below \(0.029x\). Subtraction gives
\[
 \vartheta(2N)-\vartheta(37N/20)>
 (0.15-3.85\cdot0.029)N>0.038N>10\log(2N).
\]
The last inequality holds at 6000 and \(N/\log(2N)\) increases thereafter. Each prime contributes at most \(\log(2N)\). This supplies the ten primes for all subsequent sizes. [Dusart, Theorem 5.2, p. 4](https://arxiv.org/pdf/1002.0442#page=4)

**Reproducible finite remainder.** Run **python moving_hole_check.py** with Python 3.9 or newer. For each size \(11\le N<6000\), the checker first counts primes directly by the sieve of Eratosthenes. If the count suffices and \(N\ge100\), all holes are covered by the preceding two arguments. For the other sizes it visits every \(1\le h\le D\). It applies the three-denominator test and the least-common-multiple test, using the conservative product bound \(((B+h)((N-1)B+h))^3\). For each remaining profile it enumerates the exact bounded box, requiring each core-safe reciprocal denominator among \(N,N-1\), and \(h\) when \(2h>D\), to divide \(b\) or \(c\). It then tries the inverse of the missing magnitude for every eligible \(q\). For the remaining cases it checks actual rational times \(k/q\) against every magnitude by the integer test \(N\min(kv\bmod q,(-kv)\bmod q)\ge q\). The search cap is a convenience: the script raises an error if even one case lacks a witness.

| Stage | Reproduced result |
|---|---:|
| Sizes entirely settled by the prime count and upper-hole argument | 5,548 |
| Additional size/hole profiles settled by the three-denominator bound | 50,453 |
| Additional size/hole profiles settled by the least-common-multiple bound | 52,702 |
| Size/hole profiles requiring the bounded pair calculation | 390 |
| Parameter tuples \((N,h,b,c)\) after the elementary divisibility filters | 219,870 |
| Tuples left after trying the inverse-hole times | 63 |
| Tuples without an exact witness | 0 |
| Largest denominator used in the last search | 49 |

The analytic reductions and the successful finite calculation together establish the endpoint assertion. The 208,348 tests in the separate one-replacement script are supplementary checks of formulas proved above.

## Return to every red hand

Subtract the red speed from every speed, then take absolute values. This preserves circular distances to that red hand.

* For a fixed endpoint, the fixed relative magnitudes are \([1,D]\) with \(H\) or \(D-H\) missing. Apply the endpoint assertion with the two free relative magnitudes.
* For a fixed interior red, every fixed magnitude lies in \([1,D-1]\). Apply the same assertion with \(h=D\) to that superset and the two free magnitudes. For a free red that fills the hole, the fixed magnitudes again lie in \([1,D-1]\), and the sole other free magnitude may be repeated in the assertion.
* If a free red lies just outside the block at speed distance 1, the fixed magnitudes are \([1,N-1]\) with one missing. Apply the one-replacement lemma with \(M=N\) and the other free magnitude.
* If the distance to the nearer end is \(a\ge2\), the fixed magnitudes lie in \([a,a+D]\). Put \(d=|w-z|\). The [exterior-band proof](TWO_FREE_SPEEDS.md#an-unrestricted-hand-is-red) covers the entire band at once for \(d\ge2\), and also for \(d=1,\ a\ge3\). None of these bounds uses the position of the hole. In its remaining case \(a=2,d=1\), the combined magnitudes are \([1,N]\) with one interior magnitude \(j\) missing. Apply the one-replacement lemma with \(M=N\), omitted \(j\), and added speed \(N\).

Interchanging the two unrestricted labels covers either choice as red. The number of hands and the free speeds are unbounded. The fixed block has unit spacing before deletion. A common translation or dilation of the entire clock preserves the claim with the corresponding time rescaling.

## Scope and sources

This establishes the required clearance for this family. Which clocks attain the threshold exactly and how to cover arbitrary speed lists are separate questions. When the fixed endpoint is red and both free magnitudes are new and at least \(N\), this is the two-entry modification of \([1,N-1]\) omitting \(h\) and \(N-1\). Compare Yuhan Zhang's work on tight modifications, Yongxian Zhang's quadratic bound for two replacements, and Cinna Davis's deletion and insertion arguments. The near-grid inverse and the prime-divisibility strategy have precedents. The project contribution under review is the specific all-observer combination and its uniform coverage for a movable hole. [Yuhan Zhang](https://arxiv.org/abs/2608.13599) · [Yongxian Zhang](https://github.com/mxym/math/blob/lonely-runner-two-entry-speed-bound-v1.0.0/LonelyRunnerTwoEntryPolynomial.md) · [Davis on deletion](https://itsdavis.com/solved-conjectures/results/zhang-deletion-values/proof/) · [Davis on insertion](https://itsdavis.com/solved-conjectures/results/lonely-runner-two-insertions/proof/)

A next generalization would let the retained block have two independent holes while the two added speeds stay unrestricted. To keep \(N\) hands this changes the original containing interval from \([0,N-2]\) to \([0,N-1]\). At an endpoint the two missing magnitudes can then both be interior, so the present guarantee of a missing upper-edge speed disappears.
