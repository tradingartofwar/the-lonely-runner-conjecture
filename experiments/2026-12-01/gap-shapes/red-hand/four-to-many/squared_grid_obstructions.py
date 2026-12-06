"""Classify the 16-speed covers of the 289-tick clock at clearance 1/17.

Run with Python 3.10+ and assertions enabled. All time and speed comparisons
use integers. A time with clearance exactly 1/17 qualifies.
"""

from fractions import Fraction


CORE = frozenset((2, 6, 8, 10, 14, 17, 18, 19, 20, 22, 25, 26, 30))
EXTRAS = ((12, 16, 31), (12, 31, 32), (23, 24, 32))
COVERS_289 = {CORE.union(extra) for extra in EXTRAS}
COVER_272_AT_34 = (1, 4, 5, 6, 7, 19, 22, 23, 25, 26, 27, 29, 30, 31, 32, 34)


def blocked(speed, tick, denominator):
    residue = (speed * tick) % denominator
    return 17 * min(residue, denominator - residue) < denominator


def bit_for(speed):
    return 1 << (speed - 1)


def grid_rows(labels, denominator):
    # j and -j have identical blockers. Tick zero is blocked by every speed.
    rows = {
        sum(bit_for(v) for v in labels if blocked(v, j, denominator))
        for j in range(1, denominator // 2 + 1)
    }
    # Hitting each inclusion-minimal row hits every row.
    minimal = []
    for row in sorted(rows, key=lambda mask: (mask.bit_count(), mask)):
        if all(row & smaller != smaller for smaller in minimal):
            minimal.append(row)
    return minimal


def enumerate_covers(labels, denominator, budget):
    """List first-completed covers. A cover with spare budget has supersets too."""
    solutions = []

    def visit(rows, chosen, remaining):
        if not rows:
            solutions.append(frozenset(v for v in labels if bit_for(v) & chosen))
            return
        if remaining == 0 or rows[0] == 0:
            return

        # Pairwise disjoint rows require distinct further labels.
        used = needed = 0
        for row in rows:
            if not used & row:
                used |= row
                needed += 1
        if needed > remaining:
            return

        # Every cover must meet this row. Partition by the first bit selected
        # in it, excluding earlier choices in this branch to avoid duplication.
        choices = rows[0]
        excluded = 0
        while choices:
            bit = choices & -choices
            choices ^= bit
            child = [row & ~excluded for row in rows if not row & bit]
            child.sort(key=int.bit_count)
            visit(child, chosen | bit, remaining - 1)
            excluded |= bit

    visit(grid_rows(labels, denominator), 0, budget)
    assert len(solutions) == len(set(solutions))
    return set(solutions)


def verify():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    labels = tuple(range(1, 34))
    assert enumerate_covers(labels, 289, 16) == COVERS_289
    assert all(len(cover) == 16 for cover in COVERS_289)
    assert all(any(blocked(v, j, 289) for v in cover)
               for cover in COVERS_289 for j in range(1, 145))
    escape_clearance = min(Fraction(min(v % 28, (-v) % 28), 28)
                           for v in frozenset.union(*COVERS_289))
    assert escape_clearance == Fraction(1, 14)
    print("289 ticks, magnitudes 1..33: exactly three covers of size at most 16.")
    print("At time 1/28 the minimum clearance across their union is 1/14.")

    # Nonzero multiples of 17 modulo 289 have one common grid signature.
    for j in range(1, 145):
        assert all(blocked(17 * k, j, 289) == (j % 17 == 0) for k in range(1, 17))
    widened = (*labels, 35)  # 34 is represented by 17 on this grid.
    assert enumerate_covers(widened, 289, 16) == COVERS_289
    print("Adding 35 yields the same three covers after identifying 34 with 17.")

    # Check the maximal range of a single common backup for this particular grid.
    # Use the actual magnitudes rather than collapsing 17 and 34.
    covers35 = enumerate_covers(range(1, 36), 289, 16)
    assert len(covers35) == 6 and all(len(s) == 16 for s in covers35)
    assert all(not blocked(v, 1, 28) for s in covers35 for v in s)
    assert min(Fraction(min(v % 28, (-v) % 28), 28)
               for v in frozenset.union(*covers35)) == Fraction(1, 14)
    covers36 = enumerate_covers(range(1, 37), 289, 16)
    assert len(covers36) == 14 and all(len(s) == 16 for s in covers36)
    # The eight new grid-covering lineups each spoil 1/28. All clear at 11/24.
    rescued = {s for s in covers36 if all(not blocked(v, 1, 28) for v in s)}
    assert rescued == covers35
    assert all(all(not blocked(v, 11, 24) for v in s) for s in covers36 - rescued)
    assert min(Fraction(min((11*v) % 24, (-11*v) % 24), 24)
               for v in frozenset.union(*(covers36 - rescued))) == Fraction(1, 12)
    # Lower bound for arbitrary real backup times. Three actual grid-covering
    # lineups between them contain 2,4,...,34. Among the 18 points 0,2t,...,
    # 34t some circular gap is at most 1/18, yielding an even relative speed
    # strictly too close for at least one of the three lineups at any time t.
    witnesses = [
        {2,6,8,10,12,14,16,17,18,19,20,22,25,26,30,31},
        {2,6,8,10,14,17,18,19,20,22,23,24,25,26,30,32},
        {1,4,6,7,10,15,16,19,22,23,25,26,28,29,34,36},
    ]
    assert all(frozenset(s) in covers36 for s in witnesses)
    assert set(range(2, 35, 2)) <= set.union(*witnesses)
    print("289 ticks, magnitudes 1..35: all six exceptional lineups clear at 1/28.")
    print("Magnitudes 1..36: exactly 14 exceptional lineups. Two backups suffice and are necessary.")

    # An actual change of one hand erases the last two reflected grid times.
    old = {2,6,8,10,12,14,18,19,20,22,25,26,31,32}
    original = old | {1, 68}
    switched = old | {30, 68}
    assert {j for j in range(289) if all(not blocked(v, j, 289) for v in original)} == {77, 212}
    assert min(min((v*77) % 289, (-v*77) % 289) for v in original) == 18
    assert all(any(blocked(v, j, 289) for v in switched) for j in range(289))
    assert all(not blocked(v, 1, 28) for v in switched)

    assert not enumerate_covers(labels, 272, 16)
    assert len(set(COVER_272_AT_34)) == 16 and max(COVER_272_AT_34) == 34
    assert all(any(blocked(v, j, 272) for v in COVER_272_AT_34)
               for j in range(1, 137))
    print("272 ticks, magnitudes 1..33: no cover of size at most 16.")
    print("Allowing magnitude 34 yields a verified 16-speed cover of the 272 ticks.")


if __name__ == "__main__":
    verify()
