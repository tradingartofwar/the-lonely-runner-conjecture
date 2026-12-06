"""Compare two structural tests with exact threshold events on small integer clocks."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd


def distances(speeds, red):
    return tuple(sorted({abs(v - red) for v in speeds if v != red}))


def clearance(differences, t):
    q = t.denominator
    return Fraction(min(min(t.numerator * u % q, -t.numerator * u % q)
                        for u in differences), q)


def has_short_odd_relation(differences, n):
    # Bit i represents an attainable sum, with a fixed offset for negative sums.
    length = 2 * n + 1
    offset = length * max(differences)
    sums = 1 << offset
    for step in range(1, length + 1):
        new = 0
        for u in differences:
            new |= (sums << u) | (sums >> u)
        sums = new
        if step % 2 and (sums >> offset) & 1:
            return True
    return False


def singletons(differences, n):
    times = set()
    for u, v in combinations(differences, 2):
        g = gcd(u, v)
        if ((u + v) // g) % n:
            continue
        b = pow(u // g, -1, n)
        for j in range(g):
            t = Fraction(b + n * j, n * g)
            if clearance(differences, t) >= Fraction(1, n):
                times.update((t, 1 - t))
    return times


def sweep(differences, n):
    # Independent comparison. Between consecutive boundaries the safe predicate
    # is constant. Testing points separately preserves isolated openings.
    threshold = Fraction(1, n)
    boundaries = {Fraction(0), Fraction(1)}
    for u in differences:
        for k in range(u):
            boundaries.add(Fraction(n * k + 1, n * u))
            boundaries.add(Fraction(n * k + n - 1, n * u))
    times = sorted(boundaries)
    open_cells = [clearance(differences, (a + b) / 2) > threshold
                  for a, b in zip(times, times[1:])]
    isolated = {t for i, t in enumerate(times[1:-1], 1)
                if not open_cells[i - 1] and not open_cells[i]
                and clearance(differences, t) >= threshold}
    return any(open_cells), isolated


def main():
    counts = Counter()
    for n in range(4, 8):
        for others in combinations(range(1, 11), n - 1):
            clock = (0,) + others
            counts['clocks'] += 1
            for red in clock:
                d = distances(clock, red)
                odd = has_short_odd_relation(d, n)
                strict, isolated = sweep(d, n)
                assert singletons(d, n) == isolated
                assert strict or isolated
                assert odd or strict
                counts['rows'] += 1
                counts['no short odd identity'] += not odd
                counts['has an isolated opening'] += bool(isolated)
                counts['both tests succeed'] += not odd and bool(isolated)
                counts['neither test succeeds'] += odd and not isolated
                counts['only isolated openings'] += not strict
    for name, count in counts.items():
        print(f'{name}: {count}')
    endpoint = distances((0, 1, 2, 3), 0)
    middle = distances((0, 1, 2, 3), 1)
    assert singletons(endpoint, 4) == {Fraction(1, 4), Fraction(3, 4)}
    assert has_short_odd_relation(middle, 4) and not singletons(middle, 4)
    assert clearance(middle, Fraction(1, 3)) == Fraction(1, 3)
    for n in range(3, 31):
        for red in range(n):
            m = max(red, n - 1 - red)
            predicted = {Fraction(a, n) for a in range(1, n)
                         if gcd(a, n) == 1 and n - m <= pow(a, -1, n) <= m}
            assert singletons(distances(range(n), red), n) == predicted
    for red, isolated, strict in [
        (0, {1, 2, 3, 4}, False), (1, {2, 3}, True), (2, set(), True),
        (3, {2, 3}, True), (4, {1, 2, 3, 4}, False),
    ]:
        assert sweep(distances(range(5), red), 5) == (
            strict, {Fraction(a, 5) for a in isolated})
    d = tuple(range(1, 16))
    assert sweep(d, 16) == (False, {Fraction(a, 16) for a in range(1, 16, 2)})
    assert singletons(d, 16) == sweep(d, 16)[1]

    # For M=10 and N=12, 1 - 4 delta² = 899/900.
    # (899/900)^900 < 1/2 and 2K+1 < 2^(K.bit_length()+1).
    k_bound = 2 ** 20
    n = 12
    assert k_bound // 900 > (n - 1) * (k_bound.bit_length() + 1)
    base = 20 * (45 * (n - 1) * k_bound + 1)
    clock = (*range(10), base, base ** 2)
    red_zero_time = Fraction(1, 10) + Fraction(1, 2 * base) + Fraction(1, 2 * base ** 2)
    for red in clock:
        if red == 0:
            t = red_zero_time
        elif red < 10:
            t = Fraction(1, 10)
        else:
            t = Fraction(1, 2 * red)
        assert clearance(distances(clock, red), t) > Fraction(1, n)
    print("consecutive-clock formula, five-hand roles, eight odd sixteenths, and 12-hand transfer example passed")


if __name__ == '__main__':
    main()
