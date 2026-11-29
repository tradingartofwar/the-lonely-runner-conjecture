"""Exact two-clock certificate for the moved-corner 18-runner template."""
from fractions import Fraction
from itertools import product
from math import gcd
from collections import Counter

SLOTS = tuple((i, j) for i, j in product(range(6), range(3)) if (i, j) != (5, 2)) + ((6, 2),)
CLOCKS = (
    ((30, 2, 9), ((2, 0), (2, 1), (2, 2), (3, 0), (3, 1), (3, 2), (4, 2))),
    ((11, 1, 9), ((0, 2), (1, 2), (4, 0), (5, 0))),
    ((15, 1, 7), ((0, 1), (1, 1), (4, 1), (5, 1))),
    ((12, 1, 2), ((0, 0), (1, 0), (6, 2))),
)
TARGET = Fraction(1, 18)
RADIUS = Fraction(1, 90)


def certified_radii():
    """Check the safe phase neighborhoods, with exact rational arithmetic."""
    radii = {}
    for (den, x, y), references in CLOCKS:
        for i, j in references:
            assert (i, j) not in radii
            margins = []
            for k, ell in SLOTS:
                if (k, ell) == (i, j):
                    continue
                di, dj = k-i, ell-j
                res = (di*x + dj*y) % den
                clearance = Fraction(min(res, den-res), den)
                margins.append((clearance - TARGET) / (abs(di) + abs(dj)))
            radii[i, j] = min(margins)
    assert set(radii) == set(SLOTS) and min(radii.values()) == RADIUS
    return radii


def finite_witnesses():
    """Find each residual reference a rational witness by direct modular testing."""
    assert 45 == 1 / (2 * RADIUS)
    records = []
    for total in range(2, 45):
        for p in range(1, total):
            q = total - p
            if gcd(p, q) != 1:
                continue
            speeds = [i*p + j*q for i, j in SLOTS]
            if len(set(speeds)) != 18:
                continue
            for reference in speeds:
                distances = tuple(abs(v-reference) for v in speeds if v != reference)
                for denominator in range(2, 100):
                    for numerator in range(1, denominator // 2 + 1):
                        if gcd(numerator, denominator) != 1:
                            continue
                        residues = ((numerator * d) % denominator for d in distances)
                        if all(18*min(s, denominator-s) >= denominator for s in residues):
                            break
                    else:
                        continue
                    break
                else:
                    raise ValueError((p, q, reference))
                records.append((p, q, reference, numerator, denominator))
    return records


if __name__ == '__main__':
    import argparse
    import hashlib
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ledger', type=Path, help='optionally write all rational witnesses in JSONL')
    args = parser.parse_args()

    radii = certified_radii()
    for template, references in CLOCKS:
        print(template, 'roles', len(references), 'worst radius', min(radii[r] for r in references))

    certificates = finite_witnesses()
    ids = Counter((p, q) for p, q, *_ in certificates)
    assert set(ids.values()) == {18}
    encoded = ''.join(json.dumps(row, separators=(',', ':')) + '\n' for row in certificates).encode('ascii')
    if args.ledger:
        args.ledger.write_bytes(encoded)
    print('finite parameter pairs', len(ids), 'reference witnesses', len(certificates),
          'maximum denominator', max(row[4] for row in certificates))
    print('witness ledger SHA256', hashlib.sha256(encoded).hexdigest())
