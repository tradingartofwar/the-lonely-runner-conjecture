"""Exact lattice computations for seven moving speeds including speed 1."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
THRESHOLD = Q(1, 8)
TRAINING = ((1, 4, 5, 6, 7, 11, 13), (1, 3, 5, 6, 7, 11, 13))


def pair_depth(v, k, w, j):
    """Largest clearance compatible with these two labeled coordinates."""
    return Q(min(v*(j+1)-w*k, w*(k+1)-v*j), v+w)


def depth(speeds, labels):
    return min((pair_depth(v,k,w,j)
                for (v,k),(w,j) in combinations(zip(speeds,labels,strict=True),2)),
               default=Q(1,2))


def eligible(speeds, threshold=THRESHOLD):
    """Enumerate only labels passing every pair inequality at the threshold."""
    assert speeds[0]==1 and all(a<b for a,b in zip(speeds,speeds[1:]))
    def extend(labels, limit):
        if len(labels)==len(speeds):
            yield labels,limit
            return
        w = speeds[len(labels)]
        for j in range(w):
            next_limit = limit
            for v,k in zip(speeds,labels):
                next_limit = min(next_limit, pair_depth(v,k,w,j))
                if next_limit<threshold:
                    break
            if next_limit>=threshold:
                yield from extend((*labels,j),next_limit)
    yield from extend((0,),Q(1,2))


def deepest_column(speeds):
    common = (speeds[0],*speeds[2:])
    # Enumeration is lexicographic; max keeps the first maximum on ties.
    base = max(eligible(common),key=lambda item:item[1],default=None)
    if base is None:
        return None
    base_label,_ = base
    options = ((base_label[0],j,*base_label[1:]) for j in range(speeds[1]))
    return max(((label,depth(speeds,label)) for label in options),key=lambda item:item[1])


def section(speeds, base_label, level):
    """Bounds of the changed coordinate, computed from the fixed coordinates."""
    changed = speeds[1]
    common = (speeds[0],*speeds[2:])
    if depth(common,base_label)<level:
        return None
    constraints = list(zip(common,base_label,strict=True))
    low = max((changed*k+(changed+v)*level-v)/v for v,k in constraints)
    high = min((changed*(k+1)-(changed+v)*level)/v for v,k in constraints)
    return low,high


def fresh():
    def key(v):
        return sha256(f"lr-shape-transfer-v1/{v}".encode("ascii")).digest()
    sample = sorted(range(2,55),key=key)[:5]
    sample.append(min(range(55,86),key=key))
    return (1,*sorted(sample))
