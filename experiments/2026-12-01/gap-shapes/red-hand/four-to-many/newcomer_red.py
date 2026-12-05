"""Certify the newcomer observers after three arbitrary integer additions.

Run python newcomer_red.py. Option --direct replays the bounded observer speeds
for finals 17, 23, 35 by direct rational interval intersections as a second check.
"""
import argparse
from fractions import Fraction
from functools import lru_cache
from math import ceil, floor, gcd, lcm

from tight_insertions import TIGHT
from tight_replay import base_windows, direct, intersections

RANGES = {"T1": 384, "T2": 960, "T3": 224, "T4": 192, "T5": 96, "T6": 144, "G32": 180}


def ceil_div(a, b):
    return -(-a // b)


def audit_fraction(old, center, interval, repeats, radius, available):
    """Bound covered phase by projecting each actual old sweep onto one period."""
    pieces = []
    for v in old:
        ends = [repeats * (v - center) * t for t in interval]
        lo, hi = min(ends) - repeats * radius, max(ends) + repeats * radius
        for lap in range(floor(lo), floor(hi) + 1):
            pieces.append((max(0, lo - lap), min(1, hi - lap)))
    right = covered = 0
    for a, b in sorted(pieces):
        covered += max(0, b - max(a, right))
        right = max(right, b)
    assert 1 - covered >= available > 0


def phase_windows(old, n, pending):
    """Yield time intervals, available phase fractions, and phase repetition counts."""
    center = (max(old) + 1) // 2
    spread = max(abs(v - center) for v in old)
    radius = Fraction(1, n)
    for d in range(1, min(16, n + 3) + 1):
        residues = {(v - center) % d for v in old}
        step = next(i for i in range(1, d + 1)
                    if {(u + i) % d for u in residues} == residues)
        repeats = d // step
        for j in range(d // 2 + 1):
            if gcd(j, d) != 1:
                continue
            ticks = sorted(j * u % d for u in residues)
            gaps = [Fraction(end - start, d) for start, end in
                    zip(ticks, ticks[1:] + [d + ticks[0]])]
            margin = max(gaps) / 2 - radius
            if margin <= 0:
                continue
            for portion in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
                delta = portion * margin / spread
                exclusion = radius + spread * delta
                available = sum(max(0, g - 2 * exclusion) for g in gaps)
                if available > 2 * pending * radius:
                    middle = Fraction(j, d)
                    interval = (middle - delta, middle + delta)
                    audit_fraction(old, center, interval, repeats, radius, available)
                    yield interval, available, repeats


def fast_cutoff(windows, radius, pending, red_bound, first=None):
    """Above this magnitude all pending opponents leave time for the moving red."""
    best = None
    for interval, available, repeats in windows:
        pieces = [interval] if first is None else intersections([interval], first, radius)
        width = max((b - a for a, b in pieces), default=0)
        loss = available * (1 - available) / (repeats * red_bound)
        gain = (available - 2 * pending * radius) * width - loss
        if gain > 0:
            cutoff = floor(2 * pending * radius / gain) + 1
            best = cutoff if best is None else min(best, cutoff)
    if best is None:
        raise ArithmeticError("No large-speed bound found for this branch.")
    return best


def arc_safe(v, start, end, radius):
    lap = floor(v * start)
    return lap + radius <= v * start <= v * end <= lap + 1 - radius


def second_fits(candidates, a, b, radius):
    """Check an actual time segment safe for both distractors on which red must escape."""
    for left, right, needed in candidates:
        if b * needed > 1 - 2 * radius:
            continue
        lap = ceil(b * (left + needed) - 1 + radius)
        if lap > floor(b * (right - needed) - radius):
            continue
        start = max(left, (lap + radius) / b)
        end = start + needed
        assert left <= start <= end <= right
        assert arc_safe(a, start, end, radius) and arc_safe(b, start, end, radius)
        return True
    return False


def verify_far(old, n, bound):
    radius = Fraction(1, n)
    windows = [list(phase_windows(old, n, r)) for r in range(3)]
    first_limit = fast_cutoff(windows[2], radius, 2, bound)
    finite_pairs = 0
    for a in range(1, first_limit):
        second_limit = fast_cutoff(windows[1], radius, 1, bound, first=a)
        candidates = []
        for interval, available, repeats in windows[0]:
            needed = (1 - available) / (repeats * bound)
            for left, right in intersections([interval], a, radius):
                if right - left >= needed:
                    candidates.append((left, right, needed))
        for b in range(a + 1, second_limit):
            if not second_fits(candidates, a, b, radius):
                raise ArithmeticError(f"Uncertified far branch at {a}, {b}")
            finite_pairs += 1
    return first_limit, finite_pairs


def dyadic_run(cells):
    """Certified lower bound, in cells, for the longest continuous safe interval."""
    if not cells:
        return 0
    width = 1
    while True:
        doubled = cells & (cells >> width)
        if not doubled:
            return width
        cells = doubled
        width *= 2


def grid_verifier(n, multiplier):
    scale = multiplier * n

    @lru_cache(maxsize=None)
    def masks(v):
        """Bit i records good time i/scale or complete good cell [i,i+1]/scale."""
        points = cells = 0
        for lap in range(v // 2 + 1):
            lo = ceil_div(scale * (n * lap + 1), n * v)
            hi = min(scale // 2, scale * (n * (lap + 1) - 1) // (n * v))
            if lo <= hi:
                run = ((1 << (hi - lo)) - 1) << lo
                cells |= run
                points |= run | (1 << hi)
        return points, cells

    def check(core):
        points = cells = (1 << (scale // 2 + 1)) - 1
        for v in core:
            vp, vc = masks(v)
            points &= vp
            cells &= vc
        width = dyadic_run(cells)
        if not width:
            return False
        moduli = [d for d in range(2, n + 1) if all(v % d for v in core)]
        # Speeds that coincide in magnitude add the same inequality and can be padded.
        first_limit = 4 * scale // ((n - 4) * width) + 1
        for a in range(1, first_limit):
            if a in core:
                continue
            ap, ac = masks(a)
            child_points = points & ap
            child_width = dyadic_run(cells & ac)
            if not child_width:
                return False
            limit = ceil_div(2 * scale, n * child_width)
            # Unless b is divisible by every surviving modulus, 1/d is a witness.
            stride = lcm(*(d for d in moduli if a % d))
            first_b = stride * (a // stride + 1)
            for b in range(first_b, limit, stride):
                if b not in core and not (child_points & masks(b)[0]):
                    return False
        return True

    return check


def verify_near(old, n, bound, replay):
    center = (max(old) + 1) // 2
    verify_grid = grid_verifier(n, 512)
    verify_fine = grid_verifier(n, 2048)
    rows = fallback = 0
    for w in range(center - bound + 1, center + bound):
        if w in old:
            continue
        core = tuple(sorted({abs(v - w) for v in old}))
        grid_passed = verify_grid(core) or verify_fine(core)
        if not grid_passed or replay:
            direct(core, base_windows(core, n), n, 2, 1)
            fallback += int(not grid_passed)
        rows += 1
    return rows, fallback


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--direct", action="store_true")
    args = parser.parse_args()
    for name, bound in RANGES.items():
        old = (0, *TIGHT[name])
        n = len(old) + 3
        cutoff, pairs = verify_far(old, n, bound)
        rows, fallback = verify_near(old, n, bound, args.direct and n >= 17)
        print(name, "N", n, "R", bound, "first cutoff", cutoff,
              "finite far pairs", pairs, "near rows", rows, "fallbacks", fallback, flush=True)

    # Strengthen only the far-observer assertion. The entire enclosing integer
    # interval is checked at the physical N of the original subset.
    for span, n, bound in ((24, 17, 96), (36, 23, 144), (90, 35, 180)):
        cutoff, pairs = verify_far(tuple(range(span + 1)), n, bound)
        print("enclosing span", span, "N", n, "R", bound,
              "first cutoff", cutoff, "finite far pairs", pairs, flush=True)

    old = (0, *TIGHT["T5"])
    t = Fraction(103, 306)
    nearest = min(min((v - 51) * t % 1, (51 - v) * t % 1) for v in (*old, 52, 53))
    assert nearest == Fraction(3, 34)


if __name__ == "__main__":
    main()
