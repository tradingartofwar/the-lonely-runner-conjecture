"""Replay the two hashed relay-additive-v1 tables in their original order."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import sys

from fresh_replay import factor
from retry import HERE, clocks, grid, read_tsv, replay_panel, report


def main():
    panel = HERE / "additive-panel.tsv"
    forecast = HERE / "additive-forecasts.tsv"
    assert sha256(panel.read_bytes()).hexdigest() == "8c84afadb09970c6ee961e8e3b60cab169b0a5941ea0dd90a6ee9861ea3912a0"
    assert sha256(forecast.read_bytes()).hexdigest() == "3bd14078d2d8bbb7f8926dcd4e2d5406d66d1e254d8ac4e621d020d6f2155df4"
    lineup = list(clocks(panel))
    prior = {c.speeds for name in ("panel.tsv", "fresh-panel.tsv") for c in clocks(HERE / name)}
    assert len({c.speeds for c in lineup} - prior) == len(lineup) == 16
    calls, branches, strata = {}, {}, {}
    work = {(s, r): Counter() for s in "LS" for r in ("baseline", "product")}
    for c, label, row in zip(lineup, read_tsv(panel), read_tsv(forecast), strict=True):
        assert c.case == row["case"]
        s = strata[c.case] = label["stratum"]
        if s == "L":
            low = c
        else:
            assert low.case.replace("L", "S") == c.case
            assert tuple(v + 6*c.q for v in low.speeds) == c.speeds
        assert {min(v%c.q, -v%c.q) for v in c.speeds} == set(range(1, c.q//2+1))
        sums = Counter(a+b for a,b in combinations(c.speeds, 2))
        assert sum(sums[v] for v in c.speeds) == int(label["triples_a_lt_b"])
        assert sum(2*v in c.speeds for v in c.speeds) == int(label["doubles"])
        assert sum(k > 1 for k in sums.values()) == int(label["repeated_pair_sums"])
        assert max(sums.values()) == int(label["max_pair_sum_multiplicity"])
        ticks = grid(c.q)
        assert len(ticks) == int(row["grid"])
        remaining = set(c.speeds)
        factors = [factor(remaining), factor(remaining)]
        assert [f[1] for f in factors] == [int(row[k]) for k in ("modes1", "modes2")]
        for rule, prefix, count in (("baseline", "grd6", 1), ("product", "product", 2)):
            times = tuple(F(row[f"{prefix}_{k}"]) for k in ("first", "second"))
            assert times[0] != times[1] and all(t in ticks for t in times)
            calls[c.case, rule] = times
            w = work[s, rule]
            w["reported_certificates"] += min(F(row[f"upper{i}"]) for i in range(1, count+1)) < 1
            w["grid"] += len(ticks)
            evals = sum(size*len(ticks) for _, size, _ in factors[:count])
            assert evals == int(row[prefix+"_grid_mode_evals"])
            w["mode_evals"] += evals
            for _, size, options in factors[:count]:
                w["options"] += options
                w["entries"] += size**2
        choices = {}
        for entry in row["conditional_speed:retry:checks"].split(","):
            v, t, tests = entry.split(":")
            assert int(v) not in choices
            choices[int(v)] = (None if t == "-" else F(t), int(tests))
        assert set(choices) == set(c.speeds)
        branches[c.case] = choices
    rows = list(replay_panel(lineup, calls))
    for row in rows:
        name = row["case"]
        row["stratum"] = strata[name]
        if row["rule"] == "simple" and row["result"] != "first":
            blocker = min(map(int, row["blockers1"].split(",")))
            assert branches[name][blocker] == (row["second"], row["single_hand_tests"])
    for s in "LS":
        for rule in ("baseline", "simple", "product"):
            subset = [r for r in rows if r["rule"] == rule and r["stratum"] == s]
            print(s, rule, Counter(r["result"] for r in subset),
                  "queries", sum(r["guesses"] for r in subset),
                  "scans", sum(r["single_hand_tests"] for r in subset),
                  work[s, "baseline" if rule == "simple" else rule], file=sys.stderr)
    report(rows)


if __name__ == "__main__":
    main()
