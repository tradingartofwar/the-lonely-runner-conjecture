"""Verify saved times by counting every opponent inside the open exclusion arc."""
import csv
from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction as Q
from math import lcm

from run import HERE, irregular_speeds, structured_times


def qualifying(speeds, t):
    p,q = t.numerator,t.denominator
    n = len(speeds)
    residues = [v*p % q for v in speeds]
    if q<=n:
        counts = Counter(residues)
        return {v for v,x in zip(speeds,residues) if counts[x]==1}
    # Integer offsets whose shorter arc is strictly below 1/n have size <= h.
    h = (q-1)//n
    ordered = sorted(residues)
    wrapped = [x-q for x in ordered]+ordered+[x+q for x in ordered]
    return {v for v,x in zip(speeds,residues)
            if bisect_right(wrapped,x+h)-bisect_left(wrapped,x-h)==1}


def direct_gaps(speeds, v, t):
    p,q=t.numerator,t.denominator
    # Directly measure the selected hand against every opponent.
    rel = [(w-v)*p%q for w in speeds if w!=v]
    return Q(len(speeds)*min(rel),q), Q(len(speeds)*min(-x%q for x in rel),q)


def check_all_sizes():
    multiple = 1
    with (HERE/"sizes.csv").open() as stream:
        rows = list(csv.DictReader(stream))
    assert [int(row["n"]) for row in rows]==list(range(2,1001))
    full = {k:0 for k in ("regular","edited","stress","irregular")}
    for row in rows:
        n = int(row["n"])
        multiple = lcm(multiple,n)
        old = tuple(range(1,n))
        panel = {
            "regular":((*old,n),(Q(1,n),)),
            "edited":((*old,n+1),structured_times(n,n+1)),
            "stress":((*old,1+multiple),structured_times(n,1+multiple)),
            "irregular":(irregular_speeds(n),tuple(map(Q,row["irregular_witness_times"].split())))}
        for key,(speeds,times) in panel.items():
            seen = set()
            for t in times:
                seen.update(qualifying(speeds,t))
            assert len(seen)==int(row[key+"_marks"])==n and 1 in seen
            full[key] += len(seen)
        # All denominators in the bounded screen divide the adversarial difference.
        assert all(multiple%q==0 for q in range(2,n+1))
        if n==1000:
            with (HERE/"hands-1000.csv").open() as stream:
                ledger=list(csv.DictReader(stream))
            assert len(ledger)==4000
            for key,(speeds,_) in panel.items():
                records=[r for r in ledger if r["panel"]==key]
                assert {int(r["speed"]) for r in records}==set(speeds)
                for r in records:
                    right,left=direct_gaps(speeds,int(r["speed"]),Q(r["witness_hours"]))
                    assert (right,left)==(Q(r["clockwise_divisions"]),Q(r["counterclockwise_divisions"]))
                    assert min(right,left)>=1
    print("Independent replay:",full)
    print("All 4,000 label witnesses at n=1000 verified directly against every other speed.")


if __name__=="__main__":
    check_all_sizes()
    count=0
    for n in range(2,31):
        for w in range(n,6*n+1):
            speeds=(*range(1,n),w)
            assert set.union(*(qualifying(speeds,t) for t in structured_times(n,w)))==set(speeds)
            count+=1
    print("Arbitrary fastest-speed construction checked in",count,"small lineups.")
