"""Enumerate the entire one-speed neighborhood below a specified clearance ceiling."""
from collections import deque
from math import floor

from forecast import HERE, Q, covers_all, duties, pack, write_rows
from score import checked_peak, feasible_intervals

START = (1, 2, 5, 6, 7, 8)
HEIGHT = Q(3, 19)
TARGET = Q(1, 7)


def run():
    queue = deque([START])
    parent = {START: None}
    records, edges = [], set()
    expanded = 0
    status = "component closed"
    while queue:
        s = queue.popleft()
        if checked_peak(s).value == TARGET:
            status = "target reached"
            break
        if expanded == 150:
            status = "node budget reached"
            break
        expanded += 1
        for old in s:
            core = tuple(v for v in s if v != old)
            windows = duties(s, old, HEIGHT)
            assert windows == [(a,b) for a,b in feasible_intervals(core, HEIGHT) if a<b]
            if not windows:
                status = "unbounded deletion core"
                break
            a, b = max(windows, key=lambda ab: ab[1]-ab[0])
            cutoff = floor(2*HEIGHT/(b-a))
            if cutoff > 2000:
                status = "cutoff budget reached"
                break
            changes = []
            for w in range(1, cutoff+1):
                if w in s or not covers_all(w, windows, HEIGHT):
                    continue
                other = tuple(sorted((*core, w)))
                assert checked_peak(other).value <= HEIGHT
                changes.append(w)
                edges.add(tuple(sorted((s, other))))
                if other not in parent:
                    parent[other] = s
                    queue.append(other)
            # Independently score every speed left by the width bound, including rejections.
            finite = [w for w in range(1, cutoff+1) if w not in s
                      and checked_peak(tuple(sorted((*core, w)))).value <= HEIGHT]
            assert finite == changes
            records.append(dict(lineup=pack(s), old=old, longest_left=a, longest_right=b,
                                width_bound=cutoff, admitted_changes=pack(changes)))
        else:
            continue
        break
    write_rows(HERE/"route-bounds.csv", records)
    write_rows(HERE/"route-edges.csv", [dict(left=pack(a), right=pack(b)) for a,b in sorted(edges)])
    print(status, "expanded", expanded, "discovered", len(parent), "edges", len(edges))
    print("peaks", [(s, str(checked_peak(s).value)) for s in parent][:12])
    if status == "target reached":
        path = []
        while s is not None:
            path.append(s)
            s = parent[s]
        print("route", path[::-1])


if __name__ == "__main__":
    run()
