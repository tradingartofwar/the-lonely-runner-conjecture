"""Exact limits and a replacement for disjoint candidate times at clearance 1/17.

The four time lists and two integer weight vectors are explicit certificates.
No optimization software or external data needed to replay. Run with Python 3.9+.
"""
from fractions import Fraction


N = 17
PAIR = (1, 2)


def times(text):
    return tuple(Fraction(value) for value in text.split())


DISJOINT_30 = times("11/34 1/16 1/17 12/31 9/34 3/32 7/31 4/31 1/12 "
                    "5/31 14/33 13/32 1/14 8/33 1/10")
DISJOINT_31 = times("1/16 1/17 7/33 5/33 1/11 10/33 1/12 4/33 14/33 "
                    "13/33 8/33 1/15 11/34 1/9")
DISJOINT_33 = times("1/17 19/39 13/40 9/34 13/34 1/12 5/34 1/14 7/34 "
                    "1/16 1/34 17/47 5/44 1/10 4/31")

# For 1 and 2 as fixed opponents, every one of these 29 distinct times is safe.
# Each speed 1..31 blocks at most two.
DOUBLE_31 = times("1/11 1/12 5/12 1/15 2/15 1/16 3/16 1/17 2/17 5/29 "
                  "8/31 4/33 33/272 5/33 7/33 18/85 8/33 10/33 13/33 "
                  "67/170 14/33 101/238 11/34 13/34 13/38 4/43 14/47 "
                  "11/50 86/391")

# Weights are indexed by v-1; strict blocker sets have total weight >=4 or >=5.
WEIGHTS_31 = (0, 0, 3, 2, 3, 1, 3, 2, 4, 3, 4, 4, 4, 3, 3, 4, 4,
              0, 1, 0, 0, 0, 1, 0, 2, 1, 1, 1, 2, 1, 1)
WEIGHTS_34 = (2, 3, 2, 3, 2, 3, 2, 3, 2, 3, 2, 3, 2, 3, 2, 3, 1,
              2, 1, 2, 1, 2, 1, 2, 1, 3, 1, 2, 1, 3, 1, 2, 1, 4)


def blocked(speed, time):
    residue = (speed * time.numerator) % time.denominator
    return N * min(residue, time.denominator - residue) < time.denominator


def check_time_list(points, maximum, fixed, expected_count, capacity):
    assert len(points) == len(set(points)) == expected_count
    assert all(0 <= t <= Fraction(1, 2) for t in points)
    assert all(not blocked(v, t) for t in points for v in fixed)
    load = [sum(blocked(v, t) for t in points) for v in range(1, maximum + 1)]
    assert max(load) == capacity
    return max(load)


def half_period_cells(speeds):
    """The strict blocker set is constant inside each cell; endpoints are separate."""
    half = Fraction(1, 2)
    ends = {Fraction(0), half}
    for v in speeds:
        for lap in range(v // 2 + 2):
            for side in (-1, 1):
                end = Fraction(N * lap + side, N * v)
                if 0 < end < half:
                    ends.add(end)
    ends = sorted(ends)
    return ends + [(a+b) / 2 for a, b in zip(ends, ends[1:])]


def check_weight_cover(weights, fixed, required, total):
    assert sum(weights) == total and min(weights) >= 0
    speeds = range(1, len(weights) + 1)
    cells = half_period_cells(set(speeds) | set(fixed))
    admissible = [t for t in cells if all(not blocked(v, t) for v in fixed)]
    lowest = min(sum(w for v,w in enumerate(weights, start=1) if blocked(v, t))
                 for t in admissible)
    assert lowest == required
    print(f"1..{len(weights)}; fixed={fixed}; {len(cells)} cells/endpoints, "
          f"{len(admissible)} admissible, minimum blocker weight {lowest}, total {total}")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so that certificate checks are enabled.")
    check_time_list(DISJOINT_30, 30, PAIR, 15, 1)
    check_time_list(DISJOINT_31, 31, PAIR, 14, 1)
    check_time_list(DOUBLE_31, 31, PAIR, 29, 2)
    check_weight_cover(WEIGHTS_31, PAIR, 4, 58)
    check_time_list(DISJOINT_33, 33, (38, 45), 15, 1)
    check_weight_cover(WEIGHTS_34, (), 5, 71)
    print("Verified disjoint menus at 30, 31, 33 and a 29-time capacity-two menu at 31.")


if __name__ == "__main__":
    main()
