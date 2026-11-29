"""Independent audit. Enumerate possible threshold-entry times for the whole period."""
from bisect import bisect_right, bisect_left
from fractions import Fraction as F
from itertools import combinations
from math import gcd


def benchmark(n, p):
    cap = 2 * n + 3
    speeds = range(1, cap + 1)
    # Every nonempty feasible component begins where some v first attains 1/n.
    # Add all prime-grid ticks so that direct evaluation can also audit that rule.
    times = sorted({F(n * lap + 1, n * v) for v in speeds for lap in range(v)}
                   | {F(a, p) for a in range(1, p)})
    full = (1 << len(times)) - 1
    safe = {}
    for v in speeds:
        safe[v] = sum(1 << i for i, t in enumerate(times)
                      if t.denominator <= n * (v * t.numerator % t.denominator)
                      <= (n - 1) * t.denominator)
    prime = sum(1 << times.index(F(a, p)) for a in range(1, p))
    reciprocal = 1 << times.index(F(1, p))

    # A reduced anchor is a meeting in each eligible input. Precompute the
    # strict next meeting of each possible speed after that anchor. Array indices
    # permit a direct interval query against the whole-period set of safe times.
    anchors = {}
    for q in range(2, n + 1):
        anchors[q] = []
        for a in range(1, q):
            if gcd(a, q) == 1:
                lower = bisect_right(times, F(a, q))
                upper = {v: bisect_left(times, F(v * a // q + 1, v)) for v in speeds}
                anchors[q].append((lower, upper))

    def has_adjacent_window(q, row, feasible):
        for lower, upper in anchors[q]:
            stop = min(upper[v] for v in row)
            if (feasible >> lower) & ((1 << (stop - lower)) - 1):
                return True
        return False

    counts = dict.fromkeys(("eligible", "all_period", "reciprocal", "prime",
                            "at_n", "at_n_minus_1", "extra_at_n",
                            "extra_at_n_minus_1", "misses", "no_small_adjacent",
                            "prime_only_after_all_shifts", "no_method"), 0)
    covered = {v: sum(1 << q for q in range(2, n + 1) if v % q == 0)
               for v in speeds}
    required = sum(1 << q for q in range(2, n + 1))
    small_clock_exceptions = []
    for row in combinations(speeds, n - 1):
        if row[-1] <= 2 * n or gcd(*row) != 1:
            continue
        seen = 0
        feasible = full
        for v in row:
            seen |= covered[v]
            feasible &= safe[v]
        if seen != required:
            continue
        prime_ok = bool(feasible & prime)
        n_ok = has_adjacent_window(n, row, feasible)
        smaller_ok = has_adjacent_window(n - 1, row, feasible)
        start_ok = bool(feasible & ((1 << bisect_left(times, F(1, max(row)))) - 1))
        any_small = n_ok or smaller_ok or start_ok or any(
            has_adjacent_window(q, row, feasible) for q in range(2, n - 1)
        )
        if not any_small:
            small_clock_exceptions.append(row)
        counts["no_small_adjacent"] += not any_small
        counts["prime_only_after_all_shifts"] += prime_ok and not any_small
        counts["no_method"] += not (prime_ok or any_small)
        counts["eligible"] += 1
        counts["all_period"] += bool(feasible)
        counts["reciprocal"] += bool(feasible & reciprocal)
        counts["prime"] += prime_ok
        counts["at_n"] += n_ok
        counts["at_n_minus_1"] += smaller_ok
        counts["extra_at_n"] += n_ok and not prime_ok
        counts["extra_at_n_minus_1"] += smaller_ok and not (prime_ok or n_ok)
        counts["misses"] += not (prime_ok or n_ok or smaller_ok)
    return {**counts, "small_clock_exceptions": small_clock_exceptions}


if __name__ == "__main__":
    for total in (7, 8, 9):
        print(total, benchmark(total, 11))  # 11 is the next prime in all three rows.
