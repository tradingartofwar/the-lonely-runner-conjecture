"""Rank five-dimensional projected labels and restore one moving speed exactly."""
import sys
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cmp_to_key
from math import ceil, floor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from projection import THRESHOLD, depth, pair_depth


class Exhausted(Exception):
    pass


@dataclass
class Work:
    limit: int | None = None
    tests: int = 0
    reflected: int = 0
    rank_comparisons: int = 0
    sorted_items: int = 0

    def charge(self, n=1):
        if self.limit is not None and self.tests+n>self.limit:
            raise Exhausted
        self.tests += n


def build(base, work, ranked=True):
    columns = []
    def extend(label):
        if len(label)==len(base):
            work.reflected += 1
            if label<=tuple(v-1-k for v,k in zip(base,label)):
                work.charge(len(base)*(len(base)-1)//2)
                columns.append((label,depth(base,label)))
            return
        s = base[len(label)]
        low,high = 0,s-1
        for v,k in zip(base,label):
            work.charge()
            den = 8*v
            # Closed integer range at clearance 1/8. Negative floor division
            # implements an exact ceiling at the lower endpoint.
            low = max(low,-((7*v-s*(8*k+1))//den))
            high = min(high,(s*(8*k+7)-v)//den)
            if low>high:
                return
        for j in range(low,high+1):
            extend((*label,j))
    extend((0,))
    if ranked:
        def compare(a,b):
            work.rank_comparisons += 1
            if a[1]!=b[1]:
                return -1 if a[1]>b[1] else 1
            return (a[0]>b[0])-(a[0]<b[0])
        work.sorted_items = len(columns)
        columns.sort(key=cmp_to_key(compare))
    return columns


def aperture(base, label, s, level, work):
    work.charge(len(base))
    p,q = level.as_integer_ratio()
    lower = max(Q(s*(q*k+p)+v*(p-q),q*v) for v,k in zip(base,label))
    upper = min(Q(s*(q*(k+1)-p)-v*p,q*v) for v,k in zip(base,label))
    return lower,upper


def restore(base, column, s, work):
    label,bound = column
    a,b = aperture(base,label,s,bound,work)
    first,last = max(0,ceil(a)), min(s-1,floor(b))
    if first<=last:
        return bound,first,1
    candidates = sorted({min(s-1,max(0,j)) for j in (floor(a),ceil(b))})
    choices = []
    for j in candidates:
        work.charge(len(base))
        value = min(bound,*(pair_depth(v,k,s,j) for v,k in zip(base,label)))
        choices.append((value,j))
    val,j = max(choices,key=lambda x:x[0])
    return val,j,len(candidates)


def solve(base, s, *, ranked=True, goal="peak", cap=None, test_limit=None):
    work = Work(test_limit)
    trace = []
    best = Q(-1)
    have_peak = False
    status = "UNRESOLVED"
    columns = []
    base_work = 0
    try:
        columns = build(base,work,ranked)
        base_work = work.tests
        # Lexicographic order needs the strongest remaining bound at each step.
        remaining = [Q(-1)]*(len(columns)+1)
        if not ranked:
            for i in range(len(columns)-1,-1,-1):
                remaining[i] = max(remaining[i+1],columns[i][1])
        for i in range(len(columns)+1):
            ceiling = (columns[i][1] if i<len(columns) else Q(-1)) if ranked else remaining[i]
            if best>=THRESHOLD and best>=ceiling:
                have_peak = True
                status = "EQUALS" if best==THRESHOLD else "EXCEEDS"
                break
            if i==len(columns):
                status = "BELOW"
                break
            if columns[i][1]<=best:
                continue
            if cap is not None and len(trace)>=cap:
                break
            val,j,num = restore(base,columns[i],s,work)
            trace.append((columns[i][0],val,j,num))
            best = max(best,val)
            if best>THRESHOLD:
                status = "EXCEEDS"
                if goal=="strict":
                    break
    except Exhausted:
        pass
    return dict(status=status,peak=best if have_peak else None,best=best,trace=trace,
                base_work=base_work,work=work,columns=len(columns))


def highest(base,s):
    work = Work()
    columns = build(base,work)
    top = columns[0][1]
    tied = [label for label,bound in columns if bound==top]
    rows = []
    for label in tied:
        a,b = aperture(base,label,s,top,work)
        j = max(0,ceil(a))
        rows.append((label,a,b,j if j<=min(s-1,floor(b)) else None))
    return top,rows
