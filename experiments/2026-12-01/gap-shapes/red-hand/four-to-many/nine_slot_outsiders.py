"""Exact six-hand guarantee and seven-hand grid failure for nine consecutive vacancies.

The original one million hands occupy 500,000 slots in each main class 0,1
modulo 500,009, with nine consecutive vacant levels in each class modulo p².
See NINE_SLOT_OUTSIDERS.md. Run with Python 3.10+ and assertions enabled.
"""
from functools import lru_cache
from itertools import combinations
from math import isqrt, lcm

P = 500_009
SEVEN = (250005000008,3000056,250006000024,35713857123,
         250001999953,250007750058,166673333400)


def edge_data(p, h):
    """For each unordered pair x,y return (d,L,j) where j^-1=d(1+pL)."""
    q = p*p
    result = []
    for x,y in combinations(range(h), 2):
        d = y-x
        a = pow(d, -1, p)
        m = (d*a-1)//p
        level = x+d-m
        j = ((a-p)*pow(1+p*x,-1,q))%q
        assert j*d*(1+p*level)%q == 1
        result.append((d,level,j))
    return result


def blocked_mask(w, data, p):
    q = p*p
    return sum(1<<i for i,(_,_,j) in enumerate(data)
               if min(w*j%q,-w*j%q) < p)


def maximal_masks(masks):
    maximal = []
    for mask in sorted(set(masks),key=lambda m:(-m.bit_count(),m)):
        if all(mask & bigger != mask for bigger in maximal):
            maximal.append(mask)
    return maximal


def compressed_masks(p, data):
    q = p*p
    residues = set()
    for (a,level_a,_),(b,level_b,_) in combinations(data,2):
        if level_a != level_b:
            inverse = pow(level_a-level_b,-1,p)
            for z in range(1,a+b):
                s = z*inverse % p
                residues.add(min(s,p-s))
    masks = set()
    for s in residues:
        speeds = set()
        for d,level,_ in data:
            k = s*pow(d,-1,p) % p
            speeds.update(v*d*(1+p*level)%q for v in (k,k-p))
        masks.update(blocked_mask(w,data,p) for w in speeds)
    for level in {ell for _,ell,_ in data}:
        ds = [d for d,ell,_ in data if ell == level]
        common = lcm(*ds)
        assert common < p
        w = common*(1+p*level)%q
        mask = blocked_mask(w,data,p)
        all_in_group = sum(1<<i for i,(_,ell,_) in enumerate(data) if ell == level)
        assert all_in_group & mask == all_in_group
        masks.add(mask)
    return residues,maximal_masks(masks)


def can_cover(edges, masks, budget):
    by_edge = [[m for m in masks if (m>>i)&1] for i in range(edges)]
    @lru_cache(None)
    def visit(remaining, k):
        if not remaining:
            return True
        if k == 0:
            return False
        # An upper bound gives each remaining hand full credit on its own hits.
        best = sorted(((m & remaining).bit_count() for m in masks),reverse=True)
        if sum(best[:k]) < remaining.bit_count():
            return False
        edge = min((i for i in range(edges) if (remaining>>i)&1),key=lambda i:len(by_edge[i]))
        return any(visit(remaining & ~m, k-1) for m in by_edge[edge])
    return visit((1<<edges)-1, budget)


def verify():
    if not __debug__:
        raise RuntimeError('Enable assertions by running without -O.')
    p = P
    assert all(p%d for d in range(2,isqrt(p)+1))
    for small in (53,67):
        data = edge_data(small,5)
        _,fast = compressed_masks(small,data)
        raw = maximal_masks(blocked_mask(w,data,small) for w in range(1,small**2//2+1))
        assert set(fast) == set(raw)
    data = edge_data(p,9)
    residues,masks = compressed_masks(p,data)
    assert len(data) == 36 and len(residues) == 58 and len(masks) == 158
    assert not can_cover(len(data),masks,6)
    remainders = {w%p for w in SEVEN}
    assert len(remainders) == 7 and not remainders & {0,1}
    assert all(any(min(w*j%(p*p),-w*j%(p*p))<p for w in SEVEN) for _,_,j in data)
    print('58 exceptional signed remainders, 158 maximal masks, no six-hand cover of the 36 pairs.')
    print('Seven explicit speeds in distinct outside classes cover all 36 pairs, both reflections each.')


if __name__ == '__main__':
    verify()
