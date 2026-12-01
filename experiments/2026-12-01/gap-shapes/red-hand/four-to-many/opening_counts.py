"""Exact worst-case counts of original time windows surviving k new integer speeds.

Run with Python 3.9+. A window is one component on the reflected half-period.
A physically distinct speed giving a repeated absolute magnitude adds no constraint.
"""
from fractions import Fraction
from math import ceil, floor, lcm

from lap_equations import old_windows
from tight_insertions import TIGHT
from tight_replay import base_windows, intersections


def surviving_groups(groups, speed, radius):
    """Keep the identity of each original window even if it splits or disappears."""
    return [list(intersections(pieces, speed, radius)) for pieces in groups]


def final_speed_leaves(pieces, speed, radius, duration):
    for a, b in pieces:
        if duration and a == b:
            continue
        lap = floor(speed * a + Fraction(1, 2))
        left = speed * a - lap
        right = speed * b - lap
        # An instant exactly at the boundary is enough in the closed test.
        erased = (-radius <= left and right <= radius) if duration else (
            -radius < left and right < radius)
        if not erased:
            return True
    return False


def defeat_target(groups, old, n, k, low, target, duration):
    """Return increasing added magnitudes giving fewer than target surviving groups.

    None certifies the target for every choice, including arbitrarily fast speeds.
    Each node closes its infinite tail analytically before enumerating smaller speeds.
    """
    widths = [max((b - a for a, b in pieces), default=0) for pieces in groups]
    positive = sorted((w for w in widths if w > 0), reverse=True)
    if len(positive) < target:
        # One common multiple crowds every isolated rational time in every group.
        modulus = lcm(*(a.denominator for pieces in groups for a, b in pieces if a == b))
        first = modulus * ceil(Fraction(max(low, max(old) + 1), modulus))
        return tuple(first + j * modulus for j in range(k))

    width = positive[target - 1]
    if k == 1:
        critical = 2 / (n * width)
        cutoff = floor(critical) + 1 if duration else ceil(critical)
    else:
        cutoff = floor(2 * k / ((n - 2 * k) * width)) + 1
    radius = Fraction(1, n)
    for speed in range(low, cutoff):
        if speed in old:
            continue
        if k == 1:
            survivors = sum(final_speed_leaves(pieces, speed, radius, duration)
                            for pieces in groups)
            if survivors < target:
                return (speed,)
        else:
            next_groups = surviving_groups(groups, speed, radius)
            suffix = defeat_target(next_groups, old, n, k - 1, speed + 1,
                                   target, duration)
            if suffix is not None:
                return (speed, *suffix)
    return None


def survivors_for_tuple(windows, n, speeds, duration):
    """Independent direct interval count for any proposed extremal tuple."""
    groups = [[window] for window in windows]
    for speed in speeds:
        groups = surviving_groups(groups, speed, Fraction(1, n))
    return sum(any(a < b or not duration for a, b in pieces) for pieces in groups)


def minimum_survival(core, n, k, duration=False):
    if k < 1 or n <= 2*k:
        raise ValueError("The tail bound requires k >= 1 and N > 2k.")
    old = frozenset(map(abs, core))
    if 0 in old or not old:
        raise ValueError("Supply nonzero integer relative magnitudes.")
    windows = base_windows(old, n)
    # Check the root components against the independent endpoint-sweep construction.
    swept, scale = old_windows(old, n)
    assert windows == [(Fraction(a, scale), Fraction(b, scale)) for a, b in swept]
    groups = [[window] for window in windows]
    for target in range(1, len(windows) + 2):
        witness = defeat_target(groups, old, n, k, 1, target, duration)
        if witness is not None:
            assert len(witness) == k and len(set(witness)) == k and not old.intersection(witness)
            assert survivors_for_tuple(windows, n, witness, duration) == target - 1
            return len(windows), target - 1, witness
    raise AssertionError("The target cannot exceed the original number of windows.")


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    for speed, expected in ((6, 1), (7, 2)):
        assert minimum_survival((1, 2, speed), 5, 1)[:2] == (2, expected)
    # A tight child clock has isolated good times and no positive good duration.
    assert minimum_survival((1, 2, 3, 4), 6, 1)[1] >= 1
    assert minimum_survival((1, 2, 3, 4), 6, 1, duration=True)[1] == 0

    for k, (size, closed_min, duration_min) in enumerate(
            [(7, 3, 1), (11, 4, 2), (15, 4, 2)], start=1):
        core, n = TIGHT["T5"], 14 + k
        closed = minimum_survival(core, n, k)
        positive = minimum_survival(core, n, k, duration=True)
        assert closed[:2] == (size, closed_min)
        assert positive[:2] == (size, duration_min)
        print(f"N={n}, openings={size}, can erase={size-closed_min}, "
              f"survive={closed_min} at {closed[2]}, "
              f"positive duration={duration_min} at {positive[2]}")


if __name__ == "__main__":
    main()
