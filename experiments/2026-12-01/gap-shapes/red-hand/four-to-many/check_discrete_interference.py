"""Exact discrete energy certificates and a separate replay of the contact ticks."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod

from check_frequency_handoffs import constructive, contacts, distance


# Entries (a,b) represent 2*cos(2*pi*k/N) = a + b*sqrt(2).
TWICE_COS = {
    6: [(2, 0), (1, 0), (-1, 0), (-2, 0), (-1, 0), (1, 0)],
    8: [(2, 0), (0, 1), (0, 0), (0, -1), (-2, 0), (0, -1), (0, 0), (0, 1)],
}


def energy(n, g, c, speeds, plus=None):
    """Mean squared modulus via signed frequencies, without visiting the ticks.

    Each squared factor expands as 2 - z^v - z^(-v). At index plus,
    both off-constant coefficients are +1 instead.
    """
    rational = radical = 0
    for signs in product((-1, 0, 1), repeat=len(speeds)):
        total = sum(s*v for s, v in zip(signs, speeds))
        if total % g:
            continue
        coefficient = prod(2 if s == 0 else (1 if i == plus else -1)
                           for i, s in enumerate(signs))
        a, b = TWICE_COS[n][c * (total // g) % n]
        rational += coefficient * a
        radical += coefficient * b
    assert rational % 2 == radical % 2 == 0
    return rational // 2, radical // 2


def certificate(n, g, c, speeds):
    # The first two unpinned hands are the pair used for the correction.
    u, v, *rest = speeds
    denominator = energy(n, g, c, speeds)
    waves = [energy(n, g, c, speeds, i) for i in range(len(speeds))]
    diagonal = tuple(map(sum, zip(*waves)))
    sum_energy = energy(n, g, c, rest + [u + v])
    diff_energy = energy(n, g, c, rest + [abs(u - v)])
    values = (denominator, diagonal, sum_energy, diff_energy)
    assert all(b == 0 for a, b in values)
    return tuple(a for a, b in values)


def eight_hands(lift):
    speeds = [3, 17, 2, 6, 8 + 40*lift]
    full = sorted(speeds + [5, 35])
    eligible = [(a, b) for a, b in combinations(full, 2)
                if (a + b) % (8*gcd(a, b)) == 0]
    assert eligible == [(3, 5), (5, 35)]
    assert all(any(v % d == 0 for v in full) for d in range(2, 9))
    assert not constructive(8, 5, 1, speeds)
    a, diagonal, up, down = certificate(8, 5, 1, speeds)
    assert (a, diagonal, up, down) == (20, 124, 24, 4)

    # Even deleting the lone zero-product tick from the old numerator fails.
    # Its only nonzero wave contributes 32 to the sum over the five ticks.
    sharpened = (diagonal - Fraction(32, 5)) / a
    assert sharpened > 3 and (sharpened - 3)**2 > 8
    # 2*sqrt(up*down) < 20, and 29/5 < 3 + 2*sqrt(2).
    assert 4*up*down < 20**2
    upper = Fraction(diagonal - up - down + 20, a)
    assert upper == Fraction(29, 5) and (upper - 3)**2 < 8

    assert contacts(8, 5, 1, 5, 35, speeds) == [9, 17]
    assert contacts(8, 5, 7, 35, 5, speeds) == [23, 31]
    assert not contacts(8, 1, 3, 3, 5, [2, 6, 8 + 40*lift, 17, 35])
    rows = {k: [distance(k*v, 40) for v in speeds] for k in range(1, 40, 8)}
    assert [k for k, gaps in rows.items() if 0 in gaps] == [25]
    assert rows[25] == [5, 15, 10, 10, 0]
    assert all(min(rows[k]) > 5 for k in (9, 17))
    assert min(distance(v, 10) for v in full) == 2
    if lift == 0:
        print("Unpinned order", speeds, "distances on 40 ticks", rows)


def controls():
    # A third hand touches the ruler. The corrected comparison is exact equality.
    a, diagonal, up, down = certificate(6, 1, 1, [1, 2, 3])
    assert (a, diagonal, up, down) == (12, 40, 16, 4)
    assert diagonal - (4 - 2)**2 == 3*a
    assert contacts(6, 1, 1, 7, 5, [1, 2, 3]) == [1]

    # A fully blocked schedule must still abstain, for every pairing.
    for speeds in ([1, 5, 6], [1, 6, 5], [5, 6, 1]):
        a, diagonal, up, down = certificate(6, 2, 1, speeds)
        slack = 3*a - diagonal + up + down
        assert a > 0 and (slack < 0 or slack**2 < 4*up*down)
        assert not contacts(6, 2, 1, 2, 10, speeds)


if __name__ == "__main__":
    for lift in (0, 1, 10**60 + 1):
        eight_hands(lift)
    controls()
    print("Frequency bounds, exact contacts, equality and blocked controls passed.")
