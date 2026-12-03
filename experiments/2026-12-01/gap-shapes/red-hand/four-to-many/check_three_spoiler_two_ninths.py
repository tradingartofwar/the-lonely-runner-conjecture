"""Exact finite components of THREE_SPOILER_TWO_NINTHS.md. Python 3.10+."""
import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import gcd


def distance(value, modulus):
    residue = value % modulus
    return min(residue, modulus-residue)


def direct_bad_steps(g, speed):
    """Directly read all phases. Byte j contains one Boolean for step j."""
    q = 6*g
    phase = speed % q
    advance = 6*speed % q
    bad = bytearray(g)
    for j in range(g):
        bad[j] = phase < g or phase > q-g
        phase += advance
        if phase >= q:
            phase -= q
    return int.from_bytes(bad, "little")


def rotate(mask, shift, width):
    shift %= width
    return ((mask << shift) | (mask >> (width-shift))) & ((1 << width)-1)


def bad_steps(g, speed):
    """One bit per step. Build the arithmetic progression by repeated doubling."""
    divisor = gcd(g, speed)
    period, reduced_speed = g//divisor, speed//divisor
    first = 1-period + (reduced_speed+period-1) % 6
    count = (period-1-first)//6 + 1
    inverse = pow(reduced_speed, -1, period)
    block, shift, mask = 1, inverse, 0
    while count:
        if count & 1:
            mask = rotate(mask, shift, period) | block
        block |= rotate(block, shift, period)
        shift = 2*shift % period
        count //= 2
    start = (first-reduced_speed)//6 * inverse
    one_period = rotate(mask, start, period)
    return one_period * (((1 << g)-1)//((1 << period)-1))


def partitions(g, direct=False, anchored=True):
    """Sorted triples of signed speed representatives with disjoint, nonempty coverage."""
    masks = defaultdict(list)
    if direct:
        read_mask = direct_bad_steps
        full = int.from_bytes(bytes([1])*g, "little")
    else:
        read_mask = bad_steps
        full = (1 << g)-1
    for d in range(1, 3*g+1):
        blocked = read_mask(g, d)
        if blocked and blocked != full:
            masks[blocked].append(d)
    anchors = (1, 2, 3, 6) if anchored else range(1, 3*g+1)
    triples = set()
    for u in anchors:
        if anchored and gcd(u, g) != 1:
            continue
        first = read_mask(g, u)
        if not first or first == full:
            continue
        for second, speeds in masks.items():
            if first & second:
                continue
            third = full ^ (first | second)
            if second >= third:
                continue
            for v, w in product(speeds, masks.get(third, ())):
                if anchored or gcd(g, gcd(u, gcd(v, w))) == 1:
                    triples.add(tuple(sorted((u, v, w))))
    return triples


def has_repeat(g, triple):
    q = 6*g
    return any(p % 6 in (2, 3, 4) and all(9*distance(d*p, q) >= 2*q for d in triple)
               for p in range(1, 3*g+1))


def unit_orbit(g, triple):
    q = 6*g
    return {tuple(sorted(distance(d*u, q) for d in triple))
            for u in range(1, q) if gcd(u, q) == 1}


def check_small_periods(double_check):
    cases = 0
    missed = set()
    for g in range(3, 600):
        triples = partitions(g)
        if double_check or g <= 30:
            assert triples == partitions(g, direct=True)
        if g <= 20:
            all_orbits = {t for triple in triples for t in unit_orbit(g, triple)}
            assert all_orbits == partitions(g, direct=True, anchored=False)
        cases += len(triples)
        missed.update((g, triple) for triple in triples if not has_repeat(g, triple))
    assert cases == 2495
    assert missed == {(5, (2, 6, 8)), (5, (3, 6, 9)), (5, (3, 9, 12))}
    assert (3, 9, 12) in unit_orbit(5, (3, 6, 9))
    return cases


def check_refinement(triple, modulus):
    """Independent lifts modulo the refined denominator, with both edge signs made positive."""
    def good_ticks(speed):
        return sum(1 << j for j in range(1, modulus//2+1)
                   if 9*distance(speed*j, modulus) >= 2*modulus)

    edges, *spoilers = [[good_ticks(d) for d in range(residue, modulus, 30)]
                        for residue in (5, *triple)]
    cases = 0
    for a, b in combinations_with_replacement(edges, 2):
        for u, v, w in product(*spoilers):
            assert a & b & u & v & w
            cases += 1
    return cases


def check_continuous_patterns():
    patterns = set()
    for n, k, b, c in product((1, 2, 4), (1, 2, 4), range(12), range(12)):
        spec = ((2, 0), (n, b), (k, c))
        # All boundaries are on 48ths. Odd 96ths represent every open cell.
        if any(sum(distance(m*j+8*offset, 96) < 16 for m, offset in spec) != 1
               for j in range(1, 96, 2)):
            continue
        patterns.add(tuple(sorted(spec[1:])))
        multiplier = 3 if n == k == 2 else 2
        assert all(distance(multiplier*(m+offset), 12) >= 4 for m, offset in spec)
    assert patterns == {((1, 3), (1, 9)), ((2, 4), (2, 8)), ((2, 6), (4, 6))}
    return len(patterns)


def check_large_example(g):
    # Two explicit geometries, with independent verification of the original cover.
    u = 2 if g % 6 in (1, 5) else 1
    examples = [((u, 2*g-u, 2*g+u), 3)]
    if g % 2 == 0:
        examples.append(((1, 3*g-2, 3*g-1), 2))
    for triple, multiplier in examples:
        masks = [bad_steps(g, d) for d in triple]
        assert all(masks) and sum(m.bit_count() for m in masks) == g
        assert masks[0] | masks[1] | masks[2] == (1 << g)-1
        # The phase mesh is u/(12g) + u*j/g; solve for its nearest point to 1/12.
        anchor = triple[0]
        j = ((g-anchor+6)//12)*pow(anchor, -1, g) % g
        numerator = multiplier*(1+12*j)
        assert all(9*distance(numerator*d, 6*g) >= 2*6*g for d in (g, 5*g, *triple))


def check_sharp_clock():
    speeds = (1, 3, 4, 5, 15)
    for p, only in ((1, 1), (7, 5), (13, 4)):
        assert [d for d in speeds if 6*distance(d*p, 18) < 18] == [only]
    best = max(Fraction(min(distance(d*p, q) for d in speeds), q)
               for q in {a+b for a,b in combinations(speeds, 2)}
               for p in range(1, q//2+1))
    assert best == Fraction(2, 9)
    assert min(distance(4*d, 9) for d in speeds) == 2


def check_seven_periods():
    possible = set()
    for g in range(3, 39):
        q = 7*g
        full = (1 << g)-1
        for c in range(1, 7):
            masks = defaultdict(list)
            for d in range(1, q//2+1):
                blocked = sum(1 << j for j in range(g) if distance(d*(c+7*j), q) < g)
                if 0 < blocked < full:
                    masks[blocked].append(d)
            for first, second in combinations(sorted(masks), 2):
                if first & second:
                    continue
                third = full ^ (first | second)
                if second >= third:
                    continue
                for u, v, w in product(masks[first], masks[second], masks.get(third, ())):
                    if gcd(g, gcd(u, gcd(v, w))) == 1:
                        periods = tuple(sorted(g//gcd(d, g) for d in (u, v, w)))
                        possible.add((g, periods))
    assert possible == {(3, (3, 3, 3)), (4, (2, 4, 4)), (5, (5, 5, 5)),
                        (6, (3, 6, 6)), (9, (9, 9, 9))}
    return sorted(g for g, _ in possible)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--direct", action="store_true", help="independently replay all periods using physical phases")
    args = parser.parse_args()
    print(f"{check_small_periods(args.direct):,} anchored triples for 3 <= g < 600; three misses at g=5.")
    counts = (check_refinement((2, 6, 8), 300), check_refinement((3, 6, 9), 240))
    assert counts == (55000, 18432)
    print(f"Refined-grid lift checks: {counts[0]:,} on 300ths and {counts[1]:,} on 240ths.")
    print(f"{check_continuous_patterns()} unordered continuous patterns cover every open cell exactly once.")
    for g in (600, 601, 997, 10000, 1000000):
        check_large_example(g)
    check_sharp_clock()
    print("Large-period test cases and the sharp 2/9 clock verified.")
    print(f"Seven-hand primitive active periods: {check_seven_periods()}.")
