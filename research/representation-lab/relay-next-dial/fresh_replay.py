"""Validate Relay's December 6 freeze and score only guesses reached before stopping."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import sys

from retry import HERE, clocks, grid, read_tsv, replay_panel, report


def factor(remaining):
    modes = {0}
    selected = []
    work = 0
    for _ in range(min(6, len(remaining))):
        work += len(remaining)
        _, speed = max((len(modes | {x + v for x in modes}), v) for v in remaining)
        modes |= {x + speed for x in modes}
        selected.append(speed)
        remaining.remove(speed)
    return selected, len(modes), work


def check_freeze():
    for name, digest in [
        ("panel", "abb88985af9c2a8c400b76518f71e27efbb1928391355ecc87786f3ef7fcbacb"),
        ("forecasts", "fbb4bb32a706b13d796bdb3b7c41c59fa14f5567727a9e1f8287c0feefd21fa5"),
        ("generators", "a5ed085af15eb08c04f3b3c30c57f0819281064dd7202356658d078b31c74a18"),
    ]:
        assert sha256((HERE / f"fresh-{name}.tsv").read_bytes()).hexdigest() == digest
    panel = list(clocks(HERE / "fresh-panel.tsv"))
    assert len(panel) == len({c.speeds for c in panel}) == 16
    assert not {c.speeds for c in panel}.intersection(c.speeds for c in clocks(HERE / "panel.tsv"))
    labels = read_tsv(HERE / "fresh-panel.tsv")
    forecasts = read_tsv(HERE / "fresh-forecasts.tsv")
    generators = read_tsv(HERE / "fresh-generators.tsv")
    calls, branches, strata = {}, {}, {}
    work = {rule: Counter() for rule in ("baseline", "product")}
    for c, label, row, gen in zip(panel, labels, forecasts, generators, strict=True):
        assert c.case == row["case"] == gen["case"]
        strata[c.case] = label["stratum"]
        sums = Counter(a+b for a, b in combinations(c.speeds, 2))
        assert sum(k > 1 for k in sums.values()) == int(label["repeated_pair_sums"])
        assert max(sums.values()) == int(label["max_pair_sum_multiplicity"])
        ticks = grid(c.q)
        assert len(ticks) == int(row["grid"])
        remaining = set(c.speeds)
        factors = []
        for i in (1, 2):
            speeds, size, options = factor(remaining)
            assert speeds == list(map(int, gen[f"G{i}"].split(",")))
            assert size == int(row[f"modes{i}"])
            factors.append((size, options))
        for rule, prefix, count in (("baseline", "grd6", 1), ("product", "product", 2)):
            times = tuple(F(row[f"{prefix}_{j}"]) for j in ("first", "second"))
            assert times[0] != times[1] and all(t in ticks for t in times)
            calls[c.case, rule] = times
            w = work[rule]
            w["reported_certificates"] += min(F(row[f"upper{i}"]) for i in range(1, count+1)) < 1
            w["grid"] += len(ticks)
            for size, options in factors[:count]:
                w["options"] += options
                w["entries"] += size**2
                w["modes_evaluated"] += size*len(ticks)
        entries = row["conditional_nearest_speed:retry:checks"].split(",")
        choices = {}
        for entry in entries:
            v, t, tests = entry.split(":")
            choices[int(v)] = (None if t == "-" else F(t), int(tests))
        assert len(entries) == len(choices) and set(choices) == set(c.speeds)
        branches[c.case] = choices
    return panel, calls, branches, strata, work


def main():
    panel, calls, branches, strata, work = check_freeze()
    print(work, file=sys.stderr)
    rows = list(replay_panel(panel, calls))
    for row in rows:
        name = row["case"]
        row["stratum"] = strata[name]
        if row["rule"] == "simple" and row["result"] != "first":
            blocker = min(map(int, row["blockers1"].split(",")))
            live = branches[name][blocker]
            assert live == (row["second"], row["single_hand_tests"]), (name, live, row)
    for group in ("O", "R"):
        for rule in ("baseline", "simple", "product"):
            subset = [r for r in rows if r["rule"] == rule and r["stratum"] == group]
            print(group, rule, Counter(r["result"] for r in subset),
                  "queries", sum(r["guesses"] for r in subset), file=sys.stderr)
    report(rows)


if __name__ == "__main__":
    main()
