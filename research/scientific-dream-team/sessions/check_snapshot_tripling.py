"""Verify the single-snapshot tripling corollary with integer phases."""
from itertools import combinations


def gap(speed, tick, denominator):
    phase = speed * tick % denominator
    return min(phase, denominator - phase)


def edge_ticks(a, b):
    # At time tick/(5a), hand a's phase in fifths is tick modulo 5.
    denominator = 5 * a
    return [tick for tick in range(denominator)
            if tick % 5 in (1, 4) and (a + b) * tick % denominator == 0]


def main():
    speeds = range(1, 41)
    choices = collisions = near_misses = 0
    for a, b in combinations(speeds, 2):
        denominator = 5 * a
        ticks = edge_ticks(a, b)
        if not ticks:
            continue
        others = [w for w in speeds if w not in (a, b)]
        spoiled = {w: {p for p in ticks if 5 * gap(w, p, denominator) < denominator}
                   for w in others}
        for u, v in combinations(others, 2):
            first, second = spoiled[u], spoiled[v]
            if not first or not second or first & second or len(first) + len(second) != len(ticks):
                continue
            choices += 1
            for p in ticks:
                winner = u if p in first else v
                clock = (a, b, u, v)
                # Scale clearance to tenths to compare exact integers without rounding.
                is_collision = gap(winner, p, denominator) == 0
                if is_collision:
                    collisions += 1
                else:
                    near_misses += 1
                    gaps = sorted(10 * gap(s, p, denominator) for s in clock)
                    assert gaps == [k * denominator for k in (1, 2, 2, 5)]
                for m in range(1, 11):
                    observed = min(10 * gap(s, m * p, denominator) for s in clock)
                    expected = 0
                    if not is_collision:
                        if m in (1, 9):
                            expected = 1
                        elif m in (3, 7):
                            expected = 3
                    assert observed == expected * denominator
    assert choices == 758 and near_misses == collisions > 0
    print(f"{choices} clock/pair choices, {near_misses} near-miss and {collisions} collision snapshots.")
    print(f"{10 * (near_misses + collisions):,} multiplier checks across both orientations.")

    six = (3, 4, 9, 20, 28)
    # Relative to the six-hand ruler, 4 and 20 exchange edges on these ticks.
    six_ticks = [p for p in range(24) if (4 * p) % 24 in (4, 20)]
    assert len(six_ticks) == 8
    for p in six_ticks:
        assert (20 * p) % 24 == (-4 * p) % 24
        assert [w for w in six if gap(w, p, 24) < 4] in ([3], [9])
        assert min(gap(w, 2 * p, 24) for w in six) == 6
        assert min(gap(w, 3 * p, 24) for w in six) == 3
    print("Six-hand control: doubling gives 1/4 and tripling gives 1/8 at all eight handoffs.")


if __name__ == "__main__":
    main()
