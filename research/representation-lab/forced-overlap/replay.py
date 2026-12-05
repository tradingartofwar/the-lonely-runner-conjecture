"""Check frozen speed predictions against exact closed time intervals."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import gcd

from forecast import HERE, cases, tables, tsv
from overlap import inspect
from check_farey_spell_budget import endpoints
from lonely_runner.checker import feasible_intervals


@lru_cache(maxsize=32)
def safe_period(speeds, n):
    return feasible_intervals(speeds, F(1, n))


def check_cell(speeds, n, b, d):
    l, r = endpoints(b, d)
    windows = [(max(l, x), min(r, y)) for x, y in safe_period(speeds, n) if x <= r and l <= y]
    length = sum((y-x for x, y in windows), F(0))
    kind = "positive" if length else ("isolated" if windows else "shut")
    return kind, length, windows


def audit_weights(r, n, b, d):
    # Rebuild each collision lap and clip explicitly, only on the checker side.
    l, h = endpoints(b, d)
    spells = {}
    for s in r["kept"]:
        k = l.numerator*s.i + h.numerator*s.j
        spells[s] = (max(l, (F(k)-F(1, n))/s.v), min(h, (F(k)+F(1, n))/s.v))
    weights = {(e.left, e.right): e.credit for e in r["edges"]}
    for a, b in combinations(spells, 2):
        x, y = spells[a]
        u, v = spells[b]
        direct = max(F(0), min(y, v)-max(x, u))
        assert direct == weights.get((a, b), 0), (a, b, direct)


def check_frozen():
    for content, name in zip(tables(), ("forecasts.tsv", "credits.tsv")):
        if content != (HERE / name).read_text():
            raise ValueError(f"Speed-only output differs from frozen {name}")
    rows = [("case", "predicted", "checked", "predicted_clear/cell", "exact_clear/cell",
             "exact_clear_time", "all_closed_clear_windows", "match")]
    for c in cases():
        r = inspect(c.speeds, c.n, c.b, c.d)
        kind, length, windows = check_cell(c.speeds, c.n, c.b, c.d)
        match = kind == r["kind"] and length == r["clear"]
        rows.append((c.name, r["kind"], kind, r["clear"]/r["size"], length/r["size"], length,
                     " ".join(f"[{x},{y}]" for x, y in windows), "yes" if match else "MISS"))
        audit_weights(r, c.n, c.b, c.d)
    return rows


def small_clock_audit():
    # Every indicated lineup, every ordered coprime denominator pair.
    count = 0
    for n in range(3, 7):
        for speeds in combinations(range(1, n+4), n-1):
            for b in range(1, n+1):
                for d in range(1, n+1):
                    if b == d or gcd(b, d) != 1:
                        continue
                    r = inspect(speeds, n, b, d)
                    kind, length, _ = check_cell(speeds, n, b, d)
                    assert (kind, length) == (r["kind"], r["clear"]), (speeds, n, b, d)
                    audit_weights(r, n, b, d)
                    count += 1
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit", action="store_true", help="also run exhaustive small-clock checks")
    args = parser.parse_args()
    rows = check_frozen()
    print(tsv(rows), end="")
    if any(row[-1] == "MISS" for row in rows[1:]):
        raise SystemExit("One or more forecasts missed")
    if args.audit:
        import sys
        print(f"{small_clock_audit()} small clock/cell comparisons passed.", file=sys.stderr)
