"""Independent exact replay for Relay's fixed-budget dial comparison."""
import argparse
import csv
import sys
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from lonely_runner.checker import feasible_intervals


@dataclass(frozen=True)
class Clock:
    case: str
    n: int
    q: int
    speeds: tuple


def read_tsv(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def clocks(path):
    for r in read_tsv(path):
        speeds = tuple(map(int, r["opponents"].split(",")))
        n = int(r["n"])
        assert len(set(speeds)) == len(speeds) == n-1 and min(speeds) > 0
        yield Clock(r["case"], n, int(r["q"]), speeds)


def children(k, q):
    # In a three-way split the three numerators are congruent to k mod q.
    # Exclude the child already present on the q-dial.
    return tuple(F(a, 3*q) for a in (k, k+q, k+2*q) if a % 3)


def clearance(speeds, t):
    q = t.denominator
    return F(min(min(v*t.numerator % q, -v*t.numerator % q) for v in speeds), q)


def check_time(c, intervals, t):
    gap = clearance(c.speeds, t)
    component = next(((a, b) for a, b in intervals if a <= t <= b), None)
    assert (component is not None) == (gap >= F(1, c.n))
    if component is None:
        return gap, "blocked"
    if component[0] == component[1]:
        return gap, "isolated"
    return gap, "positive-window"


def missed_witnesses(c, intervals):
    # Reduced fractions and their reflections are both included; order by denominator, then numerator.
    return [F(a, q) for q in range(2, 3*c.q+1) for a in range(1, q)
            if gcd(a, q) == 1 and check_time(c, intervals, F(a, q))[1] != "blocked"]


def formatted(items):
    return ",".join(map(str, items)) or "-"


def proposals(path, panel):
    """Read published point nominations. Spectral existence statements are scored separately."""
    out = {}
    cases = {c.case: c for c in panel}
    for row in read_tsv(path):
        name, rule = row["case"], row["rule"]
        c = cases[name]
        key = (name, rule)
        if not rule or rule in ("first", "fixed-5") or key in out:
            raise ValueError(f"Missing, reserved or duplicate rule: {key}")
        times = () if row["times"] == "-" else tuple(map(F, row["times"].split(",")))
        if (len(times) > 2 or len(times) != len(set(times)) or
            any(not 0 < t < 1 or t in children(1, c.q) for t in times)):
            raise ValueError(f"Invalid two-new-time allowance: {key}")
        out[key] = times, row["selection_work"]
    for rule in {rule for _, rule in out}:
        if any((c.case, rule) not in out for c in panel):
            raise ValueError(f"Missing {rule} rows; use '-' for an explicit abstention")
    return out


def scores(panel, nominations):
    yield ("case", "rule", "status", "candidate_count", "times", "clearances", "point_results",
           "witnesses_through_3q", "first_untried_witness", "isolated_on_circle",
           "positive_components_on_circle", "selection_work")
    for c in panel:
        intervals = feasible_intervals(c.speeds, F(1, c.n))
        witnesses = missed_witnesses(c, intervals)
        assert not any(c.q % t.denominator == 0 for t in witnesses), c.case
        isolated = [a for a, b in intervals if a == b]
        positive_count = sum(a < b for a, b in intervals)
        first = children(1, c.q)
        rules = [("first", first, "fixed"), ("fixed-5", children(5, c.q), "fixed")]
        rules.extend((rule, ts, work) for (name, rule), (ts, work) in nominations.items() if name == c.case)
        first_hit = False
        for rule, times, work in rules:
            status = "first-probe-hit" if rule != "first" and first_hit else ""
            if status:
                times = ()
            results = [check_time(c, intervals, t) for t in times]
            hit = any(k != "blocked" for _, k in results)
            if not status:
                status = "hit" if hit else ("abstain" if not times else "miss")
            if rule == "first":
                first_hit = hit
            untried = next((t for t in witnesses if t not in (*first, *times)), "-")
            yield (c.case, rule, status, len(times), formatted(times),
                   formatted(g for g, _ in results), formatted(k for _, k in results),
                   len(witnesses), untried, formatted(isolated), positive_count, work)


def verify_blocker_claims(panel, path):
    lookup = {c.case: c for c in panel}
    for row in read_tsv(path):
        c, t = lookup[row["case"]], F(row["time"])
        expected = () if row["strict_blockers"] == "-" else tuple(map(int, row["strict_blockers"].split(",")))
        actual = tuple(sorted(v for v in c.speeds if clearance((v,), t) < F(1, c.n)))
        if actual != expected:
            raise ValueError(f'{c.case} {row["rule"]} {t}: expected {expected}, found {actual}')


def score_sealed_lr7():
    panel = list(clocks(HERE / "panel.tsv"))
    calls = proposals(HERE / "lr7-nominations.tsv", panel)
    claim_path = HERE / "lr7-blocker-claims.tsv"
    verify_blocker_claims(panel, claim_path)
    rows = read_tsv(claim_path)
    claim_points = {(r["case"], r["rule"], F(r["time"])) for r in rows}
    seen = set()
    yield ("case", "first_hits", "fixed_hits", "lr7_hits", "result", "first_times", "fixed_times",
           "lr7_times", "first_clearances", "fixed_clearances", "lr7_clearances")
    for c in panel:
        def probe(rule, times):
            seen.update((c.case, rule, t) for t in times)
            gaps = [clearance(c.speeds, t) for t in times]
            return [t for t, g in zip(times, gaps) if g >= F(1, c.n)], gaps
        first = children(1, c.q)
        first_hits, first_gaps = probe("first", first)
        fixed = () if first_hits else children(5, c.q)
        nominated, _ = calls[c.case, "LR7"]
        if first_hits and nominated:
            raise ValueError(f"{c.case} nominated extra times after first hit")
        if nominated:
            k = nominated[0].numerator % c.q
            assert tuple(nominated) == children(k, c.q) and k != 1
        fixed_hits, fixed_gaps = probe("fixed-5", fixed)
        lr7_hits, lr7_gaps = probe("LR7", nominated)
        if first_hits:
            status = "first"
        elif fixed_hits and lr7_hits:
            status = "both"
        elif lr7_hits:
            status = "LR7 only"
        elif fixed_hits:
            status = "fixed only"
        else:
            status = "neither"
        yield (c.case, formatted(first_hits), formatted(fixed_hits), formatted(lr7_hits), status,
               formatted(first), formatted(fixed), formatted(nominated),
               formatted(first_gaps), formatted(fixed_gaps), formatted(lr7_gaps))
    assert seen == claim_points and len(claim_points) == len(rows)


def score_dream_points():
    panel = list(clocks(HERE / "panel.tsv"))
    calls = proposals(HERE / "dream-nominations.tsv", panel)
    yield ("case", "status", "time", "clearance", "strict_blockers", "edge_hands",
           "point_type", "fixed_hit", "selection_work")
    for c in panel:
        ruler = F(1, c.n)
        nominated, work = calls[c.case, "Dream Team"]
        first_hit = any(clearance(c.speeds, t) >= ruler for t in children(1, c.q))
        if first_hit:
            assert not nominated
            yield (c.case, "first", "-", "-", "-", "-", "-", "-", work)
            continue
        fixed_hit = any(clearance(c.speeds, t) >= ruler for t in children(5, c.q))
        if not nominated:
            yield (c.case, "abstain", "-", "-", "-", "-", "-", fixed_hit, work)
            continue
        den = nominated[0].denominator
        assert all(t.denominator == den for t in nominated)
        assert den <= 3*c.q and den not in (c.q, 2*c.q, 3*c.q)
        for t in nominated:
            gap = clearance(c.speeds, t)
            blockers = [v for v in c.speeds if clearance((v,), t) < ruler]
            edges = [v for v in c.speeds if clearance((v,), t) == ruler]
            if blockers:
                kind = "blocked"
            else:
                sides = {(v*t) % 1 for v in edges}
                kind = "isolated" if len(sides) == 2 else "positive-window"
            yield (c.case, "hit" if not blockers else "miss", t, gap, formatted(blockers),
                   formatted(edges), kind, fixed_hit, work)


def verify_published_controls(panel):
    published = {"S27-F8": (F(5, 14), F(1, 7)), "S28-13-5": (F(5, 11), F(2, 11)),
                 "S28-13-7": (F(1, 14), F(3, 14)), "consecutive-0-8": (F(1, 9), F(1, 9))}
    for c in panel:
        t, gap = published[c.case]
        found, kind = check_time(c, feasible_intervals(c.speeds, F(1, c.n)), t)
        assert found == gap and kind == ("isolated" if c.case == "consecutive-0-8" else "positive-window")


def check_matched_control():
    p, r, t = F(1, 4), F(39, 148), F(13, 37)
    for q in (5, 10, 15):
        assert all((7*k) % q == (37*k) % q for k in range(q))
    for hand, expected, other_gap in [(7, [(p, p)], F(11, 37)), (37, [(p, r)], F(0))]:
        c = Clock(f"matched-{hand}", 4, 5, (1, 2, hand))
        full = feasible_intervals(c.speeds, p)
        clipped = [(max(a, p), min(b, r)) for a, b in full if a <= r and p <= b]
        assert clipped == expected and check_time(c, full, t)[0] == other_gap
        assert (p, p) in full if hand == 7 else (p, r) in full


def audit_frozen_points():
    # Compare the two sealed point-prediction arms with the fixed fallback.
    panel = list(clocks(HERE / "panel.tsv"))
    noms = {}
    for filename in ("lr7-nominations.tsv", "dream-nominations.tsv"):
        noms.update(proposals(HERE / filename, panel))
    return scores(panel, noms)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frozen-nominations", type=Path,
                        help="score the fresh panel with this table of pre-replay nominations")
    parser.add_argument("--blocker-claims", type=Path, help="verify a frozen table of strict blockers")
    parser.add_argument("--sealed-lr7", action="store_true",
                        help="verify only LR7's publicly named times and strict blockers; no denominator scan")
    parser.add_argument("--sealed-dream", action="store_true",
                        help="verify only the Dream Team's published point nominations")
    parser.add_argument("--audit-frozen-points", action="store_true",
                        help="full circle and denominator audit for both frozen point rules")
    args = parser.parse_args()
    if args.audit_frozen_points:
        if args.sealed_lr7 or args.sealed_dream or args.frozen_nominations or args.blocker_claims:
            parser.error("Use --audit-frozen-points alone.")
        csv.writer(sys.stdout, delimiter="\t", lineterminator="\n").writerows(audit_frozen_points())
        return
    if args.sealed_dream:
        if args.sealed_lr7 or args.frozen_nominations or args.blocker_claims:
            parser.error("Use --sealed-dream alone.")
        csv.writer(sys.stdout, delimiter="\t", lineterminator="\n").writerows(score_dream_points())
        return
    if args.sealed_lr7:
        if args.frozen_nominations or args.blocker_claims:
            parser.error("Use --sealed-lr7 alone.")
        csv.writer(sys.stdout, delimiter="\t", lineterminator="\n").writerows(score_sealed_lr7())
        return
    if args.blocker_claims and not args.frozen_nominations:
        parser.error("Blocker forecasts refer to the fresh panel.")
    check_matched_control()
    fresh = args.frozen_nominations
    panel = list(clocks(HERE / ("panel.tsv" if fresh else "controls.tsv")))
    nominations = proposals(fresh, panel) if fresh else {}
    if fresh and not nominations:
        parser.error("Supply the published nominations, including explicit abstentions.")
    if args.blocker_claims:
        verify_blocker_claims(panel, args.blocker_claims)
    if not fresh:
        verify_published_controls(panel)
    csv.writer(sys.stdout, delimiter="\t", lineterminator="\n").writerows(scores(panel, nominations))


if __name__ == "__main__":
    main()
