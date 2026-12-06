"""Replay multi-speed insertion certificates with a fixed old red hand.

Python 3.9+. Run with no optimization so the exact lap verifier's assertions
are active. Speeds are integer and the final clearance is inclusive.
"""
from collections import Counter
from fractions import Fraction
from math import floor
from lap_equations import old_windows, verify, winding_proof

TIGHT = {
    "T1": (1, 3, 4, 7),
    "T2": (1, 3, 4, 5, 9),
    "T3": (1, 4, 5, 6, 7, 11, 13),
    "T4": (1, 2, 3, 4, 5, 7, 12),
    "T5": (*range(1, 12), 13, 24),
    "T6": (*range(1, 18), 19, 36),
    "G32": (*range(1, 30), 31, 90),
}


def safe_interval(core, n, left, right):
    """Every old hand must stay in one closed safe arc for the whole interval."""
    for d in core:
        lap = floor(d * left)
        if not (lap + Fraction(1, n) <= d * left <= d * right
                <= lap + 1 - Fraction(1, n)):
            return False
    return True


def certify(core, n, remaining, minimum, counts):
    """Prove all completions by larger distinct positive magnitudes, or abstain."""
    if remaining == 1:
        windows, scale, proof = winding_proof(core, n)
        if not proof:
            return False
        verify(core, n, windows, scale, proof)
        counts["lap_proofs"] += 1
        return True

    windows, scale = old_windows(core, n)
    if n <= 2 * remaining or not windows:
        return False
    a, b = max(windows, key=lambda pair: pair[1] - pair[0])
    left, right = Fraction(a, scale), Fraction(b, scale)
    width = right - left
    if width == 0:
        return False
    assert safe_interval(core, n, left, right)
    cutoff = 2 * remaining // ((n - 2 * remaining) * width) + 1
    # At and above this value the total bad time is strictly shorter than the window.
    assert (n - 2 * remaining) * width * cutoff > 2 * remaining
    counts["tails"] += 1
    for slow in range(minimum, cutoff):
        if slow in core:
            continue
        if not certify((*core, slow), n, remaining - 1, slow + 1, counts):
            print("abstention", core, n, remaining, slow, flush=True)
            return False
    return True


def report(label, core, n, remaining):
    counts = Counter()
    if not certify(tuple(sorted(set(core))), n, remaining, 1, counts):
        raise RuntimeError(f"Uncertified branch in {label}")
    print(label, n, remaining, counts["tails"], counts["lap_proofs"], flush=True)
    return counts


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    for name, core in TIGHT.items():
        q = len(core) + 1
        assert safe_interval(core, q+1, Fraction(1, q+1), Fraction(1, q))
        for remaining in (2, 3):
            report(name, core, q + remaining, remaining)
    core74 = tuple(d for d in range(1, 74) if d not in (70, 72)) + (140, 144)
    assert safe_interval(core74, 75, Fraction(1, 75), Fraction(1, 74))
    for name, core in TIGHT.items():
        clock = (0, *core)
        for red in core:  # The stationary red is included in the root panels above.
            magnitudes = {abs(d-red) for d in clock if d != red}
            report(f"{name} red {red}", magnitudes, len(clock) + 3, 3)


if __name__ == "__main__":
    main()
