"""Exact frequency certificates on the eight Lab panels through relay-peak-v1."""

from collections import defaultdict
from csv import DictReader
from fractions import Fraction
from pathlib import Path

LAB = Path(__file__).resolve().parents[2] / "representation-lab" / "relay-next-dial"
PANELS = ("panel", "fresh-panel", "additive-panel", "barrier-panel",
          "screen-panel", "search-panel", "window-panel", "peak-panel")


def wave(speeds, plus=None):
    """Coefficients of prod(1-z^v), with a plus at the specified index."""
    coeff = {0: 1}
    for i, v in enumerate(speeds):
        sign = 1 if i == plus else -1
        new = defaultdict(int, coeff)
        for k, value in coeff.items():
            new[k + v] += sign * value
        coeff = {k: value for k, value in new.items() if value}
    return coeff


def dot(f, g):
    return sum(value * g.get(k, 0) for k, value in f.items())


def data(speeds):
    p = wave(speeds)
    waves = [wave(speeds, i) for i in range(len(speeds))]
    return dot(p, p), [[dot(f, g) for g in waves] for f in waves]


def below_threshold(x, n):
    """Exact x < cot(pi/n)^2 via cot(3 theta)^2, increasing in x > 3."""
    assert n in (9, 12)
    return x <= 3 or x * (x - 3)**2 < (3*x - 1)**2 * {9: Fraction(1, 3), 12: 1}[n]


def correlated_score(a, gram):
    """For K = 3a I + offdiag(G), return 3 tr(K^-1 G) if K is positive definite."""
    m = len(gram)
    rows = []
    for i, g in enumerate(gram):
        k = list(g)
        k[i] = 3 * a
        rows.append(list(map(Fraction, k + g)))
    for i in range(m):
        pivot = rows[i][i]
        if pivot <= 0:
            return None
        rows[i] = [x / pivot for x in rows[i]]
        for j in range(m):
            factor = rows[j][i]
            if j != i and factor:
                rows[j] = [x - factor*y for x, y in zip(rows[j], rows[i])]
    return 3 * sum(rows[i][m+i] for i in range(m))


def pair_example(speeds, a, gram):
    rest = [v for v in speeds if v not in (53, 172)]
    assert len(rest) == 9
    total = sum(row[i] for i, row in enumerate(gram))
    plus = wave(rest + [225])
    minus = wave(rest + [119])
    u, w = dot(plus, plus), dot(minus, minus)
    assert (a, total, u, w) == (1308, 18308, 844, 1632)
    assert u * w < 1174**2
    upper = Fraction(total - u - w + 2*1174, a)
    assert below_threshold(upper, 12)
    assert not below_threshold(Fraction(total, a), 12)
    assert all(any(v % d == 0 for v in speeds) for d in range(2, 13))
    assert min(min(v % 15, -v % 15) for v in speeds) == 3
    print("17-X4: A, trace, sum energy, difference energy, pair upper", a, total, u, w, upper)


def main():
    totals = [0, 0, 0]
    for name in PANELS:
        count = diagonal = combined = 0
        gains = []
        with (LAB / (name + ".tsv")).open(encoding="utf-8") as stream:
            for line in DictReader(stream, delimiter="\t"):
                speeds = list(map(int, line["opponents"].split(",")))
                n = int(line["n"])
                assert len(speeds) == n - 1
                a, gram = data(speeds)
                trace = sum(row[i] for i, row in enumerate(gram))
                base = below_threshold(Fraction(trace, a), n)
                score = correlated_score(a, gram)
                improved = score is not None and below_threshold(score, n)
                count += 1
                diagonal += base
                combined += base or improved
                if improved and not base:
                    gains.append(line["case"])
                if line["case"] == "17-X4":
                    pair_example(speeds, a, gram)
        print(name, count, diagonal, combined, gains)
        totals = [x+y for x, y in zip(totals, (count, diagonal, combined))]
    print("Totals: rows, diagonal, either", *totals)
    speeds = list(range(1, 9))
    a, g = data(speeds)
    assert not below_threshold(Fraction(sum(row[i] for i, row in enumerate(g)), a), 9)
    score = correlated_score(a, g)
    assert score is None or not below_threshold(score, 9)
    assert min(min(v % 9, -v % 9) for v in speeds) == 1
    print("0 through 8: both strict tests abstain, 1/9 clears exactly")


if __name__ == "__main__":
    main()
