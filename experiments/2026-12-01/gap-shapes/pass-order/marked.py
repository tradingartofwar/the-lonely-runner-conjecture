"""Encode metric meetings, then give only the untimed meeting word to decode()."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
import json
from random import Random
from forecast import HERE, pack, save


def meeting_word(speeds, observer):
    n = len(speeds)
    rates = (*speeds, speeds[observer], speeds[observer])
    offsets = (*([0]*n), 1, n - 1)
    meetings = defaultdict(list)
    for i, j in combinations(range(n + 2), 2):
        if rates[i] == rates[j]:
            continue
        low, high = (i, j) if rates[i] < rates[j] else (j, i)
        speed = rates[high] - rates[low]
        offset = offsets[high] - offsets[low]
        for k in range(offset//n + 1, (offset + n*speed)//n + 1):
            meetings[F(n*k - offset, n*speed)].append((i, j))
    clocks = sorted(meetings)
    initial = [observer, *range(observer + 1, n), n, n + 1, *range(observer)]
    return initial, [meetings[t] for t in clocks], clocks


def tied_sites(order, pairs):
    # Each coincident site contributes all its pairwise edges in this event.
    touching = {label: {label} for label in order}
    for a, b in pairs:
        touching[a].add(b)
        touching[b].add(a)
    split = next(i for i, x in enumerate(order) if order[i - 1] not in touching[x])
    rotated = order[split:] + order[:split]
    sites = []
    for label in rotated:
        if sites and label in touching[sites[-1][0]]:
            sites[-1].append(label)
        else:
            sites.append([label])
    return sites


def qualifying_neighbors(sites, observer, plus, minus):
    anchor = next(i for i, site in enumerate(sites) if observer in site)
    sites = sites[anchor:] + sites[:anchor]
    if len(sites[0]) > 1:
        return None
    right = next(i for i, site in enumerate(sites) if plus in site)
    left = next(i for i, site in enumerate(sites) if minus in site)
    if right != 1 or left != len(sites) - 1:
        return None
    occupied = [tuple(sorted(x for x in site if x not in (plus, minus)))
                for site in sites[1:]]
    occupied = [site for site in occupied if site]
    return occupied[0], occupied[-1]


def decode(initial_order, observer, plus, minus, events):
    """Ranks are opaque labels. No speed, timestamp or gap enters this function."""
    order = list(initial_order)
    for index, pairs in enumerate(events, 1):
        sites = tied_sites(order, pairs)
        neighbors = qualifying_neighbors(sites, observer, plus, minus)
        order = [x for site in sites for x in reversed(site)]
        if neighbors is not None:
            after = qualifying_neighbors([[x] for x in order], observer, plus, minus)
            return index, neighbors, int(after is None)
    return None


def cases():
    rng = Random(731081)
    for n in range(4, 9):
        seen = set()
        while len(seen) < 8:
            speeds = (0, *sorted(rng.sample(range(1, 62), n - 1)))
            if speeds not in seen:
                seen.add(speeds)
                yield "fresh", speeds
    for speeds in ((0, 6, 13, 29), (0, 6, 13, 31), (0, 3, 16, 18), tuple(range(16))):
        yield "fixture", speeds


def main():
    calls, examples = [], []
    for panel, speeds in cases():
        n = len(speeds)
        for obs, speed in enumerate(speeds):
            initial, events, clocks = meeting_word(speeds, obs)
            result = decode(initial, obs, n, n + 1, events)
            if result is None:
                raise ValueError(f"No opening found for {speeds}, observer {speed}")
            index, (cw, ccw), singleton = result
            calls.append(dict(panel=panel, speeds=pack(speeds), observer=speed, event=index,
                              time=clocks[index - 1], cw=pack(speeds[i] for i in cw),
                              ccw=pack(speeds[i] for i in ccw), singleton=singleton))
            if obs == 0 and speeds in ((0, 6, 13, 29), (0, 6, 13, 31)):
                examples.append(dict(initial=initial, observer=obs, plus=n, minus=n+1,
                                     events=events[:index]))
    save("marked-calls.csv", calls)
    (HERE / "untimed-examples.json").write_text(json.dumps(examples, indent=1) + "\n")


if __name__ == "__main__":
    main()
