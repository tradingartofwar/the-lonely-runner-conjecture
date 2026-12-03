"""Audit boundary handoffs. Run with Python 3.10+; --write-csv regenerates the ledger."""
import argparse
import csv
import io
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path


def centered(value, modulus):
    residue = value % modulus
    return residue if 2*residue <= modulus else residue-modulus


def full_pairs(n, speeds):
    """A normalized sum divisible by n requires opposite raw residues modulo n."""
    buckets = [[] for _ in range(n)]
    pairs = []
    for b in sorted(speeds):
        for a in buckets[-b % n]:
            if (a+b) % (n*gcd(a,b)) == 0:
                pairs.append((a,b))
        buckets[b % n].append(b)
    return sorted(pairs)


def bezout(a, b):
    """Return gcd(a,b) and coefficients for that gcd."""
    old_x, x, old_y, y = 1, 0, 0, 1
    while b:
        q = a//b
        a, b = b, a-q*b
        old_x, x = x, old_x-q*x
        old_y, y = y, old_y-q*y
    return a, old_x, old_y


def spoiler_classes(n, a, b, d):
    """Return the period and all step residues blocked by d, with a on +1/n."""
    g, x, y = bezout(a,b)
    ell = gcd(g,d)
    h, reduced = g//ell, d//ell
    c = pow(a//g, -1, n)
    coefficient_gap = reduced*(x-y)
    assert (coefficient_gap-c*reduced) % n == 0
    bad = set()
    for residual in range(-h+1 + (c*reduced+h-1) % n, h, n):
        assert (residual-c*reduced) % n == 0
        j = (residual-c*reduced)//n * pow(reduced, -1, h) % h if h > 1 else 0
        bad.add(j)
    assert (not bad) == (abs(centered(coefficient_gap,n)) >= h)
    return h, bad


def ledger(cases):
    fields = ("clock", "N", "positive_edge_speed", "negative_edge_speed",
              "inverse_c", "step_j", "time", "phase_modulus", "edge_tick",
              "spoiler_speed", "spoiler_period", "step_mod_period", "signed_tick")
    rows = []
    summaries = {}
    for label, speeds in cases.items():
        n = 1+len(speeds)
        pairs = full_pairs(n, speeds)
        assert pairs == [(a,b) for a,b in combinations(sorted(speeds),2)
                         if (a+b) % (n*gcd(a,b)) == 0]
        events = failed = 0
        moments = set()
        winning_moments = set()
        for left, right in pairs:
            for a,b in ((left,right), (right,left)):
                g = gcd(a,b)
                c = pow(a//g,-1,n)
                modulus = n*g
                conditions = {d:spoiler_classes(n,a,b,d) for d in speeds if d not in (a,b)}
                for j in range(g):
                    p = c+n*j
                    t = Fraction(p,modulus)
                    events += 1
                    moments.add(t)
                    assert centered(a*p,modulus) == g and centered(b*p,modulus) == -g
                    predicted = {d for d,(h,bad) in conditions.items() if j%h in bad}
                    actual = {d for d in speeds if abs(centered(p*d,modulus)) < g}
                    assert predicted == actual
                    record = [label,n,a,b,c,j,str(t),modulus,g]
                    if actual:
                        failed += 1
                        for d in sorted(actual):
                            h = conditions[d][0]
                            rows.append(record+[d,h,j%h,centered(p*d,modulus)])
                    else:
                        winning_moments.add(t)
                        rows.append(record+["","","",""])
        summaries[label] = (len(pairs),events,failed,len(moments),len(winning_moments))
    return fields, rows, summaries


def maximum(speeds):
    """Independent direct maximization on physical pair sums, using exact numerator arithmetic."""
    best = Fraction(0)
    winners = set()
    for q in {a+b for a,b in combinations(speeds,2)}:
        for p in range(1,q):
            gap = Fraction(min(abs(centered(d*p,q)) for d in speeds),q)
            if gap > best:
                best = gap
                winners = set()
            if gap == best:
                winners.add(Fraction(p,q))
    return best,winners


def accelerated(n, changes):
    assert all(m >= 2 and all(gcd(r,z)>1 for z in range(n-r,m*(n-r)))
               for r,m in changes.items())
    speeds = tuple(changes.get(d,1)*d for d in range(1,n))
    assert len(set(speeds)) == n-1
    return tuple(sorted(speeds))


def check_family(n, changes):
    speeds = accelerated(n,changes)
    expected = [(r,n-r) for r in range(1,(n+1)//2) if gcd(r,n) == 1]
    assert full_pairs(n,speeds) == expected
    residues = {d%n for d in speeds}
    assert 0 not in residues
    assert all(2*m*(n-r) <= n for r,m in changes.items())
    assert all(2*m*(n-r) < n or (n,r,m) == (8,6,2) for r,m in changes.items())
    return len(expected)


def family_replay():
    total = 0
    for n in range(4,301):
        for r in range(1,n):
            s = n-r
            m = 2
            while all(gcd(r,z)>1 for z in range(s,m*s)):
                check_family(n,{r:m})
                total += 1
                m += 1
    assert check_family(74,{70:2,72:2}) == 18
    big = 23174
    pair_count = check_family(big,{big-s:2 for s in (2,4,8)})
    print(f"{total} single accelerations through N=300; {big:,}-hand three-acceleration clock: "
          f"{pair_count:,} eligible pairs, {2*pair_count:,} successful times.")


def census(n, cap):
    """Precompute independent clearance masks before testing any putative handoff."""
    times = sorted({Fraction(p,q) for q in range(2,2*cap+1) for p in range(1,q//2+1)})
    strict, weak = [0], [0]
    for d in range(1,cap+1):
        larger = equal = 0
        for i,t in enumerate(times):
            z = n*abs(centered(d*t.numerator,t.denominator)) - t.denominator
            if z>0:
                larger |= 1<<i
            if z==0:
                equal |= 1<<i
        strict.append(larger)
        weak.append(larger|equal)
    def intersection(speeds, masks):
        mask = masks[speeds[0]]
        for d in speeds[1:]:
            mask &= masks[d]
            if not mask:
                break
        return mask
    total = 0
    tight = []
    for ds in combinations(range(1,cap+1),n-1):
        if gcd(*ds) != 1:
            continue
        total += 1
        if intersection(ds, strict):
            continue
        assert intersection(ds,weak), ("subthreshold",ds)
        tight.append(ds)
    return total, tight


def check_single_spoiler_rule():
    trials = 0
    for n in range(4,12):
        speeds = range(1,37)
        for pair in full_pairs(n,speeds):
            for a,b in (pair,pair[::-1]):
                g, x, y = bezout(a,b)
                c = pow(a//g,-1,n)
                for d in speeds:
                    if d in (a,b):
                        continue
                    h, residues = spoiler_classes(n,a,b,d)
                    distances = [abs(centered(d*(c+n*j),n*g)) for j in range(g)]
                    assert all((dist < g) == (j % h in residues)
                               for j,dist in enumerate(distances))
                    e = gcd(d,g)
                    assert min(distances) == e * abs(centered((d//e)*(x-y),n))
                    trials += 1
    print(f"{trials:,} individual spoiler relations agreed with direct arithmetic.")


def check_even_controls():
    for n in range(6,302,2):
        old = tuple(range(1,n))
        new = tuple(d for d in range(1,n+1) if d != n-2)
        assert full_pairs(n,old) == full_pairs(n,new)
        if n % 6 == 2:
            tight = accelerated(n,{n-2:2})
            assert full_pairs(n,tight) == full_pairs(n,new)
            assert all(d % n for d in tight)
        assert all(gcd(a,b) == 1 for a,b in full_pairs(n,old))
        assert min(abs(centered(d,n-2)) for d in new) == 1
        assert all(d % n for d in old) and n in new


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-csv", action="store_true")
    args = parser.parse_args()
    cases = {
        "nonconsecutive-5": (1,3,4,7),
        "nonconsecutive-6": (1,3,4,5,9),
        "nonconsecutive-8": (1,4,5,6,7,11,13),
        "Goddyn-Wong-32": accelerated(32,{30:3}),
        "Goddyn-Wong-74": accelerated(74,{70:2,72:2}),
        "changed-8": (1,4,5,7,8,11,13),
        "split-spoilers-6": (1,2,5,6,10),
        "mixed-survivors-6": (5,35,42,70,175),
    }
    panel = []
    count = 0
    for n in range(4,13):
        quantity, tight = census(n, n+8)
        count += quantity
        panel.extend(tight)
    for ds in panel:
        if ds not in cases.values():
            cases["tight-"+str(len(ds)+1)+"-"+"-".join(map(str,ds))] = ds
    assert (count,len(panel)) == (352572,13)
    fields,rows,summary = ledger(cases)
    for label,ds in cases.items():
        pairs,events,failures,moments,good = summary[label]
        if ds in panel or label.startswith("Goddyn"):
            assert not failures and moments == good
            if max(ds) <= 100:
                best,winners = maximum(ds)
                assert best == Fraction(1,len(ds)+1) and len(winners) == good
    assert summary["changed-8"] == (3,6,6,4,0)
    assert summary["split-spoilers-6"] == (2,6,6,6,0)
    assert summary["mixed-survivors-6"][:3] == (2,80,32)
    assert maximum(cases["changed-8"])[0] == Fraction(1,3)
    assert all(row[9] == 8 for row in rows if row[0] == "changed-8")
    assert sum(summary[key][1] for key, ds in cases.items() if ds in panel) == 58
    assert sum(summary[key][3] for key, ds in cases.items() if ds in panel) == 56
    check_single_spoiler_rule()
    family_replay()
    check_even_controls()
    buffer = io.StringIO()
    writer = csv.writer(buffer,lineterminator="\n")
    writer.writerow(fields)
    writer.writerows(rows)
    csv_path = Path(__file__).with_name("handoff_spoilers.csv")
    if args.write_csv:
        csv_path.write_text(buffer.getvalue(), encoding="utf-8")
    else:
        assert csv_path.read_text(encoding="utf-8") == buffer.getvalue()
    print(f"{count:,} fixed-red primitive clocks, {len(panel)} tight; zero spoiled eligible "
          f"handoffs on all {len(panel)}. Matched even controls passed through 300.")
    print("Unordered pairs, oriented handoffs, failed handoffs, distinct times, distinct winning times:")
    for label in ("nonconsecutive-5","nonconsecutive-8","Goddyn-Wong-74","changed-8",
                  "split-spoilers-6","mixed-survivors-6"):
        print(label,summary[label])


if __name__ == "__main__":
    main()
