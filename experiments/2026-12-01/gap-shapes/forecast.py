"""Predict gap-path intersections in original time, before reference scoring."""
import csv
from fractions import Fraction as Q
from math import ceil
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent


def save(name,rows):
    with (HERE/name).open('w',newline='') as f:
        writer = csv.DictWriter(f,rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def pack(vs):
    return ' '.join(map(str,vs))


def first_segment(vs,i):
    n = len(vs)
    span = vs[-1]-vs[0]
    if i in (0,n-1):
        gap = vs[1]-vs[0] if i==0 else vs[-1]-vs[-2]
        last = Q(n-1,n*span)
    else:
        gap = min(vs[i]-vs[i-1],vs[i+1]-vs[i])
        last = Q(1,span)
    first = Q(1,n*gap)
    return (first,last) if first<=last else None


def family(n,m):
    return (0,1,*[k*m for k in range(1,n-1)])


def witnesses(n,m):
    return ((ceil(Q(m-1,n))+Q(1,n))/m,Q(ceil(Q(m,n)),m),Q(1,(n-1)*m))


def main():
    generator = Random(98312)
    calls = []
    for n in range(3,9):
        seen = set()
        while len(seen)<12:
            vs = (0,*sorted(generator.sample(range(1,33),n-1)))
            if vs in seen:
                continue
            seen.add(vs)
            for i,v in enumerate(vs):
                interval = first_segment(vs,i)
                calls.append(dict(n=n,case=len(seen),speeds=pack(vs),observer=v,
                                  first=interval[0] if interval else '',
                                  last=interval[1] if interval else ''))
    save('first-segment-calls.csv',calls)
    families = []
    for n in range(3,13):
        for m in (n,n+1,2*n-1,2*n,2*n+1):
            z,o,fast = witnesses(n,m)
            families.append(dict(n=n,M=m,zero_witness=z,one_witness=o,fast_witness=fast,
                                 center=int(m%n==n-1),zero_first=z if m%n==0 else '',
                                 one_first=o if m%n==0 else ''))
    save('family-calls.csv',families)
    twins = [dict(n=n,M=m,A_first=Q(1,n)+Q(1,n*m),B_first=Q(1,n)+Q(1,2*n*m))
             for n in range(4,13) for m in (n,2*n)]
    save('order-calls.csv',twins)


if __name__=='__main__':
    main()
