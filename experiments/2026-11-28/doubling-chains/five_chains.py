"""Replay the five-chain duration certificate. Requires Python 3.10+ and C++17."""

from collections import Counter, defaultdict
import ctypes
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from math import ceil, gcd, lcm
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from verify import blocked_measures, blocked_runs, chain, grid_counts, physical_union


# Account for time in integer units. Round costs up and guaranteed savings down.
UNITS = 1_080_000
GOAL = UNITS // 200
BLOCKED = blocked_measures()
PREFIX_LIMIT = 6
Int = ctypes.c_int64
Pointer = ctypes.POINTER(Int)
Record = ctypes.CFUNCTYPE(None, Int, Int, Int)


@lru_cache(None)
def block(length):
    denominator, runs = blocked_runs(length)
    return denominator, tuple(runs)


def merge_blocks(lineup):
    """Merge blocked intervals for integer (length, scale) pairs on an exact grid."""
    denominator = lcm(*(block(m)[0] * scale for m, scale in lineup))
    changes = defaultdict(int)
    for length, scale in lineup:
        size, runs = block(length)
        multiplier = denominator // (size * scale)
        for period in range(scale):
            for left, right in runs:
                changes[(period * size + left) * multiplier] += 1
                changes[(period * size + right) * multiplier] -= 1
    intervals = []
    active = 0
    for x, delta in sorted(changes.items()):
        if active == 0 and delta > 0:
            start = x
        if active > 0 and active + delta == 0:
            intervals.append((start, x))
        active += delta
    assert active == 0 and intervals[0][0] == 0 and intervals[-1][1] == denominator
    return denominator, tuple(intervals)


@lru_cache(None)
def combined(lineup):
    return merge_blocks(lineup)


def density(shape):
    denominator, runs = shape
    return Fraction(sum(right-left for left, right in runs), denominator)


@lru_cache(None)
def c_intervals(shape):
    denominator, runs = shape
    array = Int * len(runs)
    return (denominator, array(*(l for l, r in runs)), array(*(r for l, r in runs)),
            len(runs))


