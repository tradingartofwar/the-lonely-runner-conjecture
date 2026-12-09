"""Verify all newcomer red rows for 14 old integer speeds from 0 through 24.

The fixed comparison row data is comparison_rows.txt, read beside this file.
Place this script beside newcomer_red.py and tight_replay.py; run with Python
3.10 or later. --direct checks each of the 1,069 stronger rows again using
closed rational intervals instead of grid witnesses.
"""
import argparse
from pathlib import Path
from math import comb

from newcomer_red import grid_verifier, verify_far
from tight_replay import base_windows, direct


def load_rows():
    rows = {1: [], 2: [], 3: []}
    for line in Path(__file__).with_name("comparison_rows.txt").read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        entry, digits = line.split()
        start, mask = int(entry), int(digits, 16)
        assert start in rows and 0 < mask < 1 << 25
        rows[start].append(mask)
    return rows


def subsets_with_size(n, size):
    """A bit at position m means population count(m) == size."""
    sizes = [1] + [0] * size
    for bit in range(n):
        for weight in range(min(size, bit + 1), 0, -1):
            sizes[weight] |= sizes[weight - 1] << (1 << bit)
    result = sizes[size]
    assert result.bit_count() == comb(n, size)
    return result


def downward_closure(masks, n):
    """Reach every submask by clearing one selected bit at a time."""
    slots = 1 << n
    raw = bytearray(slots // 8)
    for mask in masks:
        raw[mask // 8] |= 1 << (mask % 8)
    covered = int.from_bytes(raw, "little")
    for bit in range(n):
        step = 1 << bit
        if step < 8:
            byte = sum(1 << j for j in range(8) if j & step == 0)
            low = bytes([byte]) * (slots // 8)
        else:
            period = b"\xff" * (step // 8) + b"\x00" * (step // 8)
            low = period * (slots // (2 * step))
        covered |= (covered >> step) & int.from_bytes(low, "little")
    return covered


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--direct", action="store_true")
    args = parser.parse_args()
    n = 17
    # Check the closure arithmetic against brute force on a smaller universe.
    trial = [14, 37, 65, 101]
    assert downward_closure(trial, 7) == sum(
        1 << m for m in range(128) if any(m & c == m for c in trial))
    assert subsets_with_size(7, 3) == sum(1 << m for m in range(128) if m.bit_count() == 3)

    rows = load_rows()
    weight_14 = subsets_with_size(25, 14)
    check = grid_verifier(n, 512)
    for low, masks in rows.items():
        assert len(masks) == len(set(masks))
        leaves = 0
        for m in masks:
            speeds = tuple(low + i for i in range(25) if m & (1 << i))
            assert check(speeds)
            if args.direct:
                leaves += direct(speeds, base_windows(speeds, n), n, 2, 1)
        assert downward_closure(masks, 25) & weight_14 == weight_14
        print(f"Envelope {low}..{low+24}: {len(masks)} stronger rows,"
              f" all {comb(25,14):,} fourteen-subsets, direct leaves {leaves}.")
    # Reflection w -> 24-w folds the 191 possible bounded red speeds to 96.
    easy = hard = 0
    for w in range(-83, 13):
        core = {abs(v-w) for v in range(25) if v != w}
        if -3 <= w <= 9:
            # A fictitious full row actually fails: fill 1..17 with at most two extras.
            assert len(set(range(1,18)) - core) <= 2
            low = max(1, -w)
            assert core <= set(range(low, low + 25))
            hard += 1
        else:
            assert check(tuple(sorted(core)))
            easy += 1
    assert (easy, hard) == (83, 13)
    # All |w-12| >= 96 with the entire original integer envelope as constraints.
    far = verify_far(tuple(range(25)), n, 96)
    print(f"Folded bounded red rows {easy} full-envelope and {hard} subset-cover."
          f" Distant red cutoff and residual pair count {far}.")


if __name__ == "__main__":
    main()
