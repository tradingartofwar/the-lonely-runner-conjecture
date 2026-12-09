"""Check the fixed-red examples and missing-pattern formulas with integer arithmetic."""
from itertools import combinations
from math import gcd, lcm


def ticks(value, modulus):
    return min(value % modulus, -value % modulus)


def clearance(differences, numerator, modulus):
    return min(ticks(numerator * d, modulus) for d in differences)


def blocked(d, n, q):
    return {a for a in range(1, (q + 1) // 2) if n * ticks(a * d, q) < q}


def intersection_counts(sets, order):
    return [len(set.intersection(*group)) for group in combinations(sets, order)]


def matched_clocks():
    clocks = [[1, 4, 5, varied, 18] for varied in (7, 9)]
    individual_and_pair_counts = []
    unions = []
    for ds in clocks:
        sets = [blocked(d, 6, 19) for d in ds]
        assert sets[0] == sets[-1]
        individual_and_pair_counts.append(intersection_counts(sets, 1) +
                                          intersection_counts(sets, 2))
        merged = sets[:-1]
        assert sum(map(len, merged)) == 12
        assert sum(intersection_counts(merged, 2)) == 4
        assert sum(intersection_counts(merged, 3)) == int(9 in ds)
        unions.append(set.union(*merged))
    assert individual_and_pair_counts[0] == individual_and_pair_counts[1]
    assert set(range(1, 10)) - unions[0] == {6}
    assert set(range(1, 10)) == unions[1]
    assert clearance(clocks[0], 6, 19) == 4
    assert clearance(clocks[1], 3, 10) == 2
    print("Matched six-hand clocks: identical pair counts, 2 versus 0 surviving times.")


def prime_grid_test():
    cases = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        classes = range(1, (p + 1) // 2)
        for mask in range(1 << len(classes)):
            occupied = {d for d in classes if mask & (1 << (d - 1))}
            for n in range(2, p + 2):
                h = (p - 1) // n
                expected = {a for a in classes
                            if all(n * ticks(a * d, p) >= p for d in occupied)}
                survived = {ticks(pow(x, -1, p), p) for x in classes
                            if all(ticks(i * x, p) not in occupied for i in range(1, h + 1))}
                assert expected == survived
                if h <= 3:
                    layers = [{x for x in classes if ticks(i * x, p) in occupied}
                              for i in range(1, h + 1)]
                    count = len(classes)
                    for order in range(1, h + 1):
                        count += (-1) ** order * sum(intersection_counts(layers, order))
                    assert count == len(expected)
                cases += 1
    print(f"{cases:,} prime-grid pattern tests, including equality at the radius.")


def cycle_example():
    n, p = 12, 31
    differences = [*range(1, 9), 23, 24, 25]
    remaining = set(range(1, (p + 1) // 2))
    lengths = []
    while remaining:
        x = next(iter(remaining))
        length = 0
        while x in remaining:
            remaining.remove(x)
            x = ticks(2 * x, p)
            length += 1
        lengths.append(length)
    assert lengths == [5, 5, 5]
    assert len({ticks(d, p) for d in differences}) == 8
    assert clearance(differences, 7, p) == 3 and 3 * n >= p
    print("12-hand cycle witness: 7/31, nearest gap 3/31.")


def shared_grid_rule():
    count = 0
    for speeds in combinations(range(-3, 6), 4):
        for red in speeds:
            ds = [abs(v - red) for v in speeds if v != red]
            for q in range(2, 26):
                h = (q - 1) // len(speeds)
                units = [a for a in range(1, q) if gcd(a, q) == 1]
                labels = {v % q for v in speeds}
                good = {a for a in units if len(speeds) * clearance(ds, a, q) >= q}
                alone = all(d % q for d in ds)
                by_holes = {pow(x, -1, q) for x in units if alone and
                            all((red + j * x) % q not in labels
                                for j in range(-h, h + 1) if j)}
                assert good == by_holes
                count += 1
    print(f"{count:,} direct prime and composite grid checks with changing red.")


def outside_the_triple():
    ds = (1, 2, 3, 5, 7, 8, 18)
    grouped = {ticks(d, 25) for d in ds}
    triples = [(a, tuple(sorted(d for d in grouped if 8 * ticks(a * d, 25) < 25)))
               for a in range(1, 13)]
    assert [(a, group) for a, group in triples if len(group) >= 3] == [(1, (1, 2, 3))]
    qs = {d + e for d, e in combinations(ds, 2)}
    incident = {d + e for d, e in combinations(ds, 2) if d <= 3 or e <= 3}
    winners = {q: [a for a in range(1, q) if 8 * clearance(ds, a, q) >= q] for q in qs}
    assert not winners[25] and not any(winners[q] for q in incident)
    assert {q: a for q, a in winners.items() if a} == {
        13: [3, 10], 15: [4, 11], 23: [4, 19], 26: [6, 20]
    }
    assert clearance(ds, 3, 13) == 2
    print("Eight-hand clock: all 12 pair sums touching the triple fail; four outside sums win.")


def denominator_cutoffs():
    for n in range(3, 16):
        for cutoff in (1, 3, 8, 13, 20):
            large = 2 * lcm(n - 1, *range(1, cutoff + 1))
            ds = [*range(1, n - 1), large]
            assert all(large % q == 0 for q in range(1, cutoff + 1))
            a, q = large // (n - 1), large + 1
            assert clearance(ds, a, q) == a and n * a >= q
    print("65 fixed-menu obstructions with explicit larger pair-sum witnesses.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    matched_clocks()
    shared_grid_rule()
    outside_the_triple()
    prime_grid_test()
    cycle_example()
    denominator_cutoffs()