class Solver:
    def __init__(self, library):
        self.scan = library.scan_overlap
        self.scan.argtypes = [Int, Pointer, Pointer, Int, Int, Pointer, Pointer, Int,
                              Int, Int, Record]
        self.scan.restype = Int
        self.counts = Counter()
        self.terminals = {}

    @lru_cache(None)
    def compare(self, length, shape, tolerance, list_exceptions):
        # The scale of the short chain divided by the scale of the other shape is p/q.
        target = int(UNITS * BLOCKED[length] * density(shape)) - tolerance
        assert target > 0
        records = []
        callback = (Record(lambda p, q, v: records.append((v, p, q)))
                    if list_exceptions else Record(0))
        minimum = self.scan(*c_intervals(block(length)), *c_intervals(shape),
                            UNITS, target, callback)
        assert 0 <= minimum <= target
        if list_exceptions:
            assert minimum == min([target] + [v for v, p, q in records])
        return target, minimum, tuple(sorted(records))

    def finish(self, start, core, pair_lengths, fixed, remaining, first_saving):
        # If any remaining chain meets its generic target, the other two universal
        # lower bounds suffice. This numerical implication is checked for each case.
        rows = [self.compare(min(PREFIX_LIMIT, m), core, UNITS // 100, True)
                for m in remaining]
        lower = start + first_saving
        minima = sum(row[1] for row in rows)
        for target, minimum, _ in rows:
            assert lower + minima - minimum + target >= GOAL
        first, second, third = [row[2] for row in rows]
        for x, px, qx in first:
            if lower + x + rows[1][1] + rows[2][1] >= GOAL:
                break
            for y, py, qy in second:
                if lower + x + y + rows[2][1] >= GOAL:
                    break
                for z, pz, qz in third:
                    if lower + x + y + z >= GOAL:
                        break
                    # All five scales are now specified relative to the same pair.
                    scales = fixed + [Fraction(px,qx), Fraction(py,qy), Fraction(pz,qz)]
                    denominator = lcm(*(scale.denominator for scale in scales))
                    integral = [int(scale * denominator) for scale in scales]
                    divisor = gcd(*integral)
                    lengths = pair_lengths + remaining
                    lineup = tuple(sorted((m, a//divisor) for m,a in zip(lengths,integral)))
                    if lineup not in self.terminals:
                        grid = witness_grid(lineup)
                        actual = 1 - density(merge_blocks(lineup))
                        assert actual >= Fraction(1, 200)
                        distinct = len({v for m, a in lineup for v in chain(a, m)})
                        self.terminals[lineup] = (grid, actual, distinct)
                    grid = self.terminals[lineup][0]
                    self.counts["final branches"] += 1
                    self.counts["largest witness grid"] = max(
                        self.counts["largest witness grid"], grid)

    def partition(self, lengths):
        anchor = min(PREFIX_LIMIT, lengths[-1])
        others = [min(PREFIX_LIMIT, m) for m in lengths[:-1]]
        start = UNITS - sum(ceil(UNITS * BLOCKED[m]) for m in lengths)
        anchor_shape = block(anchor)
        singles = [self.compare(m, anchor_shape, UNITS//120, True) for m in others]
        assert start + sum(target for target, _, _ in singles) >= GOAL
        for i, short in enumerate(others):
            if i and lengths[i] == lengths[i-1]:
                continue  # exchanging whole chains of equal length preserves the cases
            remaining = others[:i] + others[i+1:]
            for first_saving, a, b in singles[i][2]:
                self.counts["first pair cases"] += 1
                core = combined(((short, a), (anchor, b)))
                assert first_saving == int(UNITS * (BLOCKED[short] + BLOCKED[anchor]
                                                    - density(core)))
                minima = [self.compare(m, core, UNITS//100, False)[1] for m in remaining]
                if start + first_saving + sum(minima) < GOAL:
                    self.counts["refined cases"] += 1
                    remaining_full = lengths[:i] + lengths[i+1:-1]
                    self.finish(start, core, (lengths[i], lengths[-1]),
                                [Fraction(a), Fraction(b)], remaining_full,
                                first_saving)


def witness_grid(lineup):
    # On a cell of width 1/Q a runner can move at most v/(2Q) from its
    # midpoint. Strict clearance there with this margin certifies the whole cell.
    speeds = sorted({v for length, scale in lineup for v in chain(scale, length)},
                    reverse=True)
    for power in range(7, 25):
        grid = 2**power
        if 18*speeds[0] >= 16*grid:  # even the best midpoint cannot certify a cell
            continue
        denominator = 2*grid
        needed = ceil(Fraction(grid, 200))
        good = 0
        for j in range(grid):
            middle = 2*j + 1
            for speed in speeds:
                phase = middle*speed % denominator
                if 18*min(phase, denominator-phase) <= denominator + 18*speed:
                    break
            else:
                good += 1
                if good == needed:
                    return grid
    raise AssertionError(f"Insufficient certified cells for {lineup}")


def audit(solver):
    # Independent certificate for one compound shape. Enumerate scales by the
    # component discrepancy on *both* grids and integrate grid counts directly.
    short = 2
    full = combined(((2, 3), (4, 2)))
    target, _, exceptions = solver.compare(short, full, UNITS//100, True)
    small, sr = block(short)
    large, lr = full
    gap = BLOCKED[short] * density(full) - Fraction(target, UNITS)
    q_limit = ceil((len(sr)-1) * density(full) / gap)
    p_limit = ceil((len(lr)-1) * BLOCKED[short] / gap)
    q_rows = {}
    for q in range(1, q_limit):
        row = grid_counts(small, sr, q)
        if min(row) * density(full) * UNITS < target*q:
            q_rows[q] = row
    expected = []
    factor = large // small
    for p in range(1, p_limit):
        row = grid_counts(large, lr, p)
        sums = [sum(row[j:j+factor]) for j in range(0, large, factor)]
        for q, other in q_rows.items():
            if gcd(p,q) == 1:
                value = UNITS * sum(x*y for x,y in zip(sums,other)) // (large*p*q)
                if value < target:
                    expected.append((value,p,q))
    assert exceptions and tuple(sorted(expected)) == exceptions
    print(f"Independent two-grid audit: {len(expected)} exceptions matched")

    lengths, scales = (2,3,4,4,4), (45,35,34,33,65)
    speeds = [v for m,a in zip(lengths,scales) for v in chain(a,m)]
    assert len(set(speeds)) == 17
    assert all(any(v % q == 0 for v in speeds) for q in range(2,18))
    assert min(Fraction(min(9*v % 23, -9*v % 23),23) for v in speeds) == Fraction(2,23)
    measured = 1 - physical_union(speeds)
    assert measured == Fraction(597979,2506140)
    assert measured == 1-density(combined(tuple(zip(lengths,scales))))
    print(f"Direct endpoint control: duration {measured}, clearance 2/23 at time 9/23")


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    with TemporaryDirectory() as folder:
        artifact = Path(folder) / "overlap.so"
        source = Path(__file__).with_name("overlap_scan.cpp")
        subprocess.run(["c++", "-std=c++17", "-O2", "-shared", "-fPIC", str(source),
                        "-o", str(artifact)], check=True)
        solver = Solver(ctypes.CDLL(str(artifact)))
        audit(solver)
        cases = [p for p in combinations_with_replacement(range(1,14),5) if sum(p)==17]
        assert len(cases) == 47
        for p in cases:
            solver.partition(p)
            print(f"{p}: good duration at least 1/200", flush=True)
        print(f"All {len(cases)} partitions passed.")
        print(dict(sorted(solver.counts.items())))
        eligible = [(duration, lineup) for lineup, (_, duration, distinct)
                    in solver.terminals.items() if distinct == 17]
        print(f"Distinct final lineups: {len(solver.terminals)}; "
              f"{len(eligible)} have 17 distinct magnitudes")
        if eligible:
            print("Smallest measured duration among eligible final lineups:", min(eligible))
        six = (2, 3, 3, 3, 3, 3)
        product_estimate = 1 - sum(BLOCKED[m] for m in six) + sum(
            BLOCKED[m] * BLOCKED[six[-1]] for m in six[:-1])
        assert product_estimate == Fraction(-7, 162)
        print("Six-chain product-overlap control:", product_estimate)


if __name__ == "__main__":
    main()
