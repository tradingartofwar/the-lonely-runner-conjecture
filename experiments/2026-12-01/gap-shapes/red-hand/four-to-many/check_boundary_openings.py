"""Exact tests of pinned contacts, mirror failure and the bounded tight-clock census."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


def ticks(x, q):
    return min(x % q, (-x) % q)


def coprime_schedule(n, d, e, other):
    g = gcd(d, e)
    u, v = d // g, e // g
    if (u + v) % n:
        return 0
    c = pow(u, -1, n)
    denominator = n * g
    periods = [g // gcd(g, b) for b in other]
    if any(gcd(a, b) > 1 for a, b in combinations(periods, 2)):
        raise ValueError("noncoprime blocker periods")
    count = Fraction(g)
    for b, period in zip(other, periods):
        good = sum(n * ticks(b * (n*l + c), denominator) >= denominator
                   for l in range(period))
        count *= Fraction(good, period)
    assert count.denominator == 1
    return int(count)


def direct_pins(n, d, e, others):
    # Independent numerator enumeration on a common endpoint grid.
    q = n * gcd(d, e)
    return [a for a in range(q) if n * (d*a % q) == q
            and n * (-e*a % q) == q
            and all(n * ticks(b*a, q) >= q for b in others)]


def pinning_checks():
    count = 0
    compatible = 0
    for n in range(4, 10):
        for d, e in combinations(range(1, 45), 2):
            g = gcd(d, e)
            assert bool(direct_pins(n, d, e, [])) == ((d+e) % (n*g) == 0)
            for others in ((1, 2), (3, 6), (5, 14)):
                if gcd(*(g // gcd(g, b) for b in others)) != 1:
                    continue
                found = direct_pins(n, d, e, others)
                assert coprime_schedule(n, d, e, others) == len(found)
                compatible += int(bool(found))
                count += 1
    assert coprime_schedule(6, 35, 175, (42, 5, 70)) == 20
    assert 13 in direct_pins(6, 35, 175, (42, 5, 70))
    assert not direct_pins(6, 2, 10, (1, 5, 6))
    assert len(direct_pins(6, 2, 10, (1,))) == len(direct_pins(6, 2, 10, (5,))) == 1
    ds = (1, 2, 5, 6, 10)
    eligible = [(d, e) for d, e in combinations(ds, 2) if (d+e) % (6*gcd(d,e)) == 0]
    assert eligible == [(1,5), (2,10)]
    assert all(not direct_pins(6, d, e, [b for b in ds if b not in (d, e)])
               for d, e in eligible)
    assert min(ticks(b, 4) for b in ds) == 1
    # Direct all-hand tests for the scalable construction without enumerating g times.
    primes = (17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
    for n in range(4, 14):
        ps = primes[:n-3]
        g = prod(ps)
        ds = (g, (n-1)*g, *(n*(g//p) for p in ps))
        modulus = n*g
        l = 0
        for b, p in zip(ds[2:], ps):
            residue = next(i for i in range(p) if n*ticks(b*(n*i+1), modulus) >= modulus)
            factor = g//p
            l += residue*factor*pow(factor, -1, p)
        assert min(n * ticks(b*(n*l+1), modulus) for b in ds) == modulus
    print(f"{count:,} pinning comparisons, {compatible:,} with survivors; CRT examples passed.")


def common_period_checks():
    for n in range(4, 18):
        r = n-3
        limit = 16*r*r
        base = 2*limit+3
        g = n*base**r+1
        l = (g//2-1)*pow(n, -1, g) % g
        numerator = n*l+1
        denominator = n*g
        others = [n*base**i+n*g*(7+i*i) for i in range(r)]
        assert all(g//gcd(g, b) == g for b in others)
        assert all(n*ticks(numerator*b, denominator) > denominator for b in others)
        assert n*ticks(g*numerator, denominator) == denominator
        assert n*ticks((n-1)*g*numerator, denominator) == denominator
        assert limit*sum(base**i for i in range(r)) < g
    # Directly test the contrapositive on three types of finite slices.
    # A found incompatible relation makes the certificate inconclusive.
    cases = [ (5, 10007, (5, 5*131)), (5, 17, (3, 88)), (5, 2, (1, 5)) ]
    for n, g, others in cases:
        limit = 16*len(others)**2
        bad_mode = any(
            total % g == 0 and (2*(total//g) - n*sum(m)) % (2*n) != 0
            for m in product(range(-limit, limit+1), repeat=len(others))
            for total in [sum(a*b for a,b in zip(m,others))]
        )
        strict_witness = any(all(n*ticks(b*(n*l+1), n*g) > n*g for b in others)
                             for l in range(g))
        assert bad_mode or strict_witness
        if g == 10007:
            assert not bad_mode and strict_witness
        if g == 2:
            assert bad_mode and not strict_witness
    print("Common-period exact contacts passed at 4 through 17 hands.")


def census(n, cap):
    """All possible maxima are on denominators <=2*cap. Mirrors are equivalent."""
    times = sorted({Fraction(a, q) for q in range(2, 2*cap+1)
                    for a in range(1, q//2+1)})
    strict, weak, active = [], [], []
    for d in range(1, cap+1):
        larger = equal = 0
        for index, t in enumerate(times):
            q = t.denominator
            gap = n*ticks(d*t.numerator, q)
            if gap > q:
                larger |= 1 << index
            elif gap == q:
                equal |= 1 << index
        strict.append(larger)
        weak.append(larger | equal)
        active.append(equal)

    def intersection(indices, masks):
        bits = masks[indices[0]]
        for i in indices[1:]:
            bits &= masks[i]
            if not bits:
                break
        return bits

    total = tight = simple = crowded = 0
    for ds in combinations(range(1, cap+1), n-1):
        if gcd(*ds) != 1:
            continue
        total += 1
        indices = [d-1 for d in ds]
        if intersection(indices, strict):
            continue
        winners = intersection(indices, weak)
        assert winners, ("below one ruler", ds)
        tight += 1
        sizes = []
        while winners:
            bit = winners & -winners
            winners -= bit
            sizes.append(sum(bool(active[i] & bit) for i in indices))
        simple += int(2 in sizes)
        crowded += int(max(sizes) >= 3)
    return total, tight, simple, crowded


def mirror_example():
    ds = (1, 4, 5, 6, 7, 11, 13)
    points = sorted({Fraction(a, q) for q in range(2, 27) for a in range(1, q)})
    rho = Fraction(1, 8)
    def gap(d, t):
        return min((d*t) % 1, (-d*t) % 1)
    assert [t for t in points if min(gap(d,t) for d in ds) >= rho] == [
        Fraction(i, 8) for i in (1, 3, 5, 7)]
    eps = Fraction(1, 16)
    new = (1, 4, 5+eps, 6, 7, 11, 13-eps)
    assert min(gap(d, rho) for d in new) == rho
    # Verify the linear branches on whole neighborhoods and their incompatible time bounds.
    width = Fraction(1, 256)
    for s, rising, falling in [(3*rho, 11, 5+eps), (5*rho, 13-eps, 11)]:
        lo, hi = s-width, s+width
        assert 0 < (rising*lo) % 1 < (rising*hi) % 1 < Fraction(1, 2)
        assert Fraction(1, 2) < (falling*lo) % 1 < (falling*hi) % 1 < 1
        lower = (rising*s//1 + rho)/rising
        upper = (falling*s//1 + 1-rho)/falling
        assert lower > upper


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    pinning_checks()
    common_period_checks()
    mirror_example()
    totals = tuple(map(sum, zip(*(census(n, n+8) for n in range(4, 13)))))
    assert totals == (352572, 13, 13, 1)
    print("Primitive lineups, tight, some simple contact, some crowded contact:", totals)
