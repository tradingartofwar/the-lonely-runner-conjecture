"""Exact checks for the fixed-power obstruction in Dream Team Session 32."""

from collections import defaultdict
from fractions import Fraction as F


def distance(v, t):
    phase = (v * t) % 1
    return min(phase, 1 - phase)


def minimum_depth(m, radius):
    """Count hands at distance <= radius between every pair of event times."""
    assert 0 < radius < F(1, 2)
    events = defaultdict(int)
    for v in range(1, m + 1):
        for k in range(v + 1):
            left = max(F(0), (k - radius) / v)
            right = min(F(1), (k + radius) / v)
            events[left] += 1
            events[right] -= 1
    depth = 0
    least = m
    for t in sorted(events):
        depth += events[t]
        if t < 1:
            least = min(least, depth)
    # The intervals are closed, so boundary depths are at least the adjacent minimum.
    assert depth == 0
    return least


def check_clock(n):
    fast = n * (n - 1)
    speeds = [*range(1, n - 1), fast]
    assert len(speeds) == n - 1
    assert all(any(v % d == 0 for v in speeds) for d in range(2, n + 1))

    t = F(2 * n - 1, 2 * fast)
    assert distance(fast, t) == F(1, 2)
    assert min(distance(v, t) for v in speeds) == t > F(1, n)

    q = fast + 1
    s = F((q - 1) // n, q)
    assert s == F(n - 1, q) < F(1, n)
    assert (fast * s) % 1 == 1 - s
    assert [v for v in speeds if distance(v, s) == s] == [1, fast]
    assert min(distance(v, s) for v in speeds) == s
    print(f"N={n}: opening {t}, subtarget peak {s}, active pair 1 and {fast}")


def main():
    # pi^2 < 10 and cos(x) >= 1 - x^2/2 give the common cosine bound.
    assert 1 - F(20, 99**2) > F(997, 1000)
    lower = (F(99, 100) * F(997, 1000))**4 * F(17, 16)
    upper = F(9901, 9900)**8
    assert lower > F(1008, 1000) > F(1001, 1000) > upper
    print("Scaled fourth-power sum >", lower)
    print("Scaled pair cutoff <=", upper)
    for n in (100, 101, 150, 257):
        check_clock(n)
    for n in (100, 101):
        depths = [minimum_depth(n - 2, F(j, n - 1)) for j in (1, 2)]
        assert depths[0] >= 1 and depths[1] >= 2
        print(f"N={n}: independent interval coverage minima {depths}")


if __name__ == "__main__":
    main()
