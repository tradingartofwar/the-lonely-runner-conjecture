"""Write the two speed-only forecast tables to stdout. Does not call the exact checker."""
import argparse
import csv
import io
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path

from overlap import inspect, low_half, ranked_cells
from check_farey_spell_budget import endpoints, GRID_CONTROL, HARD

HERE = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Case:
    name: str
    red: int
    speeds: tuple
    n: int
    b: int
    d: int


def ranked(name, lineup, red, count):
    speeds = tuple(sorted(abs(v-red) for v in lineup if v != red))
    for rank, (_, b, d) in enumerate(ranked_cells(speeds, len(lineup))[:count], 1):
        yield Case(f"{name}-r{red}-rank{rank}", red, speeds, len(lineup), *low_half(b, d))


def cases():
    yield from ranked("dot", (0, *GRID_CONTROL), 0, 2)
    yield from ranked("lr7", (0, *HARD), 0, 1)
    yield Case("triple", 0, (1, 7, 10, 13), 5, 4, 3)
    yield Case("edge-touch", 0, tuple(range(1, 19)), 19, 1, 18)
    for first in (121, 125):
        for second in (330, 334):
            edits = {123: first, 332: second}
            lineup = (0, *(edits.get(v, v) for v in GRID_CONTROL))
            for red in (0, 77):
                yield from ranked(f"edit-{first}-{second}", lineup, red, 2)


def tsv(rows):
    f = io.StringIO()
    csv.writer(f, delimiter="\t", lineterminator="\n").writerows(rows)
    return f.getvalue()


def tables():
    summary = [("case", "cell_start", "cell_end", "old_budget/cell", "same_center_credit/cell",
                "distinct_center_credit/cell", "clear/cell", "status", "centers", "links_used",
                "links_to_positive", "first_positive_guarantee/cell")]
    credits = [("case", "link", "speed_a(i,j)", "speed_b(i,j)", "determinant", "shared_time",
                "shared_time/cell")]
    for c in cases():
        r = inspect(c.speeds, c.n, c.b, c.d)
        L = r["size"]
        margin = L-r["base"]
        prefix = 0 if margin > 0 else None
        first_margin = margin if prefix == 0 else None
        for k, e in enumerate(r["forest"], 1):
            margin += e.credit
            if prefix is None and margin > 0:
                prefix, first_margin = k, margin
            credits.append((c.name, k, e.left.label(), e.right.label(), e.det, e.credit, e.credit/L))
        summary.append((c.name, *endpoints(c.b, c.d), r["old"]/L, r["coincident"]/L, r["credit"]/L,
                        r["clear"]/L, r["kind"], len(r["kept"]), len(r["forest"]), prefix,
                        first_margin/L if first_margin is not None else None))
    return tsv(summary), tsv(credits)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--credits", action="store_true", help="write the selected pairs and exact deductions")
    args = parser.parse_args()
    print(tables()[int(args.credits)], end="")
