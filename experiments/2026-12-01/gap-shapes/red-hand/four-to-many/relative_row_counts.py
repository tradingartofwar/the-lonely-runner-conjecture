"""Count the maximal distance rows for 14 freely chosen old integer speeds in 0..24.

Call from Python 3.9+. No third-party dependencies.
"""
from itertools import combinations
from math import comb


def maximal_new_rows(span, count, flank):
    # D ranges over size-count subsets of 1..span+flank with diameter <= span.
    # Up to maximum span+1 all subsets are allowed. For each larger maximum,
    # choose the remaining count-1 labels among the immediately preceding span.
    return comb(span+1, count) + (flank-1)*comb(span, count-1)


def raw_new_pairs(span, count, flank):
    # On each flank every choice of old speeds works. At an interior red there
    # are only span eligible old speeds: the selected red value must be absent.
    return 2*flank*comb(span+1, count) + (span+1)*comb(span, count)


def audit_small(span, count, flank):
    U = range(span+1)
    rows = set()
    oldrows = set()
    raw = 0
    for speeds in combinations(U, count):
        for w in range(-flank, span+flank+1):
            if w in speeds:
                oldrows.add(frozenset(abs(s-w) for s in speeds if s != w))
            else:
                raw += 1
                rows.add(frozenset(abs(s-w) for s in speeds))
    maximal = {d for d in rows if len(d) == count}
    predicted = {frozenset(d) for d in combinations(range(1,span+flank+1), count)
                 if d[-1]-d[0] <= span}
    assert maximal == predicted and all(any(s<=d for d in maximal) for s in rows)
    assert raw == raw_new_pairs(span, count, flank)
    assert len(maximal) == maximal_new_rows(span, count, flank)
    old_max = {frozenset(d) for d in combinations(range(1,span+1), count-1)}
    assert old_max <= oldrows and all(any(s<=d for d in old_max) for s in oldrows)


if __name__ == "__main__":
    for span in range(2,8):
        for count in range(2, span+1):
            for flank in (1,2,3):
                audit_small(span,count,flank)
    print("Near newcomer (lineup, observer) pairs:", raw_new_pairs(24,14,83))
    print("Distinct maximal 14-distance rows:", maximal_new_rows(24,14,83))
    print("Old (lineup, observer) pairs:", 14*comb(25,14))
    print("Distinct maximal 13-distance rows:", comb(24,13))
