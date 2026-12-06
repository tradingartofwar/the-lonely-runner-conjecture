"""Verify the seven-hand three-sole-spoiler theorem using arXiv:2610.40694v2."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
from urllib.request import urlopen

TABLE_URL = "https://arxiv.org/src/2610.40694v2/anc/level6.txt"
TABLE_DIGEST = "8c809b71b3d3dfa5a1be2e97dba2318a679756918865926fbb3dcc4c48b7300c"


def ticks(value, modulus):
    return min(value % modulus, -value % modulus)


def spoiler_mask(speed, g, orientation=1):
    return sum(1 << j for j in range(g)
               if ticks(speed * (orientation + 7*j), 7*g) < g)


def active_triples(g):
    """Relative to normalized edge residues +/-g, list signed representatives."""
    full = (1 << g) - 1
    masks = defaultdict(list)
    for speed in range(1, (7*g)//2 + 1):
        masks[spoiler_mask(speed, g)].append(speed)
    # A zero residue always blocks. It can be neither a sole spoiler nor a spectator.
    for first, second in combinations(sorted(m for m in masks if 0 < m < full), 2):
        if first & second:
            continue
        third = full ^ (first | second)
        if third > second:
            for triple in product(masks[first], masks[second], masks.get(third, ())):
                yield triple


def normalize_pattern(triple, spectator, g, stabilizers):
    return min((tuple(sorted(ticks(u*d, 7*g) for d in triple)), ticks(u*spectator, 7*g))
               for u in stabilizers)


def pattern_classes(g):
    q = 7*g
    stabilizers = [u for u in range(1, q//2 + 1) if gcd(u, q) == 1 and u % 7 in (1, 6)]
    spectators = [z for z in range(1, q//2 + 1) if spoiler_mask(z, g) == 0]
    return {normalize_pattern(triple, z, g, stabilizers)
            for triple in active_triples(g) for z in spectators if gcd(g, *triple, z) == 1}


def signature(speeds, q):
    """Forget order and independent signs, retaining multiplicities."""
    return tuple(sorted(ticks(v, q) for v in speeds))


def in_critical_torus(signatures, q):
    for a, b in product(range(q), repeat=2):
        for speeds in ((a, 2*a, 3*a, 4*a, 5*a, b), (a, 3*a, 4*a, 5*a, 9*a, b),
                       (a, b, a+b, 2*a+b, 3*a+b, 3*a+2*b)):
            if signature(speeds, q) in signatures:
                return True
    return False


def grid_best(speeds, q):
    return Fraction(max(min(ticks(p*d, q) for d in speeds) for p in range(1, q//2+1)), q)


def global_best(speeds):
    # A positive local maximum has two opposite active slopes (see proof note).
    return max(grid_best(speeds, q) for q in {a+b for a, b in combinations(speeds, 2)})


def qualifying_pairs(speeds):
    """Read actual physical phases, with no nine-period or signature filter."""
    for a, b in combinations(speeds, 2):
        g = gcd(a, b)
        if (a+b) % (7*g):
            continue
        c = pow(a//g, -1, 7)
        other = [v for v in speeds if v not in (a, b)]
        active = set()
        for j in range(g):
            blockers = [v for v in other if ticks(v*(c+7*j), 7*g) < g]
            if len(blockers) != 1:
                break
            active.add(blockers[0])
        else:
            if len(active) == 3:
                yield a, b


def verify_periods():
    active_periods = [g for g in range(3, 39)
                      if any(gcd(g, *triple) == 1 for triple in active_triples(g))]
    assert active_periods == [3, 4, 5, 6, 9]
    periods = sorted({lcm(g, h) for g in active_periods for h in (1, 2, 3)})
    counts = {}
    duplicate_edge_bounds = []
    for g in periods:
        q = 7*g
        patterns = pattern_classes(g)
        counts[g] = len(patterns)
        signatures = {signature((g, g, *triple, z), q) for triple, z in patterns}
        # All three torus families admit multiplication of both parameters by any unit.
        # Thus testing against normalized signatures already tests every original unit orbit.
        assert not in_critical_torus(signatures, q), g
        for triple, z in patterns:
            if z == g:
                duplicate_edge_bounds.append(grid_best((g, *triple), q))
    assert list(counts.values()) == [13, 20, 6, 12, 5, 4, 4, 2, 2]
    assert len(duplicate_edge_bounds) == 11 and min(duplicate_edge_bounds) == Fraction(5, 28)
    print("Full periods and signed pattern counts:", counts, "total", sum(counts.values()))
    print("Three critical torus intersections: empty at every period.")


def verify_table(data):
    records = {}
    for line in data.splitlines():
        if line.strip():
            left, right = line.split("ML")
            speeds = tuple(map(int, left.split()))
            assert len(speeds) == 6 and len(set(speeds)) == 6 and gcd(*speeds) == 1
            assert speeds not in records
            records[speeds] = Fraction(right.strip())
    rows = sorted(" ".join(map(str, ds)) + " " + str(value) for ds, value in records.items())
    assert sha256(("\n".join(rows) + "\n").encode()).hexdigest() == TABLE_DIGEST
    assert len(records) == 161
    counts = Counter()
    matches = {}
    for ds, value in records.items():
        assert global_best(ds) == value, ds
        counts[(value > Fraction(1, 6)) - (value < Fraction(1, 6))] += 1
        for pair in qualifying_pairs(ds):
            matches[ds, pair] = value
    assert counts == {-1: 9, 0: 54, 1: 98}
    expected = {((1, 3, 4, 5, 18, w), (3, 18)): Fraction(4, 23) for w in (35, 77, 112)}
    expected[((1, 4, 5, 6, 7, 99), (6, 99))] = Fraction(18, 103)
    assert matches == expected
    print("All 161 tabulated optima recomputed. Qualifying clocks and edge pairs:")
    for (ds, pair), value in matches.items():
        print(ds, pair, value)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", type=Path, help="local copy of the authors' level6.txt")
    args = parser.parse_args()
    verify_periods()
    if args.table:
        data = args.table.read_text(encoding="ascii")
    else:
        with urlopen(TABLE_URL, timeout=30) as response:
            data = response.read().decode("ascii")
    verify_table(data)
