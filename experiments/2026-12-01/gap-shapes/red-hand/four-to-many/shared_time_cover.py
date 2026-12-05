"""Exact time-menu certificates at final threshold 1/17. Python 3.10+.

A row of the hitting problem contains the bounded magnitudes that can spoil one
candidate window. A hitting set would have to spoil every usable window.
"""
from collections import Counter
from functools import lru_cache
from math import gcd

from newcomer_red import grid_verifier, verify_far

N = 17
CENTERS = [(p, q) for q in range(2, 81) for p in range(1, q // 2 + 1)
           if gcd(p, q) == 1]


def good(v, p, q, scale):
    """Safe at p/q throughout a centered interval of width 1/scale; 0 means a point."""
    residue = (v * p) % q
    spare = N * min(residue, q - residue) - q
    return 2 * scale * spare >= N * v * q if scale else spare >= 0


@lru_cache(maxsize=16384)
def safe_centers(v, scale):
    return sum(1 << i for i, (p, q) in enumerate(CENTERS) if good(v, p, q, scale))


@lru_cache(maxsize=512)
def blocker_groups(maximum, scale):
    groups = {}
    for i, (p, q) in enumerate(CENTERS):
        mask = sum(1 << (v - 1) for v in range(1, maximum + 1)
                   if not good(v, p, q, scale))
        groups[mask] = groups.get(mask, 0) | (1 << i)
    return sorted(groups.items(), key=lambda pair: pair[0].bit_count())


@lru_cache(maxsize=65536)
def can_hit(rows, budget):
    """Whether at most budget magnitudes can meet all listed blocker sets."""
    if budget < 0 or (rows and rows[0] == 0):
        return False
    if not rows:
        return True
    if budget == 0:
        return False

    forced = 0
    for row in rows:
        if row.bit_count() != 1:
            break
        forced |= row
    if forced:
        return can_hit(tuple(row for row in rows if not row & forced),
                       budget - forced.bit_count())

    used = needed = 0
    for row in rows:
        if not row & used:
            used |= row
            needed += 1
    if needed > budget:
        return False

    choices = rows[0]
    while choices:
        bit = choices & -choices
        choices ^= bit
        if can_hit(tuple(row for row in rows if not row & bit), budget - 1):
            return True
    return False


@lru_cache(maxsize=32768)
def has_disjoint_sets(rows, required):
    """Find enough candidate instants whose old blocker sets are pairwise disjoint."""
    if required <= 0:
        return True
    if len(rows) < required:
        return False
    # Inclusion-minimal rows are already ordered by size. Singletons can all
    # be included, since no other remaining row contains their elements.
    singles = sum(mask.bit_count() == 1 for mask in rows)
    if singles:
        return has_disjoint_sets(rows[singles:], required - singles)
    used = chosen = 0
    for mask in rows:
        if not used & mask:
            chosen += 1
            used |= mask
    if chosen >= required:
        return True
    support = 0
    for mask in rows:
        support |= mask
    if support.bit_count() < required * rows[0].bit_count():
        return False
    first = rows[0]
    return (has_disjoint_sets(tuple(m for m in rows if not m & first), required - 1)
            or has_disjoint_sets(rows[1:], required))


def covers(maximum, count, fixed, scale, terminal=None):
    eligible = (1 << len(CENTERS)) - 1
    for v in fixed:
        eligible &= safe_centers(v, scale)
    rows = []
    for mask, centers in blocker_groups(maximum, scale):
        if not eligible & centers:
            continue
        if mask == 0:
            if terminal is not None:
                terminal["universal"] += 1
            return True
        if all((mask & row) != row for row in rows):
            rows.append(mask)
    if terminal is not None:
        if not has_disjoint_sets(tuple(rows), count + 1):
            return False
        terminal["disjoint"] += 1
        return True
    return not can_hit(tuple(rows), count)


def bounded_base(maximum, count, pending, minimum, scales):
    """Check every base of size <=count, with pending unbounded sorted magnitudes.

    minimum excludes smaller branches only when another proved lemma covers them.
    A zero-width time is used only once all unbounded magnitudes have been fixed.
    """
    nodes = [0] * (pending + 1)
    terminal = Counter()

    def visit(fixed, r, lower):
        nodes[len(fixed)] += 1
        if r == 0:
            if not covers(maximum, count, fixed, 0, terminal):
                raise ValueError(f"No universal time menu for fixed magnitudes {fixed}")
            return
        for scale in scales:
            if covers(maximum, count, fixed, scale):
                break
        else:
            raise ValueError(f"No positive-width menu for fixed magnitudes {fixed}")
        if r == 1:
            cutoff = (2 * scale + N - 1) // N
        else:
            cutoff = (2 * r * scale) // (N - 2 * r) + 1
        for v in range(lower, cutoff):
            visit((*fixed, v), r - 1, v + 1)

    visit((), pending, minimum)
    print("Terminal point certificates:", dict(terminal))
    return tuple(nodes)


def check_hitting():
    """Exhaustively compare all 3-element-universe families against explicit subsets."""
    for family in range(256):
        rows = tuple(sorted((m for m in range(8) if family & (1 << m)), key=int.bit_count))
        for budget in range(4):
            brute = any(s.bit_count() <= budget and all(s & row for row in rows)
                        for s in range(8))
            assert brute == can_hit(rows, budget)


def main():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    check_hitting()
    new = bounded_base(27, 14, 2, 1, (600, 800, 1000))
    assert new == (1, 184, 3047)
    # With an original observer, a smallest entrant <=27 is absorbed into the
    # already proved bounded base of 14. This leaves only triples starting at 28.
    old = bounded_base(24, 13, 3, 28, (300, 400, 500, 600, 800, 1000, 1300, 1800,
                                        2400, 3600, 6000))
    assert old == (1, 136, 5582, 5718)
    verify_grid = grid_verifier(N, 512)
    for first in range(4, 84):
        assert verify_grid(tuple(range(first, first + 25)))
    far = verify_far(tuple(range(25)), N, 96)
    assert far == (43, 1444)
    print("14 from 1..27 + two free, nodes by depth:", new)
    print("13 from 1..24 + three free, smallest >=28, nodes by depth:", old)
    print("All 80 intermediate exterior rows passed. Distant tail:", far)


if __name__ == "__main__":
    main()
