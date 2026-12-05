"""Three ticks that force a chosen speed class, for the ruler 1/N on N² ticks.

Theorem. Let N be even with N>=4, or odd with N>=9. Exclude speeds congruent
to 0 modulo N², which block every tick. For any invertible speed a, two hands
that block all three ticks a^{-1}{1,k,k+1} must include a hand of speed ±a
modulo N², where k=ceil(N/2). For two distinct invertible sign classes a,b,
two hands block a suitable set of at most five ticks iff they have classes a,b.

Proof. Work first with a=1 and write q=N². To block tick j means that jx
has a representative between -(N-1) and N-1 modulo q. Each of the three
ticks is blocked by x=1. Show every other nonzero sign class blocks at most
one. If tick 1 is blocked, choose 1<=x<=N-1 by reflection. For j=k,k+1,
jx <= (k+1)(N-1) <= (N-1)² < q-(N-1). Thus blocking j requires jx<N.
Since 2k>=N, this forces x=1.

If ticks k and k+1 are blocked, subtract their signed residues. By reflection
their difference represents x with 1<=x<=2N-2. For even N, kx<=N(N-1),
so it cannot be within N-1 of q. It must be <N, hence x=1. For odd N>=9,
assume x>=2. Then kx>=N+1 and kx<q, so blocking k requires
kx>=q-N+1. At x=2N-4 the product is q-N-2, leaving just x=2N-3,2N-2.
Their products with k+1 are q+(3N-9)/2 and q+2N-3, respectively. Both
offsets are >=N and <q/2, contradicting blockage at k+1.

Multiplying ticks by a^{-1} reduces any speed to its quotient by a modulo q.
Two hands covering three ticks require one hand to cover at least two. Thus
it must be ±a. Since a differs from ±b it spoils at most one of the three
ticks for b. Add two ticks from b's triple which a leaves clear. The second
hand must spoil both of them, so its class is ±b. Conversely the specified
pair spoils all five. Taking both full triples also works.
For an explicit choice of the two extra ticks without filtering, choose
a/b congruent to 2N+1 modulo q, which is a unit. Use the three ticks for a
and the two ticks b^{-1}{1,N-1}. The latter two can be jointly blocked only
by ±b: for 1<=x<=N-1, (N-1)x<q-(N-1), and a joint block forces x=1.
The forced class a is clear at both of these ticks, since 2N+1 and
(2N+1)(N-1)=2q-N-1 both have cyclic distance >=N. Thus the remaining hand
must have class b. The prescribed pair indeed covers all the tests.

For a fixed old clock the tests can be used as red openings when its other
hands are clear there. Different chosen pairs may require different test ticks.
"""
from itertools import combinations
from math import gcd


def tick_triple(n, target):
    if n < 4 or (n % 2 and n < 9):
        raise ValueError("Use even N >= 4 or odd N >= 9.")
    q = n*n
    inverse = pow(target, -1, q)
    k = (n+1)//2
    return tuple(t*inverse % q for t in (1, k, k+1))


def blocked(n, speed, tick):
    q = n*n
    return min(speed*tick % q, (-speed*tick) % q) < n


def pair_test(n, a, b):
    """Return a determining set for two different invertible sign classes."""
    q = n*n
    if (a-b) % q == 0 or (a+b) % q == 0:
        raise ValueError("The target sign classes must differ.")
    first = tick_triple(n, a)
    available = [j for j in tick_triple(n, b) if not blocked(n, a, j)]
    return (*first, *available[:2])


def verify():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    # Exhaust the sign classes for small N. The arithmetic proof covers all N.
    for n in range(4, 61):
        if n in (5, 7):
            continue
        q = n*n
        for a in (1, n-1, n+1):
            triple = tick_triple(n, a)
            overlaps = {v for v in range(1, q//2 + 1)
                        if sum(blocked(n, v, j) for j in triple) >= 2}
            assert overlaps == {a}
            assert all(blocked(n, a, j) for j in triple)
        # Check the construction for multiple pairs of distinct unit classes.
        for a, b in ((1, n-1), (n-1, n+1), (1, n+1)):
            five = pair_test(n, a, b)
            assert len(five) == 5
            assert all(not blocked(n, a, j) for j in five[-2:])
            assert {v for v in range(1, q//2+1)
                    if all(blocked(n, v, j) for j in five[-2:])} == {b}
    # The small odd exclusions are genuine for this choice of three ticks.
    for n, witness in [(5, 7), (7, 11)]:
        k = (n+1)//2
        assert blocked(n, witness, k) and blocked(n, witness, k+1)
    n = 17
    a, b = 26, 29
    tests = set(tick_triple(n, a)) | set(tick_triple(n, b))
    assert all(any(blocked(n, v, j) for v in (a,b)) for j in tests)
    def signed(j):
        return min(j, n*n-j)
    tests = set(map(signed, tests))
    assert tests == {10, 33, 90, 100, 133}
    survivors = [(v,w) for v,w in combinations(range(1,145),2)
                 if all(blocked(n,v,j) or blocked(n,w,j) for j in tests)]
    assert survivors == [(a,b)]
    for n in range(4, 61):
        if n in (5, 7):
            continue
        q = n*n
        b = n+1
        a = b*(2*n+1) % q
        pair = (pow(b, -1, q), (n-1)*pow(b, -1, q) % q)
        assert all(not blocked(n, a, j) for j in pair)
        assert {v for v in range(1, q//2+1) if all(blocked(n, v, j) for j in pair)} == {b}
        assert all(any(blocked(n, v, j) for v in (a,b)) for j in (*tick_triple(n,a), *pair))

    # A large clock uses the same arithmetic and constant-size list.
    n = 1_000_000
    a, b = 3, 7
    test_sets = [tick_triple(n, v) for v in (a,b)]
    assert len(pair_test(n, a, b)) == 5
    assert gcd(a*b, n*n) == 1
    assert all(all(blocked(n, v, j) for j in triple)
               for v, triple in zip((a,b), test_sets))
    print("Three-tick tests checked for N through 60, including the small odd failures.")
    print("N=17: the combined test for classes 26 and 29 uses five reflected ticks.")
    print("N=1,000,000: two invertible target classes produce a five-tick test.")


if __name__ == "__main__":
    verify()
