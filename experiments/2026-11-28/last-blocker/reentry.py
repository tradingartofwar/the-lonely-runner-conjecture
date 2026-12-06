"""Replay the frozen forward second-arc test and its physical checks."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from lonely_runner.checker import feasible_intervals


SEED = 'daf52ca04172807d56e8103794b35f2e44e7d74d'
ANCHOR, D = F(1, 3), F(1, 16)


def band(speeds):
    ranges = []
    for r in range(3):
        group = [v for v in speeds if v % 3 == r]
        if group:
            phase = F(r, 3)
            lap = int(r != 0)
            start = (lap + D - phase) / min(group)
            end = (lap + 1 - D - phase) / max(group)
            ranges.append((r, min(group), max(group), start, end))
    left = max(row[3] for row in ranges)
    right = min(row[4] for row in ranges)
    return ranges, left, right


def lineups():
    b0, b1, b2, b3 = bytes.fromhex(SEED[:8])
    m = 3 * (21 + b0 % 20)
    return {
        'known': (60, 63, 449, 644),
        'structured': (m, m + 3 * (1 + b1 % 3), 7*m + 2 + 3*(b2 % 5), 10*m + 2 + 3*(b3 % 5)),
        'control': (31 + b0 % 30, 67 + b1 % 43, 181 + b2 % 61, 401 + b3 % 101),
    }


def trial(weights):
    speeds = sorted(sum(c) for size in range(1, 5) for c in combinations(weights, size))
    if len(set(speeds)) != 15:
        print('  ineligible: repeated speed')
        return None
    ranges, left, right = band(speeds)
    print('  (r, slow, fast, h_left, h_right)')
    for r, slow, fast, lo, hi in ranges:
        print(f'  {r}, {slow}, {fast}, {lo}, {hi}')
    predicted = None if left > right else (ANCHOR + left, ANCHOR + right)
    print('  fixed lap interval:', tuple(map(str, predicted)) if predicted else 'abstain')
    exact = feasible_intervals(speeds, D)
    first = next((lo, hi) for lo, hi in exact if hi >= ANCHOR)
    if predicted:
        for t in predicted:
            assert all(D <= (v*t % 1) <= 1-D for v in speeds)
        # Both edges of this specific lap assignment are physical thresholds.
        assert predicted in exact
    print('  first full physical component at/after 1/3:', tuple(map(str, first)))
    return predicted


if __name__ == '__main__':
    for label, weights in lineups().items():
        print(label, weights)
        trial(weights)
    print('constructed contrast at the same forward anchor')
    assert trial((3, 6, 17, 29)) == (F(97, 272), F(29, 80))

    # The same residue summaries can hide a speed inside an open forbidden band.
    common = (3, 6, 9, 12, 15, 1, 4, 7, 10, 13, 2, 5, 8, 20)
    a, b = common + (11,), common + (14,)
    assert band(a) == band(b)
    t = F(17, 48)
    clearance = lambda speeds: min(min(v*t % 1, -v*t % 1) for v in speeds)
    assert (clearance(a), clearance(b)) == (F(1, 16), F(1, 24))
