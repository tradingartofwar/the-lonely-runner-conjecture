"""Local geometry of a full-period peak with two guards and one return grid."""
import sys
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations,product
from math import ceil,floor,lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREVIOUS = (HERE.parents[1]/'2026-11-30'/'projected-clearance'/'competing-peaks'/
            'reserve-test'/'closing-edges'/'phase-edits'/'partial-peaks')
sys.path.insert(0,str(PREVIOUS))
from forecast import core_peaks,feasible_intervals,order,read,speeds,write


def phases(t,h,diff):
    """Return second-guard lap and feasible first-guard phase endpoints."""
    z = diff*t
    width = 1-2*h
    for j in range(ceil(z-width),floor(z+width)+1):
        yield j,max(h,j+h-z),min(1-h,j+1-h-z)


def lap_label(core,t):
    return tuple(floor(v*t) for v in core)


def labels_at_height(core,diff,h):
    out = set()
    for a,b in feasible_intervals(core,h):
        lo,hi = sorted((diff*a,diff*b))
        for j in range(ceil(lo-(1-2*h)),floor(hi+(1-2*h))+1):
            out.add((lap_label(core,(a+b)/2),j))
    return out


def lap_constraints(core,laps,diff,j):
    # A*t + B*p + C gives the clearance along one side of an assigned lap.
    for v,k in zip(core,laps):
        yield v,0,-k
        yield -v,0,k+1
    yield 0,1,0
    yield 0,-1,1
    yield diff,1,-j
    yield -diff,-1,j+1


def polygon(active):
    vertices = set()
    for (a,b),(c,d) in combinations(active,2):
        det = a*d-b*c
        if not det:
            continue
        dt,dp = Q(b-d,det),Q(c-a,det)
        if all(x*dt+y*dp>=-1 for x,y in active):
            vertices.add((dt,dp))
    assert len(vertices)>=3
    return vertices


@dataclass(frozen=True)
class Point:
    t: Q
    drift: Q
    vertices: tuple  # (change in drift, minus the change in core time)


@dataclass(frozen=True)
class Model:
    height: Q
    cutoff: int
    points: tuple    # empty when some peak has a positive phase interval
    period: int


def model(core,u,v,sign,h,times):
    diff = sign*v-u
    maxima = [(t,j,a,b) for t in times for j,a,b in phases(t,h,diff)]
    width = max(b-a for _,_,a,b in maxima)
    if width:
        return Model(h,max(2,ceil(1/width)),(),1)
    rho = h/2
    peaks = []
    labels = set()
    for t,j,p,b in maxima:
        assert p==b
        laps = lap_label(core,t)
        labels.add((laps,j))
        planes = list(lap_constraints(core,laps,diff,j))
        active = [(a,b) for a,b,c in planes if a*t+b*p+c==h]
        vertices = polygon(active)
        for a,b,c in planes:
            slack = a*t+b*p+c-h
            assert slack>=0
            if not slack:
                continue
            cost = -1-min(a*dt+b*dp for dt,dp in vertices)
            if cost>0:
                rho = min(rho,slack/cost)
        peaks.append(Point(t,p-u*t,tuple(sorted((dp-u*dt,-dt) for dt,dp in vertices))))
    # Every cell in the high-clearance band must be based at an ideal point.
    while labels_at_height(core,diff,h-rho)!=labels:
        rho /= 2
    return Model(h,max(2,ceil(1/(2*rho))),tuple(peaks),lcm(*(p.drift.denominator for p in peaks)))


def loss_lines(m,r):
    # None denotes zero loss on this class. Otherwise the reciprocal loss
    # is the greatest A*q+B from the returned set for sufficiently large q.
    if not m.points:
        return None
    lines = set()
    for p in m.points:
        f = (r*p.drift-p.t)%1
        if not f:
            return None
        for dx,bt in p.vertices:
            lines.add((-dx/f,-bt/f))
            lines.add((dx/(1-f),bt/(1-f)))
    return lines


def peak_at(m,lines,q):
    if lines is None:
        return m.height
    h = max(a*q+b for a,b in lines)
    return m.height-1/h


def eventual(a,b,start):
    if a is None or b is None:
        return ('=' if a is b is None else '+' if a is None else '-'),start
    best_a,best_b = max(a),max(b)
    winner = order(best_a,best_b)
    top_slope,top_const = max(best_a,best_b)
    for slope,const in a|b:
        if slope<top_slope:
            # Strict domination so that an isolated crossing cannot fake a tie.
            start = max(start,1+floor((const-top_const)/(top_slope-slope)))
    return winner,start
