"""Score only the rational times in Neon's frozen PR #11 table."""
import argparse
import csv
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd

from replay import HERE, clocks, clearance, formatted, read_tsv
from lonely_runner.checker import circular_distance, feasible_intervals


def sparse_basis(speeds):
    remaining = set(speeds)
    basis = {0}
    generators = []
    for _ in range(6):
        def size(v):
            return len(basis | {m + v for m in basis})
        generator = max(remaining, key=lambda v: (size(v), v))
        basis |= {m + generator for m in basis}
        generators.append(generator)
        remaining.remove(generator)
    return generators, basis


def nominations():
    calls = read_tsv(HERE / 'neon-calls.tsv')
    fixtures = {c.case: (group, c) for group, path in [('fresh', 'panel.tsv'), ('control', 'controls.tsv')]
                for c in clocks(HERE / path)}
    assert len(calls) == len(fixtures) == 20 and {c['case'] for c in calls} == set(fixtures)
    for row in calls:
        group, c = fixtures[row['case']]
        gs, basis = sparse_basis(c.speeds)
        assert formatted(gs) == row['sparse_generators'] and len(basis) == int(row['sparse_modes'])
        for arm in ('dense', 'sparse'):
            times = [] if row[arm+'_times'] == '-' else [F(s) for s in row[arm+'_times'].split(',')]
            assert len(times) == len(set(times)) == (2 if int(row[arm+'_upper']) < 100000 else 0)
            assert all(0 < t <= F(1, 2) and t.denominator <= 3*c.q for t in times)
            yield group, c, arm, times


def score_points():
    for group, c, arm, times in nominations():
        if not times:
            yield (group, c.case, arm, '-', '-', '-', '-', '-', 'abstain')
        for t in times:
            h = F(1, c.n)
            distances = {v: circular_distance(v*t) for v in c.speeds}
            gap = min(distances.values())
            assert gap == clearance(c.speeds, t)
            blockers = [v for v, d in distances.items() if d < h]
            edges = [v for v, d in distances.items() if d == h]
            # At +h a positive speed moves out, at -h it moves in.
            if blockers:
                kind = 'miss'
            elif not edges:
                kind = 'interior'
            elif len({(v*t) % 1 for v in edges}) == 2:
                kind = 'isolated'
            else:
                kind = 'one-sided'
            yield (group, c.case, arm, t, gap, formatted(v for v, d in distances.items() if d == gap),
                   formatted(blockers), formatted(edges), kind)


def summary(rows):
    results = defaultdict(list)
    for group, case, arm, *_, kind in rows:
        results[group, arm, case].append(kind)
    previous = {r['case'] for r in read_tsv(HERE / 'lr7-results.tsv') if r['result'] == 'first'}
    for group in ('fresh', 'control', 'fresh-after-first-miss'):
        for arm in ('dense', 'sparse'):
            counts = Counter()
            for (g, a, case), kinds in results.items():
                if a != arm:
                    continue
                if group == 'fresh-after-first-miss':
                    if g != 'fresh' or case in previous:
                        continue
                elif g != group:
                    continue
                if kinds == ['abstain']:
                    counts['abstain'] += 1
                    continue
                hits = sum(k != 'miss' for k in kinds)
                counts['times'] += len(kinds)
                counts['hit_times'] += hits
                counts['hit_clocks' if hits else 'miss_clocks'] += 1
                counts['miss_times'] += len(kinds) - hits
                counts['equality_hits'] += sum(k in ('isolated', 'one-sided') for k in kinds)
            yield (group, arm, *(counts[k] for k in ('hit_clocks', 'miss_clocks', 'abstain',
                   'times', 'hit_times', 'miss_times', 'equality_hits')))


def development_controls():
    # These publicly replayed clocks are separate from the sealed 16+4.
    h, p, end = F(1, 4), F(1, 4), F(99, 388)
    for q in (5, 10, 15):
        assert all(67*k % q == 97*k % q for k in range(q))
    def quarter_fourier(speeds, m):
        # pi times the nonconstant coefficient of the blocker count, exactly at h=1/4.
        values = (0, 1, 0, -1)
        return sum((F(values[(m//v) % 4], m//v) for v in speeds if m % v == 0), F(0))

    for m in range(1, 68):
        delta = quarter_fourier((1, 2, 67), m) - quarter_fourier((1, 2, 97), m)
        assert delta == int(m == 67)
    for v, expected, other in [(67, [(p, p)], (F(1, 7), F(4, 13))),
                               (97, [(p, end)], (F(2, 7), F(2, 13)))]:
        speeds = (1, 2, v)
        intervals = feasible_intervals(speeds, h)
        assert [(max(p, a), min(end, b)) for a, b in intervals if a <= end and p <= b] == expected
        assert tuple(clearance(speeds, t) for t in (F(2, 7), F(4, 13))) == other
        dense = (F(4, 13), F(1, 2))
        sparse = (F(4, 13), F(4, 11)) if v == 67 else (F(3, 11), F(1, 3))
        expected_gaps = (F(4, 13), 0, F(4, 13), F(3, 11)) if v == 67 else (F(2, 13), 0, F(3, 11), F(1, 3))
        assert tuple(clearance(speeds, t) for t in (*dense, *sparse)) == expected_gaps
    speeds, n = (1, 6, 13, 25, 35), 6
    intervals = feasible_intervals(speeds, F(1, n))
    isolated = {a for a, b in intervals if a == b}
    swaps = set()
    for v in speeds:
        for u in speeds:
            d = gcd(v, u)
            if (v//d + u//d) % n != 0:
                continue
            first = pow(v//d, -1, n)
            for r in range(d):
                t = F(first + r*n, d*n)
                if clearance(speeds, t) >= F(1, n):
                    swaps.add(t)
    assert swaps == isolated == {F(k, 30) for k in (11, 13, 17, 19)}
    assert sum(a < b for a, b in intervals) == 12


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--summary', action='store_true')
    mode.add_argument('--development', action='store_true')
    args = parser.parse_args()
    if args.development:
        development_controls()
        print('Reproduced 67/97 and the six-hand contact control.')
    else:
        writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
        rows = score_points()
        if args.summary:
            writer.writerow(('group', 'arm', 'hit_clocks', 'miss_clocks', 'abstained_clocks',
                             'nominated_times', 'hit_times', 'miss_times', 'equality_hits'))
            writer.writerows(summary(rows))
        else:
            writer.writerow(('group', 'case', 'arm', 'time', 'clearance', 'nearest_speeds',
                             'strict_blockers', 'edge_hands', 'result'))
            writer.writerows(rows)
