"""Two packings that no fourteen blocker magnitudes from 1..32 can cover.

Run with Python 3.8+. Each line describes one admissible time p/q and the
complete set of magnitudes in 1..32 strictly closer to zero than 1/17.
"""
from fractions import Fraction

COMMON = """
13/40   3 6
8/33    4 29
14/33   7 26
4/33    8 25
1/11    11 22
1/12    12 24
5/33    13 20
1/15    15 30
11/49   9 18 31
"""
FIRST = """
10/33   10 23
1/14    14 28
2/33    16 17
19/40   2 19 21
13/32   5 27 32
"""
SECOND = """
13/33   5 28
7/33    14 19
1/16    16 32
21/44   2 21 23
8/27    10 17 27
"""
EXTRA = """
17/43   5 10
1/9     9 18 27
10/31   3 28 31
7/40    6 17 23
"""


def read_rows(table):
    rows = {}
    for line in table.strip().splitlines():
        time, *speeds = line.split()
        rows[Fraction(time)] = tuple(map(int, speeds))
    return rows


def blocked(speed, time):
    p, q = time.as_integer_ratio()
    residue = (speed * p) % q
    return 17 * min(residue, q - residue) < q


def verify():
    common, first, second, extra = map(read_rows, (COMMON, FIRST, SECOND, EXTRA))
    menu = {**common, **first, **second, **extra}
    assert len(menu) == 23
    for time, speeds in menu.items():
        assert not any(blocked(speed, time) for speed in (1, 68))
        assert tuple(v for v in range(1, 33) if blocked(v, time)) == speeds
    for dedicated in (first, second):
        rows = {**common, **dedicated}
        assert len(rows) == 14
        assert sorted(v for group in rows.values() for v in group) == list(range(2, 33))

    # A fourteen-speed cover must pick exactly one element of each block in
    # each partition. Apply those equalities and the four extra inequalities.
    # x17=x32 from the two pairs with 16. Swapping 17 and 32 in the triples
    # with 27 then gives x5=x10. The first extra forces both to equal one.
    # Thus 23,28,27,17 and 32 are absent. The second extra forces 9 or 18;
    # the common triple with 31 then excludes 31. The last two extras force
    # 3 and 6, which violates the common pair (3,6).
    sharp_choices = set(range(2, 17)) - {3}
    assert {time for time, group in menu.items() if sharp_choices.isdisjoint(group)} == {Fraction(10, 31)}
    print("23 blocker sets, both fourteen-opening partitions, and sharpness verified.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to check the certificate")
    verify()
