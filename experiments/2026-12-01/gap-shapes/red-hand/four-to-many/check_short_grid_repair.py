"""Exact integer checks for the claims in SHORT_GRID_REPAIR.md."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import gcd, isqrt, prod


def prime(value):
    return value >= 2 and all(value % p for p in range(2, isqrt(value) + 1))


def tick_distance(integer, modulus):
    return min(integer % modulus, -integer % modulus)


def safe(speeds, n, numerator, denominator):
    return all(n*tick_distance(numerator*d, denominator) >= denominator for d in speeds)


def repaired_time(n, q, pivot):
    a = pow(pivot, -1, q)
    return (n*pivot*a + q-n, n*pivot*q)


def check_small_clocks():
    counts = Counter()
    for n in range(3, 9):
        # Positive and negative distinct speeds can realize a repeated magnitude.
        examples = list(combinations(range(1, 14), n-1))
        examples.extend(values for values in combinations_with_replacement(range(1, 7), n-1)
                        if max(Counter(values).values()) == 2)
        for speeds in examples:
            largest = speeds[-1]
            for q in range(n+1, 2*n+1):
                if any(d % q == 0 for d in speeds):
                    continue
                k = q-n
                classes = Counter(tick_distance(d, q) for d in speeds)
                singletons = [d for d in speeds if classes[tick_distance(d,q)] == 1]
                if prime(q):
                    counts['prime grids'] += 1
                    failed = all(not safe(speeds, n, a, q) for a in range(q))
                    assert failed == (len(classes) == (q-1)//2)
                    if failed:
                        counts['blocked prime grids'] += 1
                        assert len(singletons) >= k
                        enough = [d for d in singletons if (n-k)*d >= k*largest]
                        if (n-k)*speeds[k-1] >= k*largest:
                            assert enough
                            counts['order-statistic repairs on blocked grids'] += 1
                        for d in enough:
                            assert safe(speeds, n, *repaired_time(n,q,d))
                for d in singletons:
                    if gcd(d,q) != 1:
                        continue
                    num, den = repaired_time(n,q,d)
                    works = safe(speeds, n, num, den)
                    assert n*tick_distance(d*num,den) == den
                    if (n-k)*d >= k*largest:
                        assert works
                        counts['singleton repairs'] += 1
                    if d == largest:
                        limiting = [e for e in speeds if e != d and (e+2*d) % q == 0]
                        predicted = all(k*e <= (n-k)*d for e in limiting)
                        assert works == predicted
                        counts['orientation checks'] += 1
                        if not works:
                            counts['orientation failures predicted'] += 1
    for name, total in counts.items():
        print(f'{name}: {total}')


def check_example():
    speeds = (1,3,4,5,10,12,13)
    assert all(not safe(speeds, 8, a, 11) for a in range(11))
    pivot_time = Fraction(*repaired_time(8, 11, 13))
    assert pivot_time == Fraction(57,104)
    for time, clearance in ((pivot_time, Fraction(1,8)), (Fraction(10,5+13), Fraction(2,9))):
        assert min(Fraction(tick_distance(time.numerator*d, time.denominator), time.denominator)
                   for d in speeds) == clearance
    print('Checked 8-hand example and its escaping pair.')


def make_panel(n, h):
    primes = [p for p in range(n+2, (3*n+1)//2) if prime(p)][:h]
    assert len(primes) == h and n > 4*(h+2)
    fixed = [1] + [p-1 for p in primes]
    count = n-len(fixed)-1
    slot_moduli = [n, *primes]
    residues_by_modulus = [[n-1]*count]
    for p in primes:
        present = {tick_distance(d,p) for d in fixed}
        missing = sorted(set(range(1,(p+1)//2)) - present)
        residues_by_modulus.append(missing + [1]*(count-len(missing)))
    modulus = prod(slot_moduli)
    basis = [modulus//s * pow(modulus//s,-1,s) for s in slot_moduli]
    lifts = []
    for j, residues in enumerate(zip(*residues_by_modulus)):
        representative = sum(coef*r for coef,r in zip(basis,residues)) % modulus
        lifts.append(representative + (j+1)*modulus)
    return fixed+lifts, primes


def check_panels():
    for n,h in ((32,2), (64,6), (128,10), (256,16)):
        speeds, primes = make_panel(n,h)
        assert speeds == sorted(set(speeds)) and len(speeds) == n-1 and speeds[0] == 1
        assert [1+d for d in speeds[1:h+1]] == primes
        for p in primes:
            assert all(d%p != 0 for d in speeds)
            assert all(not safe(speeds,n,a,p) for a in range(p))
        assert safe(speeds,n,1,n)
        assert all((1+x)%n == 0 for x in speeds[h+1:])
        print(f'{n}-hand CRT clock: {h} blocked anchor partners and an exact later escape.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so exact assertions are active.')
    check_small_clocks()
    check_example()
    check_panels()
