"""Sharp weighted-union transitions for entrant pairs (1,2) and (1,68).

Files disjoint_limit.py and fractional_limit.py suffice to replay all claims.
The finite Boolean check treats old speeds as integer choices, without relaxing
them to fractional blockers. Run with Python 3.10+ and assertions enabled.
"""
from fractions import Fraction
from functools import lru_cache

from disjoint_limit import PAIR, blocked, check_weight_cover, half_period_cells, times


# Denominator eight. Total time weight is 114/8. No speed 1..32 carries more than 8/8.
TIMES_32 = times("8/17 93/272 135/527 101/476 67/442 13/34 31/68 67/221 "
                 "220/527 33/272 5/34 67/170 33/136 127/272 11/34 186/425 "
                 "118/493 33/289 84/221 50/289 5/51")
MULTIPLICITIES_32 = (8, 4, 2, 8, 4, 4, 8, 4, 8, 5, 8, 8, 3, 8, 4, 8, 3, 8, 1, 4, 4)
# Scale 26. Sum 362. Every admissible real time has blocker weight at least 26.
COVER_33 = (0, 0, 17, 13, 16, 9, 17, 13, 18, 15, 19, 21, 21, 21, 17, 21, 26,
            3, 9, 2, 5, 2, 7, 5, 8, 5, 9, 5, 10, 9, 9, 5, 5)


def blocker_rows(maximum, fixed):
    speeds = tuple(range(1, maximum+1))
    rows = set()
    for t in half_period_cells(speeds):
        if all(not blocked(v, t) for v in fixed):
            rows.add(sum(1 << (v-1) for v in speeds if blocked(v, t)))
    minimal = []
    for row in sorted(rows, key=lambda m: (bin(m).count("1"), m)):
        if all(m & row != m for m in minimal):
            minimal.append(row)
    return tuple(minimal)


@lru_cache(maxsize=None)
def can_spoil_all(rows, budget):
    """Try every way to meet the first unhit row, then recur on unhit rows."""
    if not rows:
        return True
    if budget <= 0:
        return False
    choices = rows[0]
    while choices:
        bit = choices & -choices
        choices ^= bit
        if can_spoil_all(tuple(r for r in rows if not r & bit), budget - 1):
            return True
    return False


def verify():
    if not __debug__:
        raise RuntimeError("Run without -O so certificate checks are enabled.")
    weights = MULTIPLICITIES_32
    assert len(weights) == len(TIMES_32) and len(set(TIMES_32)) == len(TIMES_32)
    assert all(weight > 0 for weight in weights)
    assert all(not blocked(v, t) for t in TIMES_32 for v in PAIR)
    worst = max(sum(w for w, t in zip(weights, TIMES_32) if blocked(v, t))
                for v in range(1,33))
    assert sum(weights) == 114 and worst == 8 and 14 * worst < sum(weights)
    print("M=32, total time weight 114, maximum blocked by one speed 8.")
    check_weight_cover(COVER_33, PAIR, required=26, total=362)
    assert Fraction(sum(COVER_33), 26) < 14 and max(COVER_33) <= 26
    rows = blocker_rows(33, PAIR)
    assert not can_spoil_all(rows, 14)
    cover = sum(1 << (v-1) for v in range(3,18))
    assert all(row & cover for row in rows)
    print("M=33, minimum integral blocking count 15;", len(rows),
          "inclusion-minimal time signatures,", can_spoil_all.cache_info().currsize,
          "Boolean subproblems.")


def verify_pair_1_68():
    # For M=31 there is enough time weight to beat 14 individual loads.
    fixed = (1, 68)
    weighted_times = times("18/289 50/153 35/102 33/136 69/170 101/238 33/272 "
                           "67/221 8/85 31/85 7/85 18/119 11/153 25/187 169/357 "
                           "137/289 101/425 188/459 86/493 13/119 42/187 18/187")
    multiplicities = (6, 5, 1, 5, 5, 6, 6, 5, 1, 5, 6, 6, 6, 6, 3, 3, 1, 1, 1, 1, 5, 1)
    assert len(weighted_times) == len(multiplicities) and sum(multiplicities) == 85
    assert all(not blocked(v, t) for v in fixed for t in weighted_times)
    assert max(sum(k for t,k in zip(weighted_times, multiplicities) if blocked(v,t))
               for v in range(1,32)) == 6

    # At M=32 every admissible real time costs at least five units of speed
    # weight, and there are just seventy in total. No individual-load proof
    # can show that fourteen chosen magnitudes leave positive time weight.
    weights = (0,2,3,3,3,2,4,2,4,3,4,3,4,3,4,4,1,0,2,1,1,1,2,2,3,1,1,2,2,1,1,1)
    assert max(weights) <= 5
    check_weight_cover(weights, fixed, required=5, total=70)

    # A small explicit collection nevertheless needs at least 15 actual speeds.
    menu = times("18/37 2/33 7/33 5/33 1/11 10/33 1/12 4/33 14/33 13/33 "
                 "1/14 8/33 1/15 1/16 17/36 13/37 2/23 11/24 7/26 1/9 4/27 2/29 "
                 "9/29 8/29 5/29 7/30 1/10 13/30 12/31 14/31 3/31 7/31 6/31 "
                 "8/31 10/31 15/32 11/32 6/19")
    assert len(set(menu)) == 38 and all(not blocked(v,t) for v in fixed for t in menu)
    rows = tuple(sorted((sum(1 << (v-1) for v in range(1,33) if blocked(v,t))
                         for t in menu), key=int.bit_count))
    assert not can_spoil_all(rows, 14)
    for t in half_period_cells(set(range(1,33)) | set(fixed)):
        assert any(blocked(v,t) for v in fixed) or any(blocked(v,t) for v in range(2,17))
    print("Pair (1,68): M=31 total 85 and individual cap 6; M=32 exact hitting count 15.")


if __name__ == "__main__":
    verify()
    verify_pair_1_68()
