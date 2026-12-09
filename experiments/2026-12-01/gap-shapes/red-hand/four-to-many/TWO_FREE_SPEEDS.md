# Two unrestricted speeds on the LR7 core

December 1, 2026. Proof candidate for mathematical review. Vance asked what the complete eight-, nine- and ten-runner proofs could teach us about changing the red hand. The case analysis below uses their relative-speed and modular viewpoint. Priority for this family has not been established.

## Claim

Let \(N\ge5\) count **all** hands. Start them together with distinct integer speeds
\[
 C\cup\{w,z\},\qquad C=\{0,1,\ldots,N-4,N-2\}.
\]
The two integers \(w,z\) may have either sign and have no size bound. For every choice of red speed \(r\) there is a time \(t\) with \(\|(v-r)t\|\ge1/N\) for every \(v\ne r\). Here \(\|x\|\) is distance to the nearest integer. Times may depend on red and equality counts.

Each fixed size from five through ten follows from the published general cases. We prove the remaining sizes below, using the preceding [one-free-speed result](LR7_MODULAR_BRIDGE.md) where indicated. The finite part of this argument is reproducible with **python two_free_finite.py**. A separate **python free_red_check.py** exercises the free-red formulas. Its 54,920 checks cover ten branches, including both sides of the core and differences of more than 80 digits. Only the 1,221 fixed-profile checks described below are needed for the finite part of the proof.

## What transfers from the solved cases

Keep the signed speeds until an observer is selected. Changing red from \(r\) to \(s\) subtracts \(s-r\) from every relative speed. At a rational time \(a/q\), speeds congruent modulo \(q\) have identical positions. A successful rational test therefore also covers every lift of that residue pattern. As a simple all-red application, at \(1/N\) the \(N-2\) fixed hands occupy different marks. With two added hands at most four labels share their mark with anyone, so every other label already qualifies.

The eight-runner proof of Rosenfeld combines a product bound for a normalized counterexample with modular certificates forcing too many distinct primes to divide that product. Trakulthongchai's nine- and ten-runner proofs retain successful certificates under refinement of the modulus. The ten-runner sieve works modulo \(p,2p,5p,10p\). These are counts including the observer. [Eight-runner proof](https://arxiv.org/html/2509.14111v2) · [Nine- and ten-runner proof](https://arxiv.org/html/2511.22427v2)

