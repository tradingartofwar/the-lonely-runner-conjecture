"""Retrospective audit of the Lab's four published panels, using exact arithmetic."""

import csv
from fractions import Fraction
from pathlib import Path


LAB = Path(__file__).resolve().parents[2] / "representation-lab" / "relay-next-dial"


def read(name):
    with (LAB / name).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def clearance(speeds, t):
    return min(min((v * t) % 1, (-v * t) % 1) for v in speeds)


def panel(filename):
    return {row["case"]: tuple(map(int, row["opponents"].split(",")))
            for row in read(filename)}


def small_dials(clocks):
    hits = {}
    for case, speeds in clocks.items():
        n = len(speeds) + 1
        for d in range(2, n + 1):
            if all(v % d for v in speeds):
                hits[case] = Fraction(1, d)
                break
    return hits


def original_replay(clocks, small):
    common = set()
    fixed = set()
    new = set()
    sparse = set()
    for row in read("lr7-results.tsv"):
        case = row["case"]
        if row["first_hits"] != "-":
            common.add(case)
        if row["fixed_hits"] != "-":
            fixed.add(case)
    for row in read("dream-results.tsv"):
        case = row["case"]
        if row["time"] == "-":
            continue
        t = Fraction(row["time"])
        gap = clearance(clocks[case], t)
        assert gap == Fraction(row["clearance"])
        hit = gap >= Fraction(1, len(clocks[case]) + 1)
        assert hit == (row["status"] == "hit")
        if hit:
            new.add(case)
    for row in read("neon-point-results.tsv"):
        if row["group"] != "fresh" or row["arm"] != "sparse":
            continue
        case = row["case"]
        gap = clearance(clocks[case], Fraction(row["time"]))
        if gap >= Fraction(1, len(clocks[case]) + 1):
            sparse.add(case)
    print("Common hits", sorted(common))
    print("New vs fixed", len(common | new), len(common | fixed))
    print("Gains", sorted(new - fixed), "losses", sorted(fixed - new))
    print("Small dial on losses", {k: str(small[k]) for k in sorted(fixed - new)})
    print("Only small vs sparse", sorted(small.keys() - sparse))
    print("Only sparse vs small", sorted(sparse - small.keys()))
    print("Union", len(sparse | small.keys()))


def main():
    total = 0
    for filename in ("panel.tsv", "fresh-panel.tsv", "additive-panel.tsv", "barrier-panel.tsv"):
        clocks = panel(filename)
        small = small_dials(clocks)
        for case, t in small.items():
            speeds = clocks[case]
            assert clearance(speeds, t) >= Fraction(1, len(speeds) + 1)
        print(filename, len(small), "/", len(clocks), "unresolved", sorted(clocks.keys() - small.keys()))
        total += len(small)
        if filename == "panel.tsv":
            original_replay(clocks, small)
    print("Total small-dial hits", total)


if __name__ == "__main__":
    main()
