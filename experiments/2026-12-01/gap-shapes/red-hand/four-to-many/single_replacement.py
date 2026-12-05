"""A rational witness for {1,...,M-1} minus j, with any positive d adjoined.

At this time every listed magnitude has distance at least 1/M from zero.
The replacement may restore j or repeat a retained magnitude. No coprimality
assumptions are needed. Run "python single_replacement.py" for exact tests.
"""

from fractions import Fraction


def single_replacement_witness(M, j, d):
    """Return a Fraction in [0,1) for M >= 3, 1 <= j < M, and integer d >= 1."""
    if not all(isinstance(v, int) for v in (M, j, d)):
        raise TypeError("M, j and d must be integers")
    if M < 3 or not 1 <= j < M or d <= 0:
        raise ValueError("Need M >= 3, 1 <= j < M, and d >= 1")
    if d % M:
        return Fraction(1, M)

    if 2 * j > M - 1:
        # No retained magnitude is divisible by j.
        base = Fraction(1, j)
        if d % j:
            return base
        return base + Fraction(1, M * d)

    # At either trial time, retained multiples of j have moved at least 1/M.
    # A retained nonmultiple starts at least 1/j from zero at the central time.
    m = d // M
    base = Fraction(1, j)
    offset = Fraction(1, 2 * j * M)
    for sign in (1, -1):
        if (2 * d + sign * m) % (2 * j):
            return (base + sign * offset) % 1

    # Both collisions imply 2j divides m. Slide away from the positive one.
    return (base + offset + Fraction(1, M * d)) % 1


def verify(M, j, d):
    time = single_replacement_witness(M, j, d)
    p, q = time.as_integer_ratio()
    assert 0 <= p < q
    for v in (*range(1, j), *range(j + 1, M), d):
        residue = (v * p) % q
        if M * min(residue, q - residue) < q:
            raise AssertionError((M, j, d, v, time))


def run_checks():
    panels = {"bounded speeds": 0, "forced divisibility": 0, "large speeds": 0}
    for M in range(3, 51):
        for j in range(1, M):
            for d in range(1, 4 * M + 1):
                verify(M, j, d)
                panels["bounded speeds"] += 1
            # Every residue pattern of m for the two opposite trial times.
            for m in range(1, 2 * j + 1):
                verify(M, j, M * m)
                panels["forced divisibility"] += 1
    for M in (11, 18, 41, 100, 1000):
        for j in sorted({1, 2, M // 2, (M + 1) // 2, M - 2, M - 1}):
            m = 10**100 * 2 * j
            for d in (M * m - 1, M * m, M * (m + 1), M * (m - 1)):
                verify(M, j, d)
                panels["large speeds"] += 1
    for label, count in panels.items():
        print(f"{label}: {count}")
    print(f"Total exact checks: {sum(panels.values())}")


if __name__ == "__main__":
    run_checks()
