"""Verify Session 10's four- and seven-hand calculations using exact fractions."""

from fractions import Fraction
from itertools import combinations


def distances(speeds, time):
    return tuple(min((d * time) % 1, (-d * time) % 1) for d in speeds)


def best_on_grid(speeds, denominator):
    return max(
        min(distances(speeds, Fraction(j, denominator)))
        for j in range(denominator)
    )


def main():
    small = (1, 2, 4)
    assert distances(small, Fraction(1, 3)) == (Fraction(1, 3),) * 3
    assert all((a + 2) % 3 == 0 for a in (1, 4))

    speeds = (1, 4, 5, 6, 7, 11)
    ruler = Fraction(1, 7)
    for time, expected in [(Fraction(1, 6), [6]), (Fraction(1, 7), [7])]:
        blockers = [
            speed for speed, gap in zip(speeds, distances(speeds, time))
            if gap < ruler
        ]
        assert blockers == expected

    winning_pairs = []
    for a, b in combinations(speeds, 2):
        gap = best_on_grid(speeds, a + b)
        print(f"{a:2} + {b:2}   best clearance {gap}")
        if gap >= ruler:
            winning_pairs.append((a, b))
    assert winning_pairs == [(6, 7)]

    bad_ticks = [
        [j for j in range(1, 7) if min(distances((d,), Fraction(j, 13))) < ruler]
        for d in speeds
    ]
    assert bad_ticks == [[1], [3], [5], [2], [2], [6]]
    assert distances(speeds, Fraction(4, 13)) == tuple(
        Fraction(k, 13) for k in (4, 3, 6, 2, 2, 5)
    )


if __name__ == "__main__":
    main()
