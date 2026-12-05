"""Exact checks for ALTERNATING_SPOILERS.md. Run with Python 3.10+."""
from fractions import Fraction
from itertools import combinations
from math import ceil, gcd, prod

from check_last_blocker_handoffs import centered, full_pairs


def clearance(speeds, p, q):
    return Fraction(min(abs(centered(d*p, q)) for d in speeds), q)


def blocked_mask(n, g, c, w):
    return sum(1 << j for j in range(g) if abs(centered(w*(c+n*j), n*g)) < g)


def check_schedules():
    # Every possible unit c and every possible positive spoiler residue modulo Ng.
    schedules = 0
    splits = 0
    for n in range(7, 22):
        for g in range(1, 19):
            for c in range(1, n):
                if gcd(c, n) != 1:
                    continue
                full = (1 << g)-1
                half = {}
                for w in range(1, n*g+1):
                    mask = blocked_mask(n, g, c, w)
                    if mask == full:
                        assert w == n*g
                        continue
                    assert 2*mask.bit_count() <= g
                    if 2*mask.bit_count() == g:
                        assert g % 2 == 0 and g // gcd(g, w) == 2
                        assert mask == sum(1 << j for j in range(g) if (j % 2 == 0) == bool(mask & 1))
                        half[mask] = half.get(mask, 0)+1
                        assert all(4*abs(centered(w*p, 2*g)) == 2*g for p in range(1, 2*g, 2))
                splits += sum(count*half.get(full ^ mask, 0) for mask, count in half.items())//2
                schedules += 1
    return schedules, splits


def check_example(speeds, times, expected_spoilers):
    n = len(speeds)+1
    events = {}
    # Direct phase enumeration on pair sums independent of the schedule classification.
    for a, b in combinations(speeds, 2):
        q = a+b
        for p in range(1, q):
            if n*abs(centered(a*p, q)) == q:
                events[Fraction(p, q)] = {w for w in speeds if n*abs(centered(w*p, q)) < q}
    assert events == dict(zip(times, expected_spoilers))


def check_controls():
    times = [Fraction(p, 16) for p in (1, 7, 9, 15)]
    spoilers = [{1}, {9}, {9}, {1}]
    eight = (1, 2, 6, 9, 14, 18, 22)
    check_example(eight, times, spoilers)
    assert clearance(eight, 1, 4) == Fraction(1, 4)
    twin = (1, 2, 4, 6, 9, 14, 18)
    check_example(twin, times, spoilers)
    assert clearance(twin, 1, 4) == 0 and clearance(twin, 1, 5) == Fraction(1, 5)
    six = (3, 4, 9, 20, 28)
    assert blocked_mask(6, 4, 1, 3) == 0b0011
    assert blocked_mask(6, 4, 1, 9) == 0b1100
    assert all(clearance(six, p, 8) < Fraction(1, 6) for p in (1, 3, 5, 7))
    assert clearance(six, 1, 16) == Fraction(3, 16)


def check_all_size_family():
    for n in range(7, 201):
        b = 2*n-1
        core = [2*(1+2*n*b*j) for j in range(n-4)]
        v = n + int(n % 2 == 0)
        speeds = [1, v, 2*b, *core]
        assert len(set(speeds)) == n-1 and clearance(speeds, 1, 4) == Fraction(1, 4)
        assert full_pairs(n, speeds) == sorted(tuple(sorted((d, 2*b))) for d in core)
        times = [1, n-1, n+1, 2*n-1]
        for p, spoiler in zip(times, [1, v, v, 1]):
            assert [d for d in speeds if abs(centered(d*p, 2*n)) < 2] == [spoiler]


def check_million_family():
    n = 10**6
    b = 2*n-1
    v = n+1
    # The four handoff instants use this modulus. Check each actual retained speed.
    q = 2*n
    assert clearance((1, v, 2*b), 1, 4) == Fraction(1, 4)
    for j in range(n-4):
        a = 1+2*n*b*j
        assert gcd(a, b) == 1 and (2*a) % 4 == 2
        assert (2*a) % q == 2 and (2*b) % q == q-2
    for p, spoiler in ((1, 1), (n-1, v), (n+1, v), (2*n-1, 1)):
        assert [d for d in (1, v) if abs(centered(d*p, q)) < 2] == [spoiler]


def check_one_extra():
    for g in range(2, 25, 2):
        known = (g, 7*g, g//2, 9*g//2)
        for z in range(1, 131*g):
            if z % (2*g):
                assert any(4*abs(centered(z*p, 2*g)) >= 2*g for p in range(1, 2*g, 2))
            else:
                t = Fraction(1, 2*g)+Fraction(1, 4*(z+max(known)))
                assert clearance((*known, z), t.numerator, t.denominator) == Fraction(z, 4*(z+max(known)))


def prime_factors(n):
    factors = []
    div = 2
    while div*div <= n:
        if n % div == 0:
            factors.append(div)
            while n % div == 0:
                n //= div
        div = 3 if div == 2 else div+2
    if n > 1:
        factors.append(n)
    return factors


def density_bound(n):
    primorial = 1
    ratio = Fraction(1)
    candidate = 2
    while primorial*candidate <= n*n:
        if prime_factors(candidate) == [candidate]:
            primorial *= candidate
            ratio *= Fraction(candidate, candidate-1)
        candidate += 1
    return 2*ratio/n


def check_grid_counts():
    # Compute the bad unit counts by enumerating residues independently of the bound.
    checks = 0
    for h in range(2, 701):
        units = [p for p in range(1, h) if gcd(p, h) == 1]
        for n in (7, 8, 9, 13, 19, 30, 50, 100):
            count = sum(n*abs(centered(p, h)) <= h for p in units)
            assert Fraction(count, len(units)) <= density_bound(n)
            checks += 1
    for q in range(2, 80):
        units = [p for p in range(1, q) if gcd(p, q) == 1]
        for d in range(1, q+1):
            h = q//gcd(d, q)
            for n in (7, 8, 13):
                observed = sum(n*abs(centered(p*d, q)) <= q for p in units)
                if h == 1:
                    assert observed == len(units)
                else:
                    totient = sum(gcd(k, h) == 1 for k in range(1, h+1))
                    small = sum(gcd(k, h) == 1 for k in range(1, h//n+1))
                    assert observed*totient == 2*small*len(units)
    ratio = density_bound(10**6)
    assert ceil(1/ratio) == 76427
    # Check the exact integer boundaries for the primorial used in the million-hand result.
    assert prod((2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)) == 200560490130
    assert 200560490130 <= 10**12 < 37*200560490130
    return checks


if __name__ == '__main__':
    schedules, splits = check_schedules()
    print(f'{schedules:,} schedules and {splits:,} unordered two-spoiler covers verified.')
    check_controls()
    check_all_size_family()
    check_million_family()
    check_one_extra()
    print('Three example ledgers/controls, the extra-hand rule, and the family at N=7..200 and one million verified.')
    print(f'{check_grid_counts():,} unit-density bounds and the exact million-hand count verified.')
