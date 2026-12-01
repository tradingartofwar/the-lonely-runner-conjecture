"""Independent exact interval check for the fixed bases in tight_insertions.py.

Uses direct intersections and the analytic large-speed bound. Neither the
old_windows sweep nor any lap equation is used in this second verification.
"""
from fractions import Fraction
from math import ceil, floor

from tight_insertions import TIGHT


def intersections(windows, speed, radius):
    """Closed components where this speed is clear as well."""
    for left, right in windows:
        for lap in range(ceil(speed*left - 1 + radius), floor(speed*right - radius) + 1):
            a = max(left, (lap + radius) / speed)
            b = min(right, (lap + 1 - radius) / speed)
            if a <= b:
                yield a, b


def base_windows(core, n):
    windows = [(Fraction(0), Fraction(1, 2))]
    for speed in sorted(set(core)):
        windows = list(intersections(windows, speed, Fraction(1, n)))
    return windows


def direct(core, windows, n, remaining, minimum):
    """Return the number of finite final-speed checks. Raise on any failure."""
    width = max((b-a for a, b in windows), default=0)
    if width <= 0 or n <= 2*remaining:
        raise ValueError("No positive-width tail certificate.")
    if remaining == 1:
        # A connected window of this width cannot lie in an open bad band
        # of total width 2/(N*speed), including when the widths are equal.
        cutoff = ceil(2 / (n*width))
    else:
        cutoff = floor(2*remaining / ((n-2*remaining)*width)) + 1
    finite_leaves = 0
    radius = Fraction(1, n)
    for speed in range(minimum, cutoff):
        if speed in core:
            continue
        child = (*core, speed)
        pieces = intersections(windows, speed, radius)
        if remaining == 1:
            piece = next(pieces, None)
            if piece is None:
                raise RuntimeError(f"No qualifying time for {child} at N={n}.")
            t = piece[0]
            if any(min((d*t) % 1, (-d*t) % 1) < radius for d in child):
                raise ArithmeticError("Incorrect witness.")
            finite_leaves += 1
        else:
            finite_leaves += direct(child, list(pieces), n, remaining-1, speed+1)
    return finite_leaves


def check_controls():
    core = TIGHT["T5"]
    assert base_windows(core, 14) == [(Fraction(a,14), Fraction(a,14)) for a in (1,3,5)]
    component, = [(l,r) for l,r in base_windows(core, 15) if l <= Fraction(3,14) <= r]
    assert component == (Fraction(16,75), Fraction(29,135))
    assert not list(intersections([component], 14, Fraction(1,15)))
    assert all(min(d % 15, -d % 15) >= 1 for d in (*core, 14))

    # Every new window of this near-tight primitive parent has a physical spoiler.
    q = 8
    n = q + 1
    fast = q * (q+1) * (q+2)**2
    core = (*range(1, q-1), fast)
    windows = base_windows(core, n)
    assert windows
    for a,b in windows:
        mid = (a+b)/2
        speed = min(range(1, n+1), key=lambda d: min((d*mid) % 1, (-d*mid) % 1))
        assert speed not in core
        assert not list(intersections([(a,b)], speed, Fraction(1,n)))
    checked = direct(core, windows, n, 1, 1)
    print("near-tight control:", len(windows), "windows spoiled individually;",
          checked, "finite last-speed witnesses", flush=True)


def run(label, core, n, remaining):
    fixed = tuple(sorted(set(core)))
    result = direct(fixed, base_windows(fixed, n), n, remaining, 1)
    print(label, n, remaining, result, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_controls()
    for name, core in TIGHT.items():
        for k in (2, 3):
            run(name, core, len(core)+1+k, k)
    for name, core in TIGHT.items():
        clock = (0, *core)
        for red in core:  # Red zero was already checked.
            run(f"{name} red {red}", [abs(d-red) for d in clock if d != red], len(clock)+3, 3)
