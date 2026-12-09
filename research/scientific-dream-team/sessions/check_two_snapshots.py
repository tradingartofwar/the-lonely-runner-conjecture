"""Reproduce Session 1 using only exact rational arithmetic."""
from fractions import Fraction as F

RULER = F(1, 5)
FIRST, SECOND = F(1, 10), F(2, 5)
ORIGINAL = (1, 2, 8, 15)
CHANGED = (1, 2, 48, 15)


def phases(speeds, time):
    return tuple((speed * time) % 1 for speed in speeds)


def distances(speeds, time):
    return tuple(min(x, 1 - x) for x in phases(speeds, time))


def handoffs(edge_speed, partner):
    # Each time the first hand is at either edge, check the other hand.
    events = {}
    for k in range(edge_speed):
        for edge in (RULER, 1 - RULER):
            time = (k + edge) / edge_speed
            if (partner * time) % 1 == 1 - edge:
                events[time] = edge
    return events


def main():
    expected_events = {FIRST: (1,), SECOND: (15,),
                       1 - FIRST: (1,), 1 - SECOND: (15,)}
    for speeds in (ORIGINAL, CHANGED):
        edge_events = handoffs(2, speeds[2])
        blockers = {t: tuple(s for s, d in zip(speeds, distances(speeds, t))
                             if d < RULER) for t in edge_events}
        assert blockers == expected_events
        a, b = phases(speeds, FIRST), phases(speeds, SECOND)
        assert a == (F(1,10), F(1,5), F(4,5), F(1,2))
        assert b == (F(2,5), F(4,5), F(1,5), F(0))
        predicted = tuple((y - x) % 1 for x, y in zip(a, b))
        assert predicted == phases(speeds, SECOND - FIRST)
        assert distances(speeds, SECOND - FIRST) == (F(3,10), F(2,5), F(2,5), F(1,2))
        print(f"{speeds}: blockers verified at four handoffs; at 3/10 the clearance is 3/10.")

    chosen = next(F(j, 16) for j in range(1, 8, 2) if F(j, 16) > RULER)
    assert chosen == F(5, 16)
    assert distances(ORIGINAL, chosen) == tuple(F(n, 16) for n in (5, 6, 8, 5))
    assert all(min(distances(CHANGED, F(j, 16))) == 0 for j in range(16))
    print("Original clock: 5/16 verified. Changed clock: all 16 mirror ticks have clearance zero.")


if __name__ == "__main__":
    main()
