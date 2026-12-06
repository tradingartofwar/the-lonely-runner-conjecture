"""Forecast same-dial takeovers from parent residues, then check sealed rows directly."""
import argparse
import csv
import hashlib
import io
from collections import Counter
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
RELAY_PANEL = HERE.parents[4] / "research/representation-lab/relay-next-dial/panel.tsv"
SEALED = HERE / "takeover_forecasts.tsv"


def distance(tick, q):
    return min(tick % q, -tick % q)


def fresh_panel():
    for group, n, q in (("A", 9, 13), ("B", 9, 13), ("C", 12, 17)):
        for index in range(1, 33):
            name = f"{group}{index:02d}"

            def rank(v):
                return hashlib.sha256(f"LR7-veto-v1|{name}|{v}".encode()).hexdigest()

            pool = sorted((v for v in range(1, 12*q + 1) if v % q), key=rank)
            speeds = [75] if group == "A" else []
            for residue in range(1, (q + 1)//2):
                if not any(distance(v, q) == residue for v in speeds):
                    speeds.append(next(v for v in pool if distance(v, q) == residue))
            extras = [v for v in pool if v not in speeds]
            speeds.extend(extras[:n - 1 - len(speeds)])
            yield name, n, q, sorted(speeds)


def development_panel():
    with RELAY_PANEL.open() as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            yield (row["case"], int(row["n"]), int(row["q"]),
                   list(map(int, row["opponents"].split(","))))


def children(k, q):
    return [k + j*q for j in range(3) if (k + j*q) % 3]


def predicted_blocks(speeds, n, q, k):
    by_child = {a: [] for a in children(k, q)}
    for v in speeds:
        r = (v*k + q//2) % q - q//2
        if n*abs(r) >= 3*q:
            continue
        lap = (v*k - r)//q
        for a, blockers in by_child.items():
            j = (a - k)//q
            if (lap + j*v) % 3 == 0:
                blockers.append(v)
    return by_child


def vetoes(speeds, n, q, k):
    return [v for v in speeds if v % 3 == 0 and n*distance((v//3)*k, q) < q]


def opens(by_child):
    return any(not blockers for blockers in by_child.values())


def forecasts(name, n, q, speeds):
    first = predicted_blocks(speeds, n, q, 1)
    if opens(first):
        return first, 0, 0, [], [], 0, {}
    appearances = Counter(v for blockers in first.values() for v in blockers)
    v = 75 if name.startswith("A") else min(appearances, key=lambda u: (-appearances[u], u))
    k = distance(pow(v, -1, q) * (q//2), q)
    assert v in appearances and k != 1
    tracked_veto = vetoes(speeds, n, q, k)
    fixed_veto = tracked_veto if k == 5 else vetoes(speeds, n, q, 5)
    pick = k
    if tracked_veto:
        pick = 0 if fixed_veto else 5
    extra = predicted_blocks(speeds, n, q, pick) if pick else {}
    return first, v, k, tracked_veto, fixed_veto, pick, extra


def names(vs):
    return ",".join(map(str, vs))


def blocks_text(by_child):
    return " | ".join(f"{a}={names(vs) or 'clear'}" for a, vs in by_child.items())


def sealed_table():
    out = io.StringIO()
    write = csv.writer(out, delimiter="\t", lineterminator="\n").writerow
    write(["row", "N", "q", "speeds", "first", "tracked", "tracked_k", "veto_tracked",
           "veto_fixed", "chosen_k", "chosen_numerators_and_blockers"])
    for name, n, q, speeds in fresh_panel():
        first, v, k, vt, vf, pick, extra = forecasts(name, n, q, speeds)
        write([name, n, q, names(speeds), blocks_text(first), v or "", k or "",
               names(vt), names(vf), pick or "", blocks_text(extra)])
    return out.getvalue()


def direct_blocks(speeds, n, q, k):
    result = {}
    for a in children(k, q):
        result[a] = []
        for v in speeds:
            phase = Fraction(a*v, 3*q) % 1
            if min(phase, 1-phase) < Fraction(1, n):
                result[a].append(v)
    return result


def replay(panel):
    counts = Counter()
    for name, n, q, speeds in panel:
        counts["rows"] += 1
        first, v, k, vt, vf, pick, extra = forecasts(name, n, q, speeds)
        assert first == direct_blocks(speeds, n, q, 1)
        if opens(first):
            counts["first"] += 1
            continue
        original = direct_blocks(speeds, n, q, k)
        fixed = direct_blocks(speeds, n, q, 5)
        assert all(v not in blockers for blockers in original.values())
        for listed, comparison in ((vt, original), (vf, fixed)):
            both = set.intersection(*(set(x) for x in comparison.values()))
            assert set(listed) == {u for u in both if u % 3 == 0}
        if pick:
            assert extra == direct_blocks(speeds, n, q, pick)
            counts["nominations"] += 1
        else:
            assert vt and vf
            counts["abstain"] += 1
        counts["tracked"] += opens(original)
        counts["fixed"] += opens(fixed)
        counts["chosen"] += opens(extra)
        counts["available"] += opens(original) or opens(fixed)
        counts["unrescued"] += opens(fixed) and not opens(extra)
        counts["switch"] += pick == 5 and k != 5
        counts["rescued"] += opens(extra) and not opens(original)
        assert not opens(original) or opens(extra)
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("forecast", "replay"))
    mode = parser.parse_args().mode
    if mode == "forecast":
        print(sealed_table(), end="")
        return
    assert SEALED.read_text() == sealed_table(), "the saved forecasts must match"
    fresh = list(fresh_panel())
    known = list(development_panel())
    keys = {tuple(row[3]) for row in fresh + known}
    assert len(keys) == len(fresh) + len(known)
    for label, panel in [("Relay", known)] + [
        (g, [row for row in fresh if row[0].startswith(g)]) for g in "ABC"
    ]:
        print(label, dict(sorted(replay(panel).items())))
    # At both new children the relative speed 6 is exactly one ruler from red.
    edge_clock = [6, 9, 12, 15]
    assert not vetoes(edge_clock, 5, 10, 1)
    assert direct_blocks(edge_clock, 5, 10, 1) == {1: [], 11: []}
    for a in children(1, 10):
        assert (Fraction(a*6, 30) % 1) == Fraction(1, 5)


if __name__ == "__main__":
    main()
