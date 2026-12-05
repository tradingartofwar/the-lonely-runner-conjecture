"""Exact checks for ERASING_SPEED_DIVISIBILITY.md. Run with Python 3.9+."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import ceil, gcd, isqrt, lcm
from pathlib import Path
import sys

sessions = Path(__file__).resolve().parents[5] / "research/scientific-dream-team/sessions"
sys.path.insert(0, str(sessions))
from check_one_more_runner import gap, intersect, survives, windows


def old_tick(core, q, m):
    for a in range(1, q // 2 + 1):
        if gcd(a, q) == 1 and all(m * min(a*v % q, -a*v % q) >= q for v in core):
            return F(a, q)
    return None


def next_denominators(multiple, m):
    """All q not dividing multiple with q/gcd(q,multiple) <= m."""
    choices = set()
    for j in range(2, m + 1):
        n = multiple * j
        for a in range(1, isqrt(n) + 1):
            if n % a == 0:
                choices.update([a, n // a])
    return sorted(q for q in choices if multiple % q)


def eliminate(core, m, suspects):
    multiple = 1
    while suspects:
        for q in next_denominators(multiple, m):
            t = old_tick(core, q, m)
            if t is None:
                continue
            multiple = lcm(multiple, q)
            for w in suspects:
                if w % multiple:
                    assert gap(w*t) >= F(1, m)
            suspects = [w for w in suspects if w % multiple == 0]
            break
        else:
            break
    return suspects


def phase_witness(core, w, m):
    for q in next_denominators(w, m):
        t = old_tick(core, q, m)
        if t is not None:
            assert gap(w*t) >= F(1, m)
            return t
    return None


def inherited_erasers(core, m):
    rho = F(1, m)
    old = windows(core, F(1, m-1))
    inherited = [part for part in windows(core, rho) if intersect([part], old)]
    width = max(b-a for a, b in inherited)
    return [w for w in range(1, ceil(2*rho/width)) if w not in core
            and all(not survives(part, w, rho) for part in inherited)]


def run_panel():
    totals = Counter()
    expected = {4:(325,10,10,4,0,6), 5:(965,14,15,14,0,1),
                6:(1981,12,12,3,3,6), 7:(2996,14,18,17,1,0)}
    for n in range(4, 8):
        m = n + 1
        row = Counter()
        for core in combinations(range(1, 15), n-1):
            if gcd(*core) != 1:
                continue
            row['parents'] += 1
            suspects = inherited_erasers(core, m)
            if not suspects:
                continue
            row['affected'] += 1
            row['speeds'] += len(suspects)
            left = eliminate(core, m, suspects)
            row['forced'] += len(suspects) - len(left)
            for w in left:
                if phase_witness(core, w, m) is not None:
                    row['targeted'] += 1
                else:
                    row['missed'] += 1
                    # Change the designated last hand, keeping the clock fixed.
                    speeds = sorted((*core, w))
                    t = phase_witness(speeds[:-1], speeds[-1], m)
                    assert t is not None
                    assert all(gap(v*t) >= F(1, m) for v in speeds)
                    row['fastest_recovered'] += 1
        fields = ['parents', 'affected', 'speeds', 'forced', 'targeted', 'missed']
        values = tuple(row[f] for f in fields)
        assert values == expected[n], (n, values)
        print(n, *values)
        totals.update(row)
    assert totals['parents'] == 6267 and totals['speeds'] == 55
    assert totals['fastest_recovered'] == totals['missed'] == 13


def dyadic_witness(m, B, residue, w):
    """Closed-form fixed-red witness for the structured family in the note."""
    q = 2 * (w & -w)  # Twice the largest power of two dividing w.
    if q > 2*B:
        return F(1, 2) + F(1, m*w)
    if q == 2:
        return F(1, 2)
    target = B//2 - 1 if q == 2*B else q//2 - 1
    return F((pow(residue, -1, q) * target) % q, q)


def check_family():
    checked = 0
    for m in range(5, 21):
        for B in [16, 32, 64]:
            for r in range(1, B//2, 2):
                # Checking the entire eligible pool covers every selection
                # of m-2 distinct old magnitudes from it.
                pool = [v for v in range(1, (m-2)*B+1) if v % B in (r, B-r)]
                assert len(pool) >= m-2
                for w in [1, 2, 4, 6, B//2, B, 3*B, 2*B, 8*B, 10**75*B+1]:
                    t = dyadic_witness(m, B, r, w)
                    assert min(gap(v*t) for v in [*pool, w]) >= F(1, m)
                    checked += 1
    print(checked, 'dyadic family checks over full old-speed pools')


def controls():
    for core, m, seed, part, expected in [
            ((1, 4, 5), 5, F(1, 3), (F(3, 10), F(9, 25)), 9),
            ((1, 3, 4, 5), 6, F(1, 6), (F(13, 30), F(11, 24)), 18)]:
        L = seed.denominator
        t = F(4, 9)
        assert all(gap(v*z) >= F(1, m) for v in core for z in (seed, t))
        assert t.denominator // gcd(L, t.denominator) <= m
        assert lcm(L, t.denominator) == expected
        assert part in windows(core, F(1, m))
        assert 2*F(1, m)/(part[1]-part[0]) < expected
    core, w, m = (4, 5, 6, 7), 1, 6
    assert inherited_erasers(core, m) == [1]
    assert all(old_tick(core, q, m) is None for q in next_denominators(1, m))
    assert min(gap(v*F(4, 11)) for v in (*core, w)) == F(2, 11)
    assert min(gap(v*F(16, 35)) for v in (*core, w)) == F(6, 35)
    assert gap(7*F(16, 35)) == F(1, 5)
    example = (1, 15, 33, 63, 79)
    half = next(part for part in windows(example, F(1, 7)) if part[1] == F(1, 2))
    assert not survives(half, 16, F(1, 7))
    assert min(gap(v*F(7, 32)) for v in (*example, 16)) == F(7, 32)
    core, w, m = (1, 4, 5, 6, 7), 11, 7
    assert w in inherited_erasers(core, m)
    assert eliminate(core, m, [w]) == [w]
    assert min(gap(v*F(17, 55)) for v in (*core, w)) >= F(1, m)


if __name__ == '__main__':
    for m in range(4, 40):
        phases = sorted({F(a, b) for b in range(2, m+1) for a in range(1, b)})
        assert max(y-x for x, y in zip(phases, phases[1:])) <= F(1, 2*(m-1))
    controls()
    run_panel()
    check_family()