One way to write the arithmetic for all choices of red is \(P(X)=\prod_v(X-v)\). The roots of \(P(r+X)/X\) are precisely the signed relative speeds. Thus \(|P'(r)|=\prod_{v\ne r}|v-r|\). A prime divides this raw product exactly when another speed shares red's residue. Normalization by a common gcd must be done before applying a bound on normalized speeds. This identity explains the change of observer. The following argument supplies the witnesses.

## Two elementary interval facts

Write \(D=N-2\). Within any time interval of length \(L\), the portion on which speed \(v>0\) has clearance strictly below \(1/N\) has length at most \(2L/N+2/(Nv)\). In phase units, split \(vL\) into whole periods and a remainder shorter than one. Each period contributes \(2/N\) and the remainder contributes at most \(2/N\). Each connected open bad interval for this speed has length \(2/(Nv)\), so it cannot contain a closed interval of this length.

If an old clock of \(N-1\) hands has clearance \(1/(N-1)\) or better at \(t_0\), and its greatest relative magnitude is at most \(H\), the closed interval of radius \(1/[N(N-1)H]\) about \(t_0\) remains clear at \(1/N\). This follows from the slope bound \(H\) for every distance. It accommodates another relative magnitude \(c\ge (N-1)H\) by the preceding fact. This type of large-speed argument also appears in [Kravitz, Proposition 8.1](https://doi.org/10.5070/C61055383).

## The fixed hand is red

Order the free relative magnitudes \(1\le b\le c\). They can coincide. All fixed magnitudes are at most \(D\). The interval
\[
 J=[1/N,(N-1)/(ND)],\qquad |J|=1/(ND),
\]
is safe for every magnitude from 1 through \(D\). The fraction of \(J\) excluded by the two free speeds is at most
\[
 4/N+2D(1/b+1/c)\le4/N+4D/b.
\]

**Red zero or an interior fixed hand, \(N\ge17\).** Put \(q=N-3\) for red zero and \(q=N-2\) for an interior fixed red. Each of \(1/N,1/(N-1),1/q\) clears the fixed speeds. At red zero the magnitudes omit \(N-3\). At an interior red every magnitude is at most \(N-3\). If a denominator divides neither \(b\) nor \(c\), its reciprocal works for everyone.

Suppose all three denominators are blocked. Put \(h=N-q\), \(K=Nq/h\), and \(B=N(N-3)/3\). Every pairwise least common multiple among the three denominators is at least \(K\ge B\). Indeed \(\gcd(N,q)\le h\), \(\gcd(N-1,q)\le h-1\), and \(N,N-1\) are coprime. When \(b\ge B\), the excluded fraction of \(J\) is at most \(4/N+4D/B<1\), since \(N^2-19N+36>0\) for \(N\ge17\).

When \(b<B\), it is divisible by at most one of the three denominators. Thus \(c\ge K\). If \(q\nmid b\), take \(t=1/q\pm 1/(Nc)\), since \(q\mid c\). The fixed hands start with at least \(1/q\) clearance and move by at most \(D/(Nc)\le 1/q-1/N\). The speed \(c\) attains \(1/N\). Choose the sign moving the phase of \(b\) toward the antipode. Its displacement is at most \(1/N\), and even if it crosses the antipode its distance remains at least \(1/2-1/N\ge1/N\). If \(q\mid b\), both \(N\) and \(N-1\) divide \(c\) and \(N-1\nmid b\). Use the same signed shift from \(1/(N-1)\), now with \(c\ge N(N-1)\).

**Red \(N-2\), \(N\ge12\).** Its fixed magnitudes are \(2,\ldots,N-2\). If \(b\le D\), it suffices to clear \(1,\ldots,D\) and \(c\). Try \(1/N\) and \(1/(N-1)\). If both denominators divide \(c\), use \(1/(N-1)+1/(Nc)\). The fixed phases have enough margin since \(c\ge N(N-1)\). If \(b\ge N-1\), the fixed magnitudes are safe on \([1/(2N),(N-1)/(ND)]\), of length \(1/(2D)\). The blocked fraction is at most \(4/N+8D/[N(N-1)]<1\) for \(N\ge12\).

**Remaining fixed roles, \(11\le N\le16\).** The estimate on \(J\) settles \(b>4ND/(N-4)\). For an actual fixed red the old LR7 theorem applies to the fixed core and the hand with relative magnitude \(b\). The interval around its old witness settles \(c\ge(N-1)\max(b,D)\). Thus only
\[
 1\le b\le\lfloor 4ND/(N-4)\rfloor,\qquad b\le c<(N-1)\max(b,D)
\]
need examination. Use the exact fixed magnitudes for the endpoints and the superset \(1,\ldots,N-3\) for every interior role. For each such profile try all reciprocal times with denominators 2 through \(N\), then check the remaining pairs by integer residues. A candidate \(a/q\) is accepted only when \(N\min(x,q-x)\ge q\) for each magnitude, with \(x=av\bmod q\). The bounds on \(b,c\) apply to the actual clock before an interior profile is enlarged for verification.

| \(N\) | Red zero | Interior profile | Red \(N-2\) |
|---:|---:|---:|---:|
| 11 | 102 | 45 | 365 |
| 12 | 120 | 104 | analytic |
| 13 | 94 | 35 | analytic |
| 14 | 39 | 50 | analytic |
| 15 | 162 | 35 | analytic |
| 16 | 30 | 40 | analytic |

These are the 1,221 profile/pair checks left after the reciprocal tests. Every pair receives an exact witness with denominator at most 43. The script attempts denominators up to 64 and raises an exception on any uncovered pair.

## An unrestricted hand is red

Call its speed \(w\) and put \(d=|z-w|\ge1\). Interchanging \(w,z\) covers the other free hand. Assume \(N\ge11\).

**The hole and adjacent speeds.** If \(w=N-3\) or \(w=-1\), its fixed magnitudes are contained in \(\{1,\ldots,N-3,N-1\}\). Apply the old LR7 result with total \(N\), red zero and added speed \(-d\). Taking a negative speed also works when \(d\) duplicates a fixed magnitude. If \(w=N-1\), the magnitudes are \(1,3,4,\ldots,N-1\). Use \(1/N\) unless \(N\mid d\). Otherwise take \(t=1/2+s\) with
\[
 1/(4N)\le s\le(N-2)/[2N(N-1)].
\]
Each fixed even magnitude is at least 4 and its phase shift lies between \(1/N\) and \(1/2-1/N\). Each odd magnitude starts at the antipode and shifts by at most \(1/2-1/N\). This interval has length \((N-3)/[4N(N-1)]\ge2/N^2\) for \(N\ge11\). Since \(d\ge N\), it contains a safe point for \(d\).

**A free red outside the core by \(a\ge2\).** Its fixed relative magnitudes lie in the band \([a,a+D]\), with one omission. The whole band is safe throughout
\[
 I=[1/(Na),(N-1)/(N(a+D))].
\]
If \(d\ge a+D\), its image of \(I\) has length at least \(2/N\), since \(D(a-1)\ge2a\). If \((a+D)/(N-1)\le d\le a+D\), the right endpoint of \(I\) clears \(d\).

If \(2\le d<(a+D)/(N-1)\), then \(a\ge(N-1)(d-1)+2\). Set \(M=2a+D\) and \(x=M/N\). Choose an odd integer \(\ell\) in
\[
 [x/d,\min(x,(N-1)x/d)].
\]
For \(d\le N-1\) this contains \([x/2,x]\), which contains an odd integer since \(x\ge3\). For \(d\ge N\) we have \(x/d>1\) by the lower bound for \(a\), and the displayed interval has length \((N-2)x/d>2\). At \(t=\ell/M\), the midpoint speed \(a+D/2\) has phase exactly half a turn. Since \(t\le1/N\), every speed in the band is within \(D/(2N)=1/2-1/N\) of that midpoint on the dial. The choice of \(\ell\) simultaneously gives \(dt\in[1/N,1-1/N]\).

For example, take \(N=20\), \(w=-101\), and \(z=-103\). At \(t=7/220\) the midpoint speed 110 has completed three and a half turns. All fixed hands are at least \(47/220\) from red, and the second free hand is \(7/110\) away. Each exceeds \(1/20\).

Finally suppose \(d=1\). For \(a\ge3\) use \(t=1/2+1/(Na)\). Every fixed magnitude shifts by between \(1/N\) and \(1/2-1/N\) from its phase of zero or a half, since \((N-4)a\ge2(N-2)\). The unit speed is clear as well. For \(a=2\), the combined magnitudes are \(1,\ldots,N\) with a single omission. At \(w=-2\) the omission is \(N-1\), so use \(1/(N-1)\). At \(w=N\) the omission is 3, so use \(1/3+1/(6N)\). Every remaining multiple of 3 is at least 6 and moves by between \(1/N\) and \(1/6\). Every nonmultiple begins at distance \(1/3\) and moves by at most \(1/6\). This exhausts the choices for the free red.

## Scope and next question

Both added speeds may vary independently, including on opposite sides of the core. This argument establishes separate qualifying times for every red under the stated core hypothesis. Which parts survive if a different interior speed is omitted? That change tests whether the argument exploits the precise hole or a more general relation among speeds.

The public [two-insertion argument by Cinna Davis](https://itsdavis.com/solved-conjectures/results/lonely-runner-two-insertions/proof/) gives an alternative treatment of the interior fixed roles and also develops the interval-length and divisibility methods used here. [Pandey](https://dml.cz/handle/10338.dmlcz/140683) studies arithmetic progressions, and [Zhang](https://arxiv.org/abs/2608.13599) studies tight instances under one- and two-entry modifications. The exact relationship to existing results and external review of this candidate remain open.
