"""What do the grid times with few possible blockers force on their own?

The budget is 16 opponent magnitudes. The ruler is 1/17 on a 289-tick grid.
Run with Python 3.10+ and assertions enabled.
"""
from functools import reduce
from itertools import combinations
from operator import and_


def mask(labels):
    return sum(1 << (v - 1) for v in labels)


def grid(maximum):
    return {j: mask(v for v in range(1, maximum + 1)
                    if min(v*j % 289, (-v*j) % 289) < 17)
            for j in range(1, 145)}


def minimal(rows):
    out = []
    for r in sorted(set(rows), key=lambda x: (x.bit_count(), x)):
        if all((r & s) != s for s in out):
            out.append(r)
    return tuple(out)


def covers_up_to_budget(rows, budget=16):
    """List first-completed covers. Verify every leaf uses the full budget."""
    out = []
    def visit(rows, chosen, left):
        if not rows:
            # Guarantees returning minimal branches omits no feasible superset.
            assert left == 0
            out.append(chosen)
            return
        if left == 0 or not rows[0]:
            return
        used = needed = 0
        for r in rows:
            if not r & used:
                used |= r
                needed += 1
        if needed > left:
            return
        choices = rows[0]
        excluded = 0
        while choices:
            v = choices & -choices
            choices ^= v
            child = tuple(sorted((r & ~excluded for r in rows if not r & v), key=int.bit_count))
            visit(child, chosen | v, left - 1)
            excluded |= v
    visit(minimal(rows), 0, budget)
    assert len(set(out)) == len(out)
    return out


def verify():
    if not __debug__:
        raise RuntimeError("Run without -O to enable certificate checks.")
    ticks = grid(33)
    sparse = covers_up_to_budget([r for r in ticks.values() if r.bit_count() <= 3])
    assert len(sparse) == 290 and reduce(and_, sparse) == mask([17])

    # Any further tick contains an inclusion-minimal blocker set. Replacing
    # it with that smaller requirement can only strengthen its deductions.
    larger = [r for r in minimal(ticks.values()) if r.bit_count() > 3]
    def lineups_where(condition):
        return sum(1 << i for i, s in enumerate(sparse) if condition(s))
    hits = {r: lineups_where(lambda s: s & r) for r in larger}
    omissions = [lineups_where(lambda s: not s & mask([v])) for v in range(1, 34) if v != 17]
    for triple in combinations(larger, 3):
        eligible = reduce(and_, (hits[r] for r in triple))
        assert all(eligible & omits for omits in omissions)
    four = [ticks[j] for j in (12, 63, 75, 130)]
    remaining = [s for s in sparse if all(s & row for row in four)]
    assert remaining and reduce(and_, remaining) & mask([6])
    print("Through magnitude 33, three further ticks cannot force another individual magnitude.")
    print("Four particular ticks force magnitude 6 in addition to 17.")

    ticks = grid(36)
    sparse = covers_up_to_budget([r for r in ticks.values() if r.bit_count() <= 4])
    assert len(sparse) == 26 and reduce(and_, sparse) == mask([6, 19, 22, 25])
    for v, j, expected in [(10, 88, 4), (26, 140, 8)]:
        omits = [s for s in sparse if not s & mask([v])]
        assert len(omits) == expected and all(not s & ticks[j] for s in omits)
        # There is even a lineup that misses only this reflected grid moment.
        assert any({k for k, r in ticks.items() if not r & s} == {j} for s in omits)
    remaining = [s for s in sparse if s & ticks[88] and s & ticks[140]]
    assert len(remaining) == 14
    assert reduce(and_, remaining) == mask([6, 10, 19, 22, 25, 26])
    assert all(all(r & s for r in ticks.values()) for s in remaining)
    print("Through magnitude 36, 26 hypothetical lineups cover every tick with at most four blockers.")
    print("Ticks 88 and 140 together yield exactly the 14 real grid covers.")


if __name__ == "__main__":
    verify()
