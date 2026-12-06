"""Compare the same opening rules on 7->8 and 8->9. Python 3.9+."""
import argparse
import csv
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import floor, gcd, lcm

from escape_components import find_menu, verify_menu
from lap_equations import old_windows


def reach(core, n, anchor):
    """Exact left and right old-safe travel from an already safe anchor."""
    phases = tuple((v, v * anchor % 1) for v in core)
    ruler = F(1, n)
    assert all(ruler <= x <= 1-ruler for v, x in phases)
    return (min((x-ruler)/v for v, x in phases),
            min((1-ruler-x)/v for v, x in phases))


def anchor_rule(core, n):
    """Use at most two small denominators and one adaptive shift, with either sign."""
    anchors = []
    for b in range(2, n+1):
        if any(v % b == 0 for v in core):
            continue
        for a in range(1, b//2 + 1):
            if gcd(a, b) == 1:
                t = F(a, b)
                left, right = reach(core, n, t)
                side = 1 if right >= left else -1
                anchors.append((t, max(left, right), side))
    # For a given denominator every reduced numerator forces the same divisor.
    # Keep the anchor with the greatest old-safe reach, breaking ties by time.
    best = {}
    for anchor in anchors:
        t, width, side = anchor
        if t.denominator not in best or best[t.denominator][1] < width:
            best[t.denominator] = anchor
    for count in (1, 2):
        for group in combinations(best.values(), count):
            modulus = lcm(*(row[0].denominator for row in group))
            t, width, side = max(group, key=lambda row: row[1])
            if n*modulus*width >= 1:
                return tuple(row[0] for row in group), t, side, width, modulus
    return (), None, None, None, None


@lru_cache(None)
def classify(core, n):
    anchors, origin, side, width, modulus = anchor_rule(core, n)
    menu = find_menu(core, n)
    if not verify_menu(core, n, menu):
        raise AssertionError((core, n, menu))
    return anchors, origin, side, width, modulus, menu


def survey(span, writer):
    for k in (7, 8):
        anchored, sizes = Counter(), Counter()
        clocks = 0
        for tail in combinations(range(1, span+1), k-1):
            clock = (0, *tail)
            clocks += 1
            for red in clock:
                core = tuple(sorted({abs(v-red) for v in clock if v != red}))
                anchors, origin, side, width, modulus, menu = classify(core, k+1)
                anchored[len(anchors)] += 1
                sizes[len(menu)] += 1
                if writer:
                    writer.writerow((k, ' '.join(map(str, clock)), red,
                                     ' '.join(map(str, anchors)), origin, side, width, modulus,
                                     ' '.join(f'[{a},{b}]' for a, b in menu)))
        print(f'{k}->{k+1}: {clocks} clocks, {sum(sizes.values())} original-red rows; '
              f'anchors used {dict(sorted(anchored.items()))}; '
              f'components used {dict(sorted(sizes.items()))}')


def worked_cases():
    for n, core, anchors, expected, single_speed, common_speed, t in (
        (8, (1,2,3,4,5,7), (F(1,8), F(1,6)),
         ((F(1,8),F(1,8)), (F(9,56),F(7,40)), (F(3,8),F(3,8))),
         6, 24, F(11,64)),
        (9, (1,2,3,4,5,7,8), (F(1,9), F(1,6)),
         ((F(1,9),F(1,9)), (F(10,63),F(8,45)), (F(2,9),F(2,9)), (F(4,9),F(4,9))),
         6, 18, F(14,81)),
    ):
        windows, scale = old_windows(core, n)
        assert tuple((F(a, scale), F(b, scale)) for a, b in windows) == expected
        for a,b in expected:
            d = n if a == b else single_speed
            lap = round(d*(a+b)/2)
            assert max(abs(d*a-lap), abs(d*b-lap)) < F(1,n)
        assert all(common_speed*a % 1 == 0 for a in anchors)
        assert t == anchors[1] + F(1, n*common_speed)
        assert min(min(v*t % 1, -v*t % 1) for v in (*core,common_speed)) == F(1,n)
        assert len(find_menu(core,n)) == 2
        assert verify_menu(core,n,(expected[0], expected[1]))
    for n, core, gates, speed, t in (
        (8,(1,2,3,7,11,13),(F(1,4),F(1,6)),24,F(49,192)),
        (9,(1,2,3,7,11,13,24),(F(1,5),F(1,9)),45,F(46,405)),
    ):
        assert all(all(min(v*a % 1, -v*a % 1) >= F(1,n) for v in core) for a in gates)
        assert all(speed*a % 1 == 0 for a in gates)
        modulus = lcm(*(a.denominator for a in gates))
        assert speed % modulus == 0
        assert t-F(1,n*speed) in gates
        start = t-F(1,n*speed)
        assert reach(core,n,start)[1] >= F(1,n*modulus)
        assert min(min(v*t % 1, -v*t % 1) for v in (*core,speed)) == F(1,n)
        assert len(find_menu(core,n)) == 2

    for n, endpoints in (
        (8, ((2049,2055), (2273,2279), (2761,2767))),
        (9, ((2917,2924), (3043,3050), (11332,11339))),
    ):
        fast = n*(2*n)**2
        core = (*range(1,n-2), fast)
        menu = [(F(a,n*fast), F(b,n*fast)) for a,b in endpoints]
        assert verify_menu(core,n,menu)
        for pair in combinations(menu,2):
            adder = midpoint_blocker(pair,n)
            assert adder not in (0,*core)
            for a,b in pair:
                lap = round(adder*(a+b)/2)
                assert max(abs(adder*a-lap), abs(adder*b-lap)) < F(1,n)
        print(f'Large-span control N={n}, M={fast}: verified a {len(menu)}-component menu.')


def midpoint_blocker(windows,n):
    """Return a signed integer speed that erases these narrow openings."""
    h = 2*n
    bound = h**len(windows)
    assert windows and all(0 <= b-a < F(1,n*bound) for a,b in windows)
    midpoints = [(a+b)/2 for a,b in windows]
    seen = {}
    for j in range(bound+1):
        box = tuple(floor(h*(j*t % 1)) for t in midpoints)
        if box in seen:
            return seen[box] - j
        seen[box] = j
    raise AssertionError('More points than boxes without a repeated box')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', help='write one certificate row per original observer')
    parser.add_argument('--span', type=int, default=14)
    args = parser.parse_args()
    worked_cases()
    if args.csv:
        with open(args.csv, 'w', newline='') as stream:
            writer = csv.writer(stream)
            writer.writerow(('old_count','clock','red','anchors','shift_from','shift_sign',
                             'safe_reach','forced_multiple','covering_components'))
            survey(args.span, writer)
    else:
        survey(args.span, None)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    main()
