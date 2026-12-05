"""Exact span-26 extension at 17 hands. Run beside shared_time_cover.py (Python 3.10+)."""
from functools import lru_cache

from newcomer_red import grid_verifier, verify_far
from shared_time_cover import CENTERS, blocker_groups, safe_centers


@lru_cache(maxsize=65536)
def hittable(rows, budget):
    """Try both inclusion and exclusion of a high-incidence old magnitude."""
    while rows:
        if 0 in rows:
            return False
        singletons = 0
        for row in rows:
            if row & (row - 1) == 0:
                singletons |= row
        if not singletons:
            break
        budget -= singletons.bit_count()
        if budget < 0:
            return False
        rows = tuple(row for row in rows if not row & singletons)
    if not rows:
        return True
    if budget == 0:
        return False
    if len(rows) <= budget:
        return True
    required = support = 0
    priority = {}
    for row in rows:
        if not support & row:
            support |= row
            required += 1
        remainder = row
        while remainder:
            bit = remainder & -remainder
            priority[bit] = priority.get(bit, 0) + 1024 // row.bit_count()
            remainder ^= bit
    if required > budget:
        return False
    selected = max(priority, key=priority.get)
    return (hittable(tuple(row for row in rows if not row & selected), budget - 1)
            or hittable(tuple(row & ~selected for row in rows), budget))


def covered(maximum, budget, fixed, scale):
    available = (1 << len(CENTERS)) - 1
    for speed in fixed:
        available &= safe_centers(speed, scale)
    rows = []
    for mask, centers in blocker_groups(maximum, scale):
        if available & centers and not any(mask & sub == sub for sub in rows):
            if not mask:
                return True
            rows.append(mask)
    return not hittable(tuple(rows), budget)


def magnitude_lemma(maximum, budget, remaining, smallest):
    scales = (300, 400, 500, 600, 700, 900, 1200, 1600, 2200, 3000, 4000, 6000)
    branches = [0] * (remaining + 1)

    def visit(fixed, pending, minimum):
        branches[len(fixed)] += 1
        if pending == 0:
            if not covered(maximum, budget, fixed, 0):
                raise ArithmeticError(f"Unresolved point menu at {fixed}")
            return
        scale = next((s for s in scales if covered(maximum, budget, fixed, s)), None)
        if scale is None:
            raise ArithmeticError(f"Unresolved width menu at {fixed}")
        cutoff = ((2 * scale + 16) // 17 if pending == 1 else
                  2 * pending * scale // (17 - 2 * pending) + 1)
        for speed in range(minimum, cutoff):
            visit((*fixed, speed), pending - 1, speed + 1)

    visit((), remaining, smallest)
    return tuple(branches)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    core = magnitude_lemma(34, 14, 2, 1)
    print("14 from [1,34] plus two unrestricted:", core, flush=True)
    old = magnitude_lemma(26, 13, 3, 35)
    assert old == (1, 184, 5311, 3470)
    print("13 from [1,26] plus three starting at 35:", old, flush=True)

    # Reflect about speed 13. If -8 <= w <= 34, old magnitudes are already <=34.
    # For the remaining finite bands, use the entire old integer envelope.
    grid = grid_verifier(17, 512)
    for w in range(-178, -8):
        assert grid(tuple(range(-w, 27-w)))
    far = verify_far(tuple(range(27)), 17, 192)
    assert far == (39, 823)
    print("170 exterior envelopes plus all |w-13| >= 192 passed.")


if __name__ == "__main__":
    main()
