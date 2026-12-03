"""Exact checks illustrating the general short-relation proof. Standard library only."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, gcd


def determinant(rows):
    if not rows:
        return 1
    return sum((-1)**i * value *
               determinant([row[:i] + row[i+1:] for row in rows[1:]])
               for i, value in enumerate(rows[0]))


def rank(rows):
    if not rows:
        return 0
    for size in range(min(len(rows), len(rows[0])), 0, -1):
        for chosen in combinations(rows, size):
            for columns in combinations(range(len(rows[0])), size):
                if determinant([[row[c] for c in columns] for row in chosen]):
                    return size
    return 0


def eliminate_newcomers(rows, columns):
    restricted = [[row[c] for c in columns] for row in rows]
    size = rank(restricted)
    if size == 0:
        return rows
    for indices in combinations(range(len(rows)), size):
        for pivots in combinations(columns, size):
            if determinant([[rows[i][c] for c in pivots] for i in indices]):
                break
        else:
            continue
        break
    result = []
    for i in range(len(rows)):
        if i in indices:
            continue
        group = [rows[j] for j in (*indices, i)]
        coefficients = [
            (-1)**j * determinant([[row[c] for c in pivots]
                                   for row in group[:j] + group[j+1:]])
            for j in range(size + 1)
        ]
        result.append([sum(a * b for a, b in zip(coefficients, col))
                       for col in zip(*group)])
    return result


def elimination_checks():
    # Independent second differences on six equally spaced speeds.
    rows = [[(1, -2, 1)[j-i] if 0 <= j-i < 3 else 0
             for j in range(6)] for i in range(4)]
    speeds = (10, 13, 16, 19, 22, 25)
    count = 0
    for size in range(4):
        for columns in combinations(range(len(speeds)), size):
            survivors = eliminate_newcomers(rows, columns)
            restricted_rank = rank([[row[c] for c in columns] for row in rows])
            assert rank(survivors) == len(rows) - restricted_rank
            for v in survivors:
                assert all(v[c] == 0 for c in columns)
                assert sum(v) == sum(c*x for c, x in zip(v, speeds)) == 0
                assert max(map(abs, v)) <= factorial(size+1) * 2**(size+1)
            count += 1
    print(f"{count} elimination tests, including deficient restrictions.")


def clearance(speeds, red, t):
    phases = [(v-red)*t % 1 for v in speeds if v != red]
    return min(min(x, 1-x) for x in phases)


def constructed_core():
    n, h = 10, 3
    k, L = n-1, n**6
    B = factorial(h+1) * (k*L)**(h+1)
    Q = B + 13
    core = (0, *(Q**i for i in range(n-h-1)))
    # The new speeds include an exact midpoint, a negative speed and a noninteger.
    speeds = (*core, Fraction(Q+1, 2), -Q**2 - Q, Fraction(7*Q+3, 11))
    assert len(set(speeds)) == n and h < k//2
    for i in range(1, len(core)):
        assert B * sum(core[:i]) < core[i]
    for red in speeds:
        found = False
        for q in range(2, 501):
            for a in range(1, q):
                if gcd(a, q) == 1 and clearance(speeds, red, Fraction(a, q)) > Fraction(1, n):
                    found = True
                    break
            if found:
                break
        assert found, red
    print(f"All {n} reds checked directly on a certified core with {h} newcomers.")


def fourier_replay():
    # All calculations here are exact. Compare the constant-term formula to
    # averaging on a finite time grid fine enough to prevent frequency aliasing.
    # Use torus targets with quarter-turn phases so their Fourier factors are i^j.
    L = 3
    for d, quarters in [((1, 2, 4), (1, 2, 0)), ((2, 1, 3), (2, 1, 3)),
                        ((1, 2, 100), (1, 2, 1)), ((1, 7, 70), (2, 2, 1))]:
        weights = {m: comb(2*L, L+m) for m in range(-L, L+1)}
        period = 1 + L * sum(d)
        true_sum = [0, 0, 0, 0]
        grid_sum = [0, 0, 0, 0]
        for m in product(weights, repeat=len(d)):
            harmonic = sum(a*b for a,b in zip(m,d))
            phase = -sum(a*b for a,b in zip(m,quarters)) % 4
            weight = weights[m[0]] * weights[m[1]] * weights[m[2]]
            if harmonic == 0:
                assert phase == 0
                true_sum[phase] += weight
            if harmonic % period == 0:
                grid_sum[phase] += weight
        assert true_sum == grid_sum and true_sum[0] >= weights[0]**3
    print("Translated Fourier means checked exactly on four finite spectra, including off-orbit targets.")


def boundary_examples():
    for n in range(4, 13):
        speeds = tuple(range(n))
        # At a maximum two active magnitudes generate a physical pair sum.
        times = {Fraction(a, x+y) for x,y in combinations(speeds[1:], 2)
                 for a in range(1, x+y)}
        winners = {t for t in times if clearance(speeds, 0, t) >= Fraction(1, n)}
        assert winners == {Fraction(a, n) for a in range(1, n) if gcd(a, n) == 1}
        for q in (5, 101, 1009):
            perturbed = (0, *(v if v % 2 else v + Fraction(1, q) for v in speeds[1:]))
            assert clearance(perturbed, 0, Fraction(q, 2)) == Fraction(1, 2)
    speeds = (0, 1, 2, 3, 4, 7, 8, 9, 10, 60)
    assert all(clearance(speeds, 0, Fraction(a, 11)) < Fraction(1, 10) for a in range(11))
    assert clearance(speeds, 0, Fraction(491, 600)) == Fraction(1, 10)
    print("Harmonic equality cases, perturbations, and the 10-hand repair passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    elimination_checks()
    constructed_core()
    fourier_replay()
    boundary_examples()
