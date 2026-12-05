"""Count blocking spells in determinant-one intervals. Run with Python 3.10+."""
from fractions import Fraction as F
from math import ceil, floor, gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from lonely_runner.checker import feasible_intervals

HARD = (5, 12, 19, 38, 44, 86, 93, 122, 137, 259, 312, 340, 432, 528, 630, 690, 800, 812)
GRID_CONTROL = (19, 123, 161, 332, *(1+19*j for j in range(19) if j not in (0, 1, 2, 3, 6)))


def ways(v, b, d):
    """Count nonnegative integer solutions of b*i + d*j = v, with gcd(b,d)=1."""
    first_j = v * pow(d, -1, b) % b if b > 1 else 0
    return max(0, 1 + (v // d - first_j) // b)


def endpoints(b, d):
    a = -pow(d, -1, b) % b if b > 1 else 0
    c = (1 + a*d) // b
    return F(a, b), F(c, d)


def budget(speeds, n, b, d):
    """Return a raw spell count and an upper bound on the fraction of the cell blocked."""
    spell_count = 0
    weighted = F(0)
    for v in speeds:
        count = ways(v, b, d)
        spell_count += count
        interior = count - int(v % b == 0) - int(v % d == 0)
        weighted += F(2*interior, v)
    for den in (b, d):
        endpoint_hands = [v for v in speeds if v % den == 0]
        if endpoint_hands:
            weighted += F(1, min(endpoint_hands))
    return spell_count, weighted * F(b*d, n)


def rank(speeds, n):
    return min((budget(speeds, n, b, d)[1], b, d)
               for b in range(1, n+1) for d in range(b+1, n+1) if gcd(b, d) == 1)


def check_counts():
    for n in range(3, 16):
        for b in range(1, n+1):
            for d in range(b+1, n+1):
                if gcd(b, d) != 1:
                    continue
                left, right = endpoints(b, d)
                for v in range(1, 81):
                    # Independent strict intersection test used by the Lab.
                    direct = ceil(v*right+F(1, n)) - floor(v*left-F(1, n)) - 1
                    assert ways(v, b, d) == direct


def main():
    check_counts()
    left, right = F(1, 17), F(1, 16)
    count, fraction = budget(HARD, 19, 17, 16)
    assert (count, fraction) == (19, F(4863601601, 5558327775))
    assert rank(HARD, 19) == (fraction, 16, 17)
    assert all(any(v % q == 0 for v in HARD) for q in range(2, 41))
    assert any((2*v) % 33 == 0 for v in HARD)
    witness = F(4, 67)
    assert left < witness < right
    assert min(abs(v*witness-round(v*witness)) for v in HARD) == F(9, 67)
    windows = feasible_intervals(HARD, F(1, 19))
    kept = sum(max(F(0), min(right, r)-max(left, l)) for l, r in windows)
    assert kept >= (right-left)*(1-fraction) > 0
    print("Hard control: 19 spells; budget", fraction, "of the cell; witness", witness)

    for n in (4, 19):
        speeds = tuple(range(1, n))
        assert rank(speeds, n)[0] == 1
        allowed = feasible_intervals(speeds, F(1, n))
        assert [(l, min(r, F(1, n-1))) for l, r in allowed if l <= F(1, n-1)] == [(F(1,n), F(1,n))]
    assert rank(GRID_CONTROL, 19) == (F(11842517, 9736398), 18, 19)
    assert min(F(min(2*v % 25, -2*v % 25), 25) for v in GRID_CONTROL) == F(2, 25)
    print("Equality controls at 1/4 and 1/19; bound inconclusive on the separate 361-grid control.")


if __name__ == "__main__":
    main()
