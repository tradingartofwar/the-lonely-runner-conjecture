"""Independent interval verification of the finite remainder and equality cases."""
from fractions import Fraction as F
from math import ceil, gcd, lcm

from verify import cells_at_threshold, phases, max_separation, norm
from torus_area import triangle_rows, square_lower_bound
from lonely_runner.checker import exact_maximum


def partition(core):
    """Separate all changes of safety, checking each endpoint and open cell."""
    p = 5*lcm(*core)
    cuts = {0, p}
    for v in core:
        step = p//(5*v)
        cuts.update((5*k+i)*step for k in range(v) for i in (1,4))
    cuts = sorted(cuts)

    def safe(x, denominator):
        return all(denominator <= 5*(v*x % denominator) <= 4*denominator for v in core)

    intervals = []
    for i, x in enumerate(cuts):
        if i+1 < len(cuts) and safe(x+cuts[i+1], 2*p):
            end = cuts[i+1]
        elif safe(x, p):
            end = x
        else:
            continue
        if intervals and intervals[-1][1] == x:
            intervals[-1] = intervals[-1][0], end
        else:
            intervals.append((x,end))
    return p, intervals


def difference_coverage(p, safe):
    """Count the union length of all differences by sorted entry/exit events."""
    events = {}
    def mark(left, right):
        events[left] = events.get(left, 0) + 1
        events[right] = events.get(right, 0) - 1
    for a,b in safe:
        for c,d in safe:
            left, right = a-d, b-c
            if right-left >= p:
                return p
            start = left % p
            end = start + right-left
            if end <= p:
                mark(start, end)
            else:
                mark(start, p)
                mark(0, end-p)
    depth = count = previous = 0
    for point, change in sorted(events.items()):
        if depth:
            count += point-previous
        depth += change
        previous = point
    return count


def check_family(name, threshold):
    residual = trials = 0
    best = F(1, 2)
    equality = []
    retained_low = []
    for b in range(2,90):
        for a in range(1,b):
            if gcd(a,b)>1:
                continue
            core = (a,b,a+b) if name=="sum" else (b-a,b,b+a)
            period, integer_safe = partition(core)
            measure = F(difference_coverage(period, integer_safe), period)
            if measure > 2*threshold:
                continue
            residual += 1
            old = [(F(l,period),F(r,period)) for l,r in integer_safe]
            assert old == cells_at_threshold(core)
            # Twice any individual old interval supplies a sum interval.
            cutoff = ceil(1/(2*max(r-l for l,r in old)))
            for w in range(1,cutoff):
                trials += 1
                peak = max_separation(phases(old,w))
                if w in core:
                    assert peak >= F(2,5)
                    if peak == F(2,5):
                        retained_low.append((core,w))
                    continue
                if peak < best:
                    best, equality = peak, []
                if peak == best:
                    equality.append((core,w))
    return residual, trials, best, equality, retained_low


def main():
    rows = triangle_rows(24,5)
    assert sum(rows)==1038 and F(sum(rows),1152)>F(9,10)
    assert square_lower_bound(((-1,1),(0,1),(1,1)), 240)==(53756,57600)
    assert square_lower_bound(((-1,1),(0,1),(1,1)), 480)==(215516,230400)
    bounds = (("sum",F(9,20),((1,4,5),3)),
              ("progression",F(16,35),((5,6,7),2)))
    for name,target,example in bounds:
        residual, trials, best, equality, low = check_family(name,target)
        assert best==target and equality==[example]
        print(name, "residual cores", residual, "direct phase diameters", trials,
              "sharp minimum", best, "attained by", equality, "retained at 2/5", low,
              flush=True)
    for core,w,s,t,score in (
            ((1,4,5),3,F(7,10),F(9,20),F(9,20)),
            ((5,6,7),2,F(4,35),F(4,35),F(16,35)),
            ((3,6,9),2,F(1,15),F(1,5),F(7,15))):
        assert all(norm(v*u)>=F(1,5) for v in core for u in (s,t))
        assert norm(w*(s+t))==max_separation(phases(cells_at_threshold(core),w))==score
    for race, peak, time in (((1,3,4,5),F(2,9),F(4,9)),
                             ((2,5,6,7),F(1,4),F(1,4))):
        result = exact_maximum(race)
        assert result.value == peak and time in result.times
    print("All three witness pairs and both full-race peaks checked.")


if __name__=="__main__":
    main()
