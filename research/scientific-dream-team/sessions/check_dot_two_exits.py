"""Dot's two rows: calendar calculation at the second exit. Python 3.9+."""
from fractions import Fraction as F

H = F(1, 19)
T0, FIRST, E, D = F(723, 1729), F(15049, 35986), F(6508, 15561), F(151, 361)
COMMON = (2, 3, 5, 91, 11, 13, 19, 29, 60, 61, 62, 63, 64, 1894, 1638)


def phase(v, t):
    position = v*t
    return position - round(position)


def blockers(speeds, t):
    return [v for v in speeds if abs(phase(v, t)) < H]


def outward_edge(v, t):
    return t + (H - phase(v, t))/v


def endpoint_certificate(speeds):
    current, = blockers(speeds, E)
    exit_time = outward_edge(current, E)
    # Each wrapped phase at D is computed from E using the given remaining time.
    end_spells = []
    for v in speeds:
        projected = phase(v, E) + v*(D-E)
        signed = projected - round(projected)
        if abs(signed) < H:
            entry = D - (signed + H)/v
            end_spells.append((entry, v))
    return current, exit_time, sorted(end_spells)


def main():
    row_a = COMMON + (2388, 8591, 13690)
    row_b = COMMON + (1793, 1908, 28383)
    for speeds in (row_a, row_b):
        assert len(speeds) == 18
        assert blockers(speeds, T0) == [1894]
        assert outward_edge(1894, T0) == FIRST
        first_blockers = blockers(speeds, FIRST)
        assert max((outward_edge(v, FIRST), v) for v in first_blockers) == (E, 1638)
    assert blockers(row_a, FIRST) == [1638, 13690]
    assert blockers(row_b, FIRST) == [1638]
    assert (D-E)*15561 == F(17, 19)

    current, x, end_spells = endpoint_certificate(row_a)
    assert (current, x, end_spells) == (8591, F(68268, 163229), [])
    # Earliest next inward contact among other hands, all currently safe.
    entry, owner = min((E + ((-H-v*E) % 1)/v, v) for v in row_a if v != current)
    assert (entry, owner) == (F(108793, 260110), 13690)
    assert E < x < entry < D
    print("A: no strict blocker at the deadline; first opening", x)

    current, x, end_spells = endpoint_certificate(row_b)
    assert (current, x, end_spells) == (1908, F(15163, 36252), [(F(14249, 34067), 1793)])
    entry, owner = end_spells[0]
    assert E < entry < x < D < outward_edge(owner, D)
    assert x-entry == F(167, 64999836)
    assert phase(owner, D) == -F(7, 361)
    print("B:", current, "and", owner, "overlap for", x-entry, "and cover through the deadline")


if __name__ == "__main__":
    main()
