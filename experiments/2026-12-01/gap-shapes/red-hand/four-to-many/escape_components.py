"""Exact opening menus for one fixed red and an arbitrary added integer speed."""

from fractions import Fraction

from lap_equations import old_windows


def _blocks(speed, window, n, scale):
    """The closed window fits strictly inside one open forbidden lap."""
    a, b = window
    lap = (2 * speed * a + scale) // (2 * scale)
    return (n * (speed * a - lap * scale) > -scale
            and n * (speed * b - lap * scale) < scale)


def _last_candidate(window, n, scale):
    a, b = window
    # Equality of travel and opening width leaves a safe endpoint.
    return (2 * scale - 1) // (n * (b - a))


def find_menu(core, n):
    """Return rational components covering every nonzero integer relative speed.

    Try every single and pair of components. When these fail, start with a
    widest interval and greedily cover its finite list of remaining blockers.
    An empty result means all old-safe components together are insufficient.
    """
    windows, scale = old_windows(core, n)
    windows.sort(key=lambda w: w[0] - w[1])
    positive = [w for w in windows if w[0] < w[1]]
    if not positive:
        # A common multiple of all singleton denominators blocks all of them.
        return ()

    def as_fractions(menu):
        return tuple((Fraction(a, scale), Fraction(b, scale)) for a, b in menu)

    surviving = {}
    for window in positive:
        surviving[window] = {d for d in range(1, _last_candidate(window, n, scale) + 1)
                             if _blocks(d, window, n, scale)}
        if not surviving[window]:
            return as_fractions([window])

    def remaining(candidates, window):
        if window in surviving:
            return candidates & surviving[window]
        return {d for d in candidates if _blocks(d, window, n, scale)}

    for i, first in enumerate(positive):
        for second in windows[i + 1:]:
            if not remaining(surviving[first], second):
                return as_fractions([first, second])

    chosen = [positive[0]]
    candidates = surviving[chosen[0]]
    while candidates:
        left, best = min(((remaining(candidates, w), w) for w in windows if w not in chosen),
                         key=lambda pair: len(pair[0]), default=(candidates, None))
        if len(left) == len(candidates):
            return ()
        candidates = left
        chosen.append(best)
    return as_fractions(chosen)


def verify_menu(core, n, menu):
    """Check the whole real time intervals and every possible integer blocker."""
    if not menu:
        return False
    ruler = Fraction(1, n)
    width = max(b - a for a, b in menu)
    if width <= 0:
        return False
    for a, b in menu:
        if not 0 <= a <= b <= Fraction(1, 2):
            return False
        for v in core:
            lap = abs(v) * a // 1
            if abs(v) * a - lap < ruler or abs(v) * b - lap > 1 - ruler:
                return False
    # In each window the new hand clears iff its swept interval contains
    # a point in some [k+1/N,k+1-1/N]. Calculate independently of _blocks.
    last = (2 * width.denominator - 1) // (n * width.numerator)
    for d in range(1, last + 1):
        for a, b in menu:
            first_lap = -((1 - ruler - d * a) // 1)
            if first_lap <= (d * b - ruler) // 1:
                break
        else:
            return False
    return True
