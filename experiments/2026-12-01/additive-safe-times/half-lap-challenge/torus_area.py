"""Exact planar lower bounds for two sums of safe phases."""
from fractions import Fraction
from itertools import product


def triangle_rows(q, p):
    """Count covered half-cells per row at threshold p/q for the sum family."""
    # Barycentres have coordinates in units of 1/(3q).
    radius = 3 * (q - 3*p)
    lower = 6*p
    upper = 6*(q-p)

    def covered(x, y):
        for i, j in product(range(-2, 3), repeat=2):
            u, v = x + 3*q*i, y + 3*q*j
            if max(abs(u), abs(v), abs(u+v)) <= radius:
                return True
            if min(u, v) >= lower and u+v <= upper:
                return True
            if max(u, v) <= -lower and -u-v <= upper:
                return True
        return False

    return [sum(covered(3*i+k, 3*j+k) for i in range(q) for k in (1, 2))
            for j in range(q)]


def safe_square(x, y, grid, edge, forms):
    """The whole closed square clears every linear form at edge/grid."""
    for m, n in forms:
        start = m*x + n*y
        lo = start + min(m, 0) + min(n, 0)
        hi = start + max(m, 0) + max(n, 0)
        lap = (lo-edge)//grid
        if hi > (lap+1)*grid-edge:
            return False
    return True


def square_lower_bound(forms, grid=240):
    """Take every wholly safe square; unite the closed squares in their sum."""
    edge = Fraction(5, 24) * grid
    assert edge.denominator == 1
    edge = int(edge)
    safe = [[x for x in range(grid) if safe_square(x, y, grid, edge, forms)]
            for y in range(grid)]
    mask = (1 << grid) - 1

    def rotate(bits, shift):
        return ((bits << shift) | (bits >> (grid-shift))) & mask

    # With lower corners i and j, the sum spans grid cells i+j and i+j+1
    # in each coordinate. The row bit vectors implement the horizontal shifts.
    rows = [sum(1 << x for x in xs) for xs in safe]
    wide = [bits | rotate(bits, 1) for bits in rows]
    doubled = [0] * grid
    for first_y, xs in enumerate(safe):
        for second_y, bits in enumerate(wide):
            dest = (first_y + second_y) % grid
            if doubled[dest] == mask or not bits:
                continue
            value = doubled[dest]
            for x in xs:
                value |= rotate(bits, x)
            doubled[dest] = value
    covered = sum((bits | doubled[(y-1) % grid]).bit_count()
                  for y, bits in enumerate(doubled))
    return covered, grid*grid


if __name__ == "__main__":
    for q, p in ((5, 1), (24, 5)):
        rows = triangle_rows(q, p)
        print("exact sum family area", Fraction(sum(rows), 2*q*q), "rows", rows)
    for name, forms in (("sum", ((1, 0), (0, 1), (1, 1))),
                        ("progression", ((-1, 1), (0, 1), (1, 1)))):
        count, total = square_lower_bound(forms)
        print(name, "square lower bound", count, "of", total, Fraction(count, total))
