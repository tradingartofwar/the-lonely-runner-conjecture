"""Predict and independently replay lifts of one failed Lonely Runner tick."""

import argparse
from fractions import Fraction


# Design set: the second hand changes from 13 to 24.
TRAIN = [
    ("A", 11, [34, 13, 14, 4, 5, 6]),
    ("B", 11, [34, 24, 14, 4, 5, 6]),
]
# Frozen before forecasting. Digits are six at a time, starting with 3.
BLOCKS = "314159 265358 979323 846264 338327 950288 419716 939937".split()


def fresh_rows():
    for index, block in enumerate(BLOCKS, start=1):
        residues = [1, 2, 3, 4, 5, 11]
        speeds = [r + 13 * int(x) for r, x in zip(residues, block)]
        yield f"F{index}", 13, [*speeds, 6, 7]


def forecast(speeds, q, p, k=1):
    """Only read the parent picture and lap counts. Return unexcluded branches."""
    n = len(speeds) + 1
    assert 0 < k < q and p in (2, 3) and 2 * p <= n
    excluded = set()
    for v in speeds:
        lap, residue = divmod(k * v, q)
        if 2 * residue > q:
            lap += 1
            residue -= q
        if n * abs(residue) >= p * q:
            continue
        if v % p == 0:
            if lap % p == 0:
                return ()
        else:
            branch = (-lap * pow(v, -1, p)) % p
            excluded.add(branch)
    return tuple(j for j in range(p) if j not in excluded)


def clearance(speeds, time):
    phases = [(v * time) % 1 for v in speeds]
    return min(min(x, 1 - x) for x in phases)


def open_ticks(speeds, denominator):
    ruler = Fraction(1, len(speeds) + 1)
    return tuple(k for k in range(denominator)
                 if clearance(speeds, Fraction(k, denominator)) >= ruler)


def describe(times):
    return ",".join(map(str, times)) if times else "-"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["forecast", "replay"])
    args = parser.parse_args()
    for name, q, speeds in [*TRAIN, *fresh_rows()]:
        print(name, "speeds", *speeds)
        if args.mode == "replay":
            assert not open_ticks(speeds, q), f"parent dial has an opening on {name}"
        for p in (2, 3):
            branches = forecast(speeds, q, p)
            times = tuple(Fraction(1 + j * q, p * q) for j in branches)
            if args.mode == "forecast":
                print(" ", p, describe(times))
                continue
            grid = open_ticks(speeds, p * q)
            actual = tuple(j for j in range(p) if 1 + j * q in grid)
            assert actual == branches, (name, p, actual, branches)
            margins = [clearance(speeds, t) for t in times]
            print(" ", p, "local", describe(times), "clearance", describe(margins),
                  "full-grid numerators", describe(grid))


if __name__ == "__main__":
    main()
