"""Reproduce the strict escape witnesses. Run with Python 3.9+."""
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm


def clearance(speeds, time):
    p, q = time.as_integer_ratio()
    return Fraction(min(min((p*d) % q, (-p*d) % q) for d in speeds), q)


def strict_witness(n, retained, w, q):
    """The single-spoiler certificate, with w already known to be divisible by n."""
    assert w % n == 0 and 2 <= q < n
    assert all(d % q for d in retained)
    if w % q:
        return Fraction(1, q)
    m = max(retained)
    assert (n-q)*w > q*m
    t = Fraction(1, q) + Fraction(1, q*(w+m))
    assert clearance((*retained, w), t) == Fraction(w, q*(w+m))
    return t


def handoff_ledger(n, speeds):
    """Enumerate pair sums directly, independently of the gcd eligibility formula."""
    ledger = {}
    for a, b in combinations(speeds, 2):
        q = a+b
        for p in range(q):
            if n*((p*a) % q) not in (q, (n-1)*q):
                continue
            t = Fraction(p, q)
            spoilers = tuple(d for d in speeds if n*min((d*p) % q, (-d*p) % q) < q)
            ledger[a, b, t] = spoilers
    return ledger


def check_examples():
    mission_core = (1, 4, 5, 7, 11, 13)
    eight_with_24 = mission_core+(24,)
    ledger = handoff_ledger(8, eight_with_24)
    assert {(a, b) for a, b, _ in ledger} == {(1, 7), (5, 11), (11, 13)}
    assert {t for _, _, t in ledger} == {Fraction(j, 8) for j in (1, 3, 5, 7)}
    assert set(ledger.values()) == {(24,)}
    assert clearance(eight_with_24, Fraction(38, 111)) == Fraction(8, 37)
    assert clearance(eight_with_24, Fraction(11, 32)) == Fraction(7, 32)
    for w in range(8, 1601, 8):
        t = strict_witness(8, mission_core, w, 3)
        assert clearance(mission_core+(w,), t) >= Fraction(8, 37)
    for w in range(1, 1601):
        if w % 8:
            assert clearance(mission_core+(w,), Fraction(1, 8)) == Fraction(1, 8)

    eight = (1, 2, 3, 4, 5, 7, 24)
    ledger = handoff_ledger(8, eight)
    assert {(a, b) for a, b, _ in ledger} == {(1, 7), (3, 5)}
    assert {t for _, _, t in ledger} == {Fraction(j, 8) for j in (1, 3, 5, 7)}
    assert set(ledger.values()) == {(24,)}
    assert clearance(eight, Fraction(31, 180)) == Fraction(2, 15)
    assert clearance(eight, Fraction(1, 6)) == 0

    five = (1, 2, 8, 15)
    ledger = handoff_ledger(5, five)
    assert {(a, b) for a, b, _ in ledger} == {(2, 8)}
    assert {t: s for (_, _, t), s in ledger.items()} == {
        Fraction(1, 10): (1,), Fraction(9, 10): (1,),
        Fraction(2, 5): (15,), Fraction(3, 5): (15,)}
    assert clearance(five, Fraction(5, 16)) == Fraction(5, 16)

    six = (1, 35, 36, 37, 38)
    ledger = handoff_ledger(6, six)
    assert {(a, b) for a, b, _ in ledger} == {(1, 35), (35, 37)}
    assert all(36 in s for s in ledger.values())
    assert clearance(six, Fraction(7, 39)) == Fraction(7, 39)


def check_retained_sets():
    cases = 0
    for n in range(4, 10):
        for core in combinations(range(1, n+5), n-2):
            residues = {d % n for d in core}
            if 0 in residues or not {1, n-1} <= residues:
                continue
            for q in range(2, n):
                if any(d % q == 0 for d in core):
                    continue
                if gcd(n, q)*max(core) >= n*(n-q):
                    continue
                for w in {n, 2*n, lcm(n, q), 3*lcm(n, q)} - set(core):
                    t = strict_witness(n, core, w, q)
                    assert clearance(core+(w,), t) > Fraction(1, n)
                    cases += 1
    return cases


def check_deleted_progressions():
    cases = 0
    for n in range(4, 61):
        for r in range(n//2+1, n):
            core = tuple(d for d in range(1, n) if d != r)
            for w in {n, 2*n, lcm(n, r), 7*lcm(n, r)}:
                t = strict_witness(n, core, w, r)
                assert clearance(core+(w,), t) > Fraction(1, n)
                cases += 1
    return cases


def check_distributed():
    for w in range(1, 1001):
        if w % 5:
            assert clearance((1, 2, 8, w), Fraction(3, 5)) == Fraction(1, 5)
    for s in range(1, 201):
        w = 5*s
        speeds = (1, 2, 8, w)
        q = 1+w
        t = Fraction(1, 3) if s < 3 else Fraction(11*q//40 + 1, q)
        assert clearance(speeds, t) > Fraction(1, 5)
        ledger = handoff_ledger(5, speeds)
        assert {(a, b) for a, b, _ in ledger} == {(2, 8)}
        assert len(ledger) == 4 and all(ledger.values())
        if s % 2:
            assert set.intersection(*(set(spoilers) for spoilers in ledger.values())) == set()


def check_remote_grids():
    cutoff = 60
    for n in range(4, 61):
        # Test the witness also without the multiple that guarantees all handoffs fail.
        for k in {2, 3, n, lcm(*range(1, max(cutoff, n-3)+1))}:
            m = n*k
            speeds = (1, *range(m-1, m+n-3))
            q = m+n-3
            t = Fraction(k+1, q)
            assert len(speeds) == n-1
            assert clearance(speeds, t) == Fraction(1, n) + Fraction(3, n*q)
            if k % lcm(*range(1, n-2)):
                continue
            eligible = []
            for a, b in combinations(speeds, 2):
                g = gcd(a, b)
                if (a+b) % (n*g) == 0:
                    eligible.append((a, b))
                    assert m not in (a, b) and m % (n*g) == 0
            assert (1, m-1) in eligible
            if k % lcm(*range(1, cutoff+1)) == 0:
                assert all(m % d == 0 for d in range(1, cutoff+1))


if __name__ == "__main__":
    check_examples()
    print("Four direct ledgers, example clearances and 200 Mission Control replacements verified.")
    print(f"{check_retained_sets():,} single-spoiler parameter cases verified.")
    print(f"{check_deleted_progressions():,} one-entry replacements verified through N=60.")
    check_distributed()
    print("200 shared-blocking clocks verified, including 100 with no common spoiler.")
    check_remote_grids()
    print("Remote-grid family verified for N=4 through 60, including denominator cutoff 60.")
