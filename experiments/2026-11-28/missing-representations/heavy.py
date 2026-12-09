"""Replay the prespecified extension, using exact distances for every eligible pivot."""
import json
from fractions import Fraction
from pathlib import Path
from random import Random
from itertools import product

from roles import jumps, one_rival, physical_distance, shift_time, skew_rows


def folded(v, p):
    return min(v % p, -v % p)


def fast_choices(speeds, n, check=False):
    p = 2 * n - 1
    largest = max(speeds)
    by_pair = {folded(v, p): v for v in speeds}
    if set(by_pair) != set(range(1, n)):
        raise ValueError("Requires exactly one speed in each signed pair.")
    details = []
    for v in sorted(speeds, reverse=True):
        if (n + 1) * v < (n - 1) * largest:
            break
        w = by_pair[folded(2*v, p)]
        positive = w % p == 2*v % p
        passes = positive or (n-1)*w <= v
        if check and passes != (physical_distance(speeds, shift_time(v, n)) >= Fraction(1, n)):
            raise ArithmeticError((n, v, w, speeds))
        details.append((v, w, passes))
    return details


def rows(n):
    p = 2*n-1
    rng = Random(29114000+n)
    seen = set(skew_rows(n))
    accepted = 0
    while accepted < 64:
        speeds = []
        for k in range(1, n):
            sign = (1, -1)[rng.randrange(2)]
            j = rng.randrange(8)
            speeds.append(sign*k % p + p*j)
        speeds = tuple(sorted(speeds))
        if speeds in seen or one_rival(speeds, n)[0]:
            continue
        seen.add(speeds)
        accepted += 1
        yield speeds


def score(n):
    counts = dict.fromkeys(('rescues', 'old_jumps', 'both', 'new_only', 'neither'), 0)
    first_failure = None
    checks = 0
    for speeds in rows(n):
        pivots = fast_choices(speeds, n, check=True)
        checks += len(pivots)
        selected = next((v for v, _, passes in pivots if passes), None)
        hit = selected is not None
        old = jumps(speeds, n) is not None
        counts['rescues'] += hit
        counts['old_jumps'] += old
        counts['both'] += hit and old
        counts['new_only'] += hit and not old
        counts['neither'] += not (hit or old)
        if not hit and first_failure is None and n == 7:
            first_failure = {'speeds': speeds, 'pivots_and_adverse_rivals':
                             [(v, w) for v, w, _ in pivots]}
    return {'n': n, 'rows': 64, **counts, 'individual_shift_checks': checks,
            **({'first_failure': first_failure} if first_failure else {})}


def orbit(n):
    p = 2*n-1
    cycle = []
    v = 1
    while v not in cycle:
        cycle.append(v)
        v = folded(2*v, p)
    return cycle


def controls():
    n = 16
    p = 2*n-1
    cycle = orbit(n)
    others = set(range(1, n)).difference(cycle)
    assert pow(-2, len(cycle), p) == p-1
    for signs in product((1,-1), repeat=len(cycle)):
        fast = [(2*n+1)*p + (s*k % p) for k,s in zip(cycle, signs)]
        speeds = tuple(sorted([*others, *fast]))
        options = fast_choices(speeds, n, check=True)
        assert len(options) == len(cycle) and any(hit for _,_,hit in options)
    # Both endpoints can defeat the fastest shift despite the doubly exceptional
    # arithmetic progression of occupied residues. Their earliest time is easy.
    for n in (4, 7, 16, 1000):
        p = 2*n-1
        c = 2*p+n-1
        full = (0, *(p+j for j in range(1,n-1)), c)
        for x in (0,c):
            speeds = tuple(sorted(abs(v-x) for v in full if v != x))
            assert not one_rival(speeds,n)[0]
            t = Fraction(1,n*min(speeds))
            assert physical_distance(speeds,t) >= Fraction(1,n)
    return {'n16_heavy_cycle': cycle, 'sign_patterns_checked': 2**len(cycle),
            'n1000_cycle_length': len(orbit(1000)), 'n1000_orientation': pow(-2,len(orbit(1000)),1999)}


if __name__ == '__main__':
    result = {'cohorts': [score(n) for n in (7,10,16,22,1000)], 'controls': controls()}
    Path(__file__).with_name('heavy-results.json').write_text(json.dumps(result, indent=2)+'\n')
    for r in result['cohorts']:
        print(r)
    print(result['controls'])
