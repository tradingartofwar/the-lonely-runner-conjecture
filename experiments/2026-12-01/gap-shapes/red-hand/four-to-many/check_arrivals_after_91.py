"""Check the 91-to-19 entry sieve on the Lab's recorded panel, using exact arithmetic."""
import csv
from collections import Counter
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import sys

LAB = Path(__file__).resolve().parents[5] / "research/representation-lab/speed-91-handoff"
sys.path.insert(0, str(LAB))
from replay_91 import D, H, T, panel

Q = 1729
H_TICKS = 91


def entry_ticks(v):
    """Forward distance to the next inward edge; zero means entering just after T."""
    return (-H_TICKS - 723*v) % Q


def initial_exit(v):
    tick = (723*v + Q//2) % Q - Q//2
    if -H_TICKS < tick < H_TICKS:
        return T + F(H_TICKS - tick, Q*v)
    return T


def entrants(speeds):
    return [v for v in speeds if 19*entry_ticks(v) < 4*v]


def blockers_at_exit(candidates, t):
    """Call after all initial blockers have had their first exit."""
    elapsed_ticks = Q * (t - T)
    blockers = []
    for v in candidates:
        past_entry = v * elapsed_ticks - entry_ticks(v)
        if past_entry > 0 and 0 < past_entry % Q < 2 * H_TICKS:
            blockers.append(v)
    return blockers


def exit_call(speeds):
    t = max(initial_exit(v) for v in speeds)
    if t > D:
        return "shut", t, []
    blocked = blockers_at_exit(entrants(speeds), t)
    return ("blocked" if blocked else "open"), t, blocked


def gap(v, t):
    return min(v*t % 1, -v*t % 1)


def edge_reference(v):
    """Next inward absolute-time edge from the lap number, independent of the tick sieve."""
    return (ceil(v*T + H) - H)/v


def check_panel():
    with (LAB / "outcomes.tsv").open() as stream:
        reference = {row["clock"]: row for row in csv.DictReader(stream, delimiter="\t")}
    calls = Counter()
    names = set()
    distinct_entrants = set()
    for name, groups in panel():
        names.add(name)
        speeds = [v for group in groups.values() for v in group if v]
        candidates = entrants(speeds)
        assert candidates == [v for v in speeds if edge_reference(v) < D]
        distinct_entrants.update(candidates)
        verdict, t, blocked = exit_call(speeds)
        calls[verdict] += 1
        row = reference[name]
        if verdict == "shut":
            assert row["exact_windows"] == "empty"
            continue
        assert t == F(row["predicted_time"])
        assert sorted(blocked) == sorted(v for v in speeds if gap(v,t) < H)
        spans = [tuple(map(F, interval[1:-1].split(","))) for interval in row["exact_windows"].split()]
        assert (not blocked) == any(a <= t <= b for a,b in spans)
        if name == "late-arrival":
            assert candidates == [1638] and blocked == [1638]
            assert t == F(15049,35986) and gap(1638,t) == F(74,17993)
            new_exit = T + F(182, Q*1638)
            assert new_exit == F(6508,15561) and spans == [(new_exit,D)]
            assert not blockers_at_exit(candidates,new_exit)
            # No later inward edge of any hand before D: the opening lasts through D.
            assert all((ceil(v*new_exit+H)-H)/v >= D for v in speeds)
        if name == "opposite-edge":
            assert verdict == "open" and t == T and spans[0] == (T,T)
        if name in ("one-deadline", "tied-deadline"):
            assert verdict == "open" and t == D and spans == [(D,D)]
    assert names == reference.keys()
    assert calls == {"open":10,"shut":9,"blocked":1}
    assert distinct_entrants == {1638,1901,1903,1927}
    print("Lab cases:", dict(calls), "Distinct new entrants:", sorted(distinct_entrants))


def different_dial():
    # Five hands. Speed 3 is on the outgoing edge at start; 9 reaches the
    # incoming edge at deadline. Speed 10 is initially inside and leaves at e.
    h, start, deadline, e = F(1,5), F(2,5), F(19,45), F(21,50)
    assert (3*start)%1==h and (9*deadline)%1==1-h and (10*e)%1==h
    for v, expected in ((29,F(61,145)), (39,e)):
        opponents = (3,9,10,v)
        next_edge = start + ((-h-v*start)%1)/v
        release = next_edge + 2*h/v
        assert start < next_edge < e < deadline
        assert (release > e) == (v == 29)
        candidate = max(e, release)
        assert candidate == expected and all(gap(d,candidate)>=h for d in opponents)
        # Independent reference: the first safe time must be the left endpoint
        # or a hand's outward edge. Enumerate only for this small test oracle.
        times = {start, deadline}
        for d in opponents:
            for k in range(ceil(d*start-h), int(d*deadline-h)+1):
                times.add((k+h)/d)
        assert min(t for t in times if all(gap(d,t)>=h for d in opponents)) == expected


def checks():
    assert D-T == F(4,19*Q) and H*Q == H_TICKS
    for v in (*range(1,10001), 34092, 37880, 10**80+91):
        d = entry_ticks(v)
        assert 0 <= d < Q and v % Q == (-837*(H_TICKS+d)) % Q
        assert T + F(d,Q*v) == edge_reference(v)
        assert (19*d < 4*v) == (edge_reference(v) < D)
        assert (19*d == 4*v) == (edge_reference(v) == D)
    assert entry_ticks(1638)==0 and entry_ticks(19)==4 and edge_reference(19)==D

    # Entering exactly as another hand exits. The two open blocking intervals
    # leave their common endpoint clear even on a clock with multiple laps.
    late = dict(panel())["late-arrival"]
    speeds = [34092 if v==1638 else v for group in late.values() for v in group if v]
    verdict, t, _ = exit_call(speeds)
    assert verdict=="open" and t==F(15049,35986)
    assert 34092*(D-T)>4 and (34092*t)%1 == 1-H and (1894*t)%1 == H
    assert all(gap(v,t)>=H for v in speeds)
    assert gap(1894,t-F(1,10**9))<H and gap(34092,t+F(1,10**9))<H


if __name__ == "__main__":
    check_panel()
    checks()
    different_dial()
    print("Deadline ties, inward-edge contact, multiple laps and five-hand controls passed.")
