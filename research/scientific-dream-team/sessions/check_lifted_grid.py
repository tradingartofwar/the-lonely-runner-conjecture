"""Construct a time for a seven-hand clock with the six named residues mod 28."""
import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import product

# The first role is an anchor, invertible on every grid 28 * 2**k.
ROLES = (3, 4, 24, 11, 14, 10)
TARGET = Fraction(157, 896)


def ticks_from_red(speed, numerator, denominator):
    phase = speed * numerator % denominator
    return min(phase, denominator - phase)


@lru_cache(None)
def safe_mask(denominator, speed, target):
    return sum(1 << j for j in range(1, denominator // 2 + 1)
               if ticks_from_red(speed, j, denominator) * target.denominator
               >= target.numerator * denominator)


def grid_works(speeds, denominator, target):
    mask = safe_mask(denominator, speeds[0], target)
    for speed in speeds[1:]:
        mask &= safe_mask(denominator, speed, target)
    return bool(mask)


def certify(target):
    denominator = 28
    assert not grid_works(ROLES, denominator, target)
    failures = [ROLES]
    counts = [1]
    tested = 1
    for _ in range(5):
        refined = 2 * denominator
        next_failures = []
        for row in failures:
            for tail in product(*[(s, s + denominator) for s in row[1:]]):
                child = (3, *tail)
                if not grid_works(child, refined, target):
                    next_failures.append(child)
                tested += 1
        failures = next_failures
        counts.append(len(failures))
        denominator = refined
    return counts, tested


def tighten_to_cell(speeds, sample):
    """Optimize clearance while each hand stays in its current revolution."""
    turns = [(d, int(d * sample)) for d in speeds]
    candidates = []
    for u, k in turns:
        for v, m in turns:
            gap = Fraction(u * (m + 1) - v * k, u + v)
            when = Fraction(k + m + 1, u + v)
            candidates.append((gap, when, u, v))
    gap, when, u, v = min(candidates)
    assert min(Fraction(ticks_from_red(d, when.numerator, when.denominator),
                        when.denominator) for d in speeds) == gap
    return when, gap, (u, v)


def witness(speeds, target=TARGET):
    if any(d <= 0 for d in speeds) or sorted(d % 28 for d in speeds) != sorted(ROLES):
        raise ValueError("Use six positive speeds with residues 4, 24, 3, 11, 14, 10 modulo 28.")
    for q in (28, 56, 112, 224, 448, 896):
        gaps = [min(ticks_from_red(d, j, q) for d in speeds)
                for j in range(q // 2 + 1)]
        best = max(gaps)
        if Fraction(best, q) >= target:
            sample = Fraction(gaps.index(best), q)
            when, gap, pair = tighten_to_cell(speeds, sample)
            return q, sample, when, gap, pair
    raise AssertionError("The certificate guarantees a tick for the stated target.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("speeds", type=int, nargs="*")
    args = parser.parse_args()
    if args.speeds:
        print("grid, sample, time, clearance, limiting speeds:", witness(args.speeds))
        return
    for target, missed, tests in (
            (Fraction(4, 23), [1, 8, 56, 16, 8, 0], 2849),
            (TARGET, [1, 8, 56, 16, 16, 0], 3105)):
        assert certify(target) == (missed, tests)
        print(f"{target}: unresolved rows {missed}; {tests} rows checked.")
    seed = (4, 24, 3, 11, 14, 10)
    assert witness(seed) == (224, Fraction(5, 32), Fraction(3, 19), Fraction(4, 19), (14, 24))
    final_level = (172, 248, 3, 403, 14, 262)
    assert witness(final_level, Fraction(4, 23))[0] == 896
    assert max(min(ticks_from_red(d, j, 448) for d in final_level)
               for j in range(449)) == 76
    sharp_grid = (1544, 276, 3, 403, 462, 710)
    assert max(min(ticks_from_red(d, j, 896) for d in sharp_grid)
               for j in range(897)) == 157
    assert witness(sharp_grid)[2:4] == (Fraction(109, 865), Fraction(188, 865))
    print("Seed, final-level necessity and sharp grid example passed.")


if __name__ == "__main__":
    main()
