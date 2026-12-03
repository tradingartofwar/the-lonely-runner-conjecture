"""Check Wheeler's five-hand question using exact phases at pair-sum times."""
from fractions import Fraction
from itertools import combinations
from math import gcd

from check_last_blocker_handoffs import centered


def check_pair(a, b, opponents):
    denom = a+b
    # These numerators exhaust one orientation, since (a+b)t is an integer.
    positive = [p for p in range(denom) if 5*((a*p) % denom) == denom]
    if not positive:
        return 0, 0
    masks = {}
    for w in opponents:
        if w == a or w == b:
            continue
        mask = tuple(5*abs(centered(w*p, denom)) < denom for p in positive)
        if any(mask) and not all(mask):
            masks.setdefault(mask, []).append(w)

    cases = comparisons = 0
    g = gcd(a, b)
    for mask, first in masks.items():
        other_mask = tuple(not value for value in mask)
        if mask >= other_mask:
            continue
        for u in first:
            for v in masks.get(other_mask, []):
                cases += 1
                assert g == 2*gcd(g, gcd(u, v))
                for i, p in enumerate(positive):
                    for j, r in enumerate(positive):
                        # The reversed handoff is -r/denom. Time subtraction adds p and r.
                        gaps = tuple(Fraction(abs(centered(d*(p+r), denom)), denom) for d in (a, b, u, v))
                        assert gaps[0] == gaps[1] == Fraction(2, 5)
                        if mask[i] != mask[j]:
                            assert set(gaps[2:]) == {Fraction(3, 10), Fraction(1, 2)}
                        else:
                            assert min(gaps) == 0
                        comparisons += 1
    return cases, comparisons


def check_residue_cases():
    # For the only periods that can reach 1/2, exhaust the reduced spoiler speeds,
    # including mixed periods, over their common period 12.
    covers = []
    for c in (1, 2, 3, 4):
        masks = []
        for h in (2, 4, 6):
            for d in range(1, 5*h+1):
                if gcd(d, h) != 1:
                    continue
                mask = tuple(abs(centered(d*(c+5*j), 5*h)) < h for j in range(12))
                masks.append((h, d, mask))
        for (h, d, mask), (k, e, other) in combinations(masks, 2):
            if all(x != y for x, y in zip(mask, other)):
                assert h == k == 2 and ((d % 5 == 0) != (e % 5 == 0))
                covers.append((c, d, e))
    assert len(covers) == 8
    return len(covers)


def main():
    speeds = range(1, 41)
    cases = comparisons = 0
    for a, b in combinations(speeds, 2):
        clocks, difference_checks = check_pair(a, b, speeds)
        cases += clocks
        comparisons += difference_checks
    assert cases > 0
    print(f'Panel through speed 40: {cases:,} qualifying clock/pair choices, {comparisons:,} oriented differences.')
    print(f'{check_residue_cases()} complementary pairs of reduced speed classes across all four orientations.')
    for w in (8, 48, 88):
        assert check_pair(2, w, (1, 15)) == (1, 4)
    d = (1, 2, 88, 15)
    for q in (2, 7):
        assert all(5*min(abs(centered(s*p, q)) for s in d) <= q for p in range(q))
    assert min(abs(centered(3*s, 10)) for s in d) == 3
    print('The session examples replayed, including the failed prime grids for speed 88.')


if __name__ == '__main__':
    main()
