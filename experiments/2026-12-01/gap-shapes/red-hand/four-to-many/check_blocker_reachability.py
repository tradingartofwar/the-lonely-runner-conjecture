"""Exact checks for blocker switches at a fixed clearance threshold."""
from collections import defaultdict, deque
from fractions import Fraction
from itertools import combinations


def ticks(speed, j, q):
    return min(speed*j % q, -speed*j % q)


def clears(speed, j, q, target):
    return ticks(speed, j, q) * target.denominator >= target.numerator * q


def endpoint_witness(speeds, target):
    # At the first passing time after zero, a hand leaves the open forbidden arc.
    p, q = target.as_integer_ratio()
    for d in speeds:
        for k in range(d):
            j, modulus = q*k + p, q*d
            if all(clears(v, j, modulus, target) for v in speeds):
                return Fraction(j, modulus)
    return None


def graph_result(speeds, pairs, target):
    predecessors = defaultdict(set)
    winners = set()
    for pair in pairs:
        a, b = pair
        q = a+b
        for j in range(1, q//2 + 1):
            if not clears(a, j, q, target):  # Paired phases are opposite.
                continue
            blockers = [d for d in speeds if not clears(d, j, q, target)]
            if not blockers:
                winners.add(pair)
                break  # Outgoing edges of a successful node are unnecessary.
            for c in blockers:
                for old in pair:
                    predecessors[tuple(sorted((old, c)))].add(pair)
    reached = winners.copy()
    queue = deque(winners)
    while queue:
        for previous in predecessors[queue.popleft()]:
            if previous not in reached:
                reached.add(previous)
                queue.append(previous)
    return reached


def check_descent(speeds, pairs, target, witness):
    turns = {d: int(d*witness) for d in speeds}
    values = {}
    for a, b in pairs:
        j, q = turns[a] + turns[b] + 1, a+b
        # Clearance is computed from the physical phases of both hands.
        values[a, b] = Fraction(min(ticks(a, j, q), ticks(b, j, q)), q)
        assert values[a, b] >= target
    checked = 0
    for a, b in pairs:
        j, q = turns[a] + turns[b] + 1, a+b
        for c in speeds:
            if not clears(c, j, q, target):
                left = values[tuple(sorted((a, c)))]
                right = values[tuple(sorted((b, c)))]
                assert min(left, right) < values[a, b]
                checked += 1
    return checked


def main():
    clocks = [ds for size in range(3, 7) for ds in combinations(range(1, 11), size)]
    seed = (1, 4, 5, 6, 7, 11)
    clocks.append(seed)
    panels = feasible = starts = blockers = 0
    for ds in clocks:
        pairs = set(combinations(ds, 2))
        targets = {Fraction(1, len(ds)+1), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2)}
        for target in sorted(targets):
            witness = endpoint_witness(ds, target)
            reached = graph_result(ds, pairs, target)
            assert reached == (pairs if witness is not None else set()), (ds, target)
            panels += 1
            starts += len(pairs)
            if witness is not None:
                feasible += 1
                blockers += check_descent(ds, pairs, target, witness)
    reference = Fraction(4, 13)
    seed_pairs = [(1, 11), (1, 6), (6, 7)]
    for pair, expected in zip(seed_pairs, [Fraction(1, 3), Fraction(2, 7), reference]):
        a, b = pair
        assert Fraction(int(a*reference) + int(b*reference) + 1, a+b) == expected
    print(f"{len(clocks)} clocks, {panels} clock/target cases, {feasible} feasible.")
    print(f"{starts} starting pairs and {blockers} strict-descent comparisons passed.")


if __name__ == "__main__":
    main()
