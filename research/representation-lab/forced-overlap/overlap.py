"""Compute shared blocking time inside a Farey cell directly from speed representations."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scientific-dream-team" / "sessions"))
from check_farey_spell_budget import budget, endpoints


@dataclass(frozen=True, order=True)
class Spell:
    v: int
    i: int
    j: int

    def label(self):
        return f"{self.v}({self.i},{self.j})"

    def width(self, n):
        return F(2 if self.i and self.j else 1, n*self.v)


@dataclass(frozen=True)
class Edge:
    left: Spell
    right: Spell
    det: int
    credit: F


def spell_list(speeds, b, d):
    spells = []
    for v in speeds:
        j0 = (v * pow(d, -1, b)) % b if b > 1 else 0
        for j in range(j0, v//d+1, b):
            spells.append(Spell(v, (v-d*j)//b, j))
    return spells


def distinct_centers(spells):
    kept = {}
    for s in spells:
        scale = gcd(s.i, s.j)
        key = (s.i//scale, s.j//scale)
        if key not in kept or s.v < kept[key].v:
            kept[key] = s
    return sorted(kept.values())


def common_time(x, y, det, n):
    # Full-spell intersection. Distinct-center intersections stay inside the cell.
    numerator = min(2*x.v, 2*y.v, x.v+y.v-n*det)
    return F(max(0, numerator), n*x.v*y.v)


def maximum_forest(spells, edges):
    parent = {s: s for s in spells}

    def root(s):
        while s != parent[s]:
            parent[s] = parent[parent[s]]
            s = parent[s]
        return s

    forest = []
    for edge in sorted(edges, key=lambda e: (-e.credit, e.left, e.right)):
        x, y = root(edge.left), root(edge.right)
        if x != y:
            parent[x] = y
            forest.append(edge)
    return forest


def inspect(speeds, n, b, d):
    if n < 3 or not (1 <= b <= n and 1 <= d <= n) or b == d or gcd(b, d) != 1:
        raise ValueError("Use distinct coprime denominators from 1 through the ruler denominator.")
    if not speeds or any(type(v) is not int or v <= 0 for v in speeds):
        raise ValueError("Use positive integer speeds relative to the chosen red.")
    size = F(1, b*d)
    spells = spell_list(speeds, b, d)
    kept = distinct_centers(spells)
    old = budget(speeds, n, b, d)[1]*size
    base = sum((s.width(n) for s in kept), F(0))
    edges = []
    for x, y in combinations(kept, 2):
        det = abs(x.i*y.j-y.i*x.j)
        if n*det < x.v+y.v:
            edges.append(Edge(x, y, det, common_time(x, y, det, n)))
    forest = maximum_forest(kept, edges)
    credit = sum((e.credit for e in forest), F(0))
    clear = size-base+credit
    assert 0 <= clear <= size
    # A path of strict positive overlaps between the two endpoint spells covers the cell.
    left = next((s for s in kept if s.j == 0), None)
    right = next((s for s in kept if s.i == 0), None)
    connected = {left} if left else set()
    for _ in range(len(forest)):
        before = len(connected)
        for e in forest:
            if e.left in connected or e.right in connected:
                connected.update((e.left, e.right))
        if len(connected) == before:
            break
    kind = "positive" if clear else ("shut" if right in connected else "isolated")
    return dict(size=size, old=old, base=base, coincident=old-base, kept=kept,
                edges=edges, forest=forest, credit=credit, clear=clear, kind=kind)


def ranked_cells(speeds, n):
    return sorted((budget(speeds, n, b, d)[1], b, d)
                  for b in range(1, n+1) for d in range(b+1, n+1) if gcd(b, d) == 1)


def low_half(b, d):
    return (b, d) if endpoints(b, d)[0] < F(1, 2) else (d, b)
