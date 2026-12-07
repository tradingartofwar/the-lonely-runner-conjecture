"""Exact arithmetic checks for the frequency criterion on contact times."""
from itertools import combinations_with_replacement, product
from math import gcd


def distance(a, q):
    return min(a % q, -a % q)


def constructive(n, g, c, speeds):
    """Check resonance signs using integers only, on small examples."""
    for signs in product((-1, 0, 1), repeat=len(speeds)):
        total = sum(s*v for s, v in zip(signs, speeds))
        if total % g:
            continue
        phase = distance(c*(total//g), n)
        odd = sum(s != 0 for s in signs) % 2
        if (odd and 4*phase < n) or (not odd and 4*phase > n):
            return False
    return True


def contacts(n, g, c, outgoing, incoming, others):
    """Return the qualifying numerators over n*g for the specified orientation."""
    q = n*g
    assert len(others) == n - 3
    winners = []
    for k in range(c, q, n):
        assert k*outgoing % q == g and k*incoming % q == q-g
        gaps = [distance(k*v, q) for v in others]
        if all(d >= g for d in gaps):
            winners.append(k)
    return winners


def small_checks():
    # Exhaust all unpinned frequency residues, including repeats. Multiplying
    # every frequency by c is unnecessary here: these checks fix c=1.
    for n, limit in ((3, 6), (4, 20), (5, 25), (6, 6), (7, 3)):
        passed = 0
        for g in range(1, limit + 1):
            for others in combinations_with_replacement(range(1, n*g+1), n-3):
                if constructive(n, g, 1, others):
                    assert contacts(n, g, 1, g, (n-1)*g, others)
                    passed += 1
        print(f"N={n}: {passed} schedules passed the sign test and had an opening")


def family_checks():
    for n in range(6, 17):
        h = 2**(n-6)
        g = 5*h
        m = n//2 + 1
        core = [h, 6*h, (5*m-7)*h]
        extra = [(2*i+3)*2**i for i in range(n-6)]
        assert constructive(n, g, 1, core)
        assert all(gcd(v, h) == 2**i for i, v in enumerate(extra))
        k = contacts(n, g, 1, (n+1)*g, (n-1)*g, core + extra)
        assert k
        assert any(all(distance(a*v, n*g) > g for v in core+extra) for a in k)
    print("One member for every N from 6 through 16 passed.")


def examples():
    assert contacts(6, 5, 1, 35, 25, [1, 6, 13]) == [13, 19]
    assert contacts(6, 5, 5, 25, 35, [1, 6, 13]) == [11, 17]
    others = [8, 45, 48, 70, 84, 144]
    assert all(any(v % d == 0 for v in others + [320, 400]) for d in range(2, 10))
    assert constructive(9, 40, 1, others)
    assert contacts(9, 40, 1, 400, 320, others) == [19, 28, 109, 199, 289]
    gaps = [distance(19*v, 360) for v in others + [320, 400]]
    assert gaps == [152, 135, 168, 110, 156, 144, 40, 40]
    # This tight clock has only the named contact in this orientation.
    assert contacts(4, 1, 1, 1, 3, [2]) == [1]
    # Failure of the sufficient condition is inconclusive.
    assert not constructive(6, 2, 1, [1, 5, 6])
    assert not contacts(6, 2, 1, 2, 10, [1, 5, 6])
    assert all(6*distance(v, 4) > 4 for v in (1, 2, 5, 6, 10))
    print("Exact contacts, blocked shortlist, and strict escape controls passed.")


if __name__ == "__main__":
    examples()
    family_checks()
    small_checks()
