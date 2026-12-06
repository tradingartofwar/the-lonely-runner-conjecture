"""Independently score gap forecasts with the project's closed time intervals."""
import csv
import sys
from collections import Counter
from functools import lru_cache
from itertools import combinations
from forecast import HERE,Q,family,first_segment,save,witnesses

sys.path.insert(0,str(HERE.parents[2]))
from lonely_runner.checker import _intersect,feasible_intervals


def read(name):
    with (HERE/name).open() as f:
        return list(csv.DictReader(f))


def intervals(vs,i):
    rel = tuple(sorted({abs(v-vs[i]) for v in vs if v!=vs[i]}))
    return windows(rel,Q(1,len(vs)))


@lru_cache(maxsize=1024)
def windows(rel,level):
    # Integer speeds give [0,1] as a full original-time period, even if
    # a smaller relative period is available.
    return feasible_intervals(rel,level)


def clipped(vs,i):
    end = Q(1,vs[-1]-vs[0])
    return tuple((a,min(b,end)) for a,b in intervals(vs,i) if a<=end)


def verify_first():
    roles = hits = 0
    for r in read('first-segment-calls.csv'):
        vs = tuple(map(int,r['speeds'].split()))
        wanted = ((Q(r['first']),Q(r['last'])),) if r['first'] else ()
        assert clipped(vs,vs.index(int(r['observer'])))==wanted
        roles += 1
        hits += bool(wanted)
    print('Seeded calls',roles,'with',hits,'nonempty intervals')
    census = []
    for n in range(3,9):
        counts = Counter()
        for rest in combinations(range(1,13),n-1):
            vs = (0,*rest)
            everyone = True
            for i in range(n):
                f = first_segment(vs,i)
                actual = clipped(vs,i)
                assert actual==((f,) if f else ())
                counts['roles'] += 1
                counts['qualify'] += bool(actual)
                counts['singleton'] += bool(f and f[0]==f[1])
                everyone = everyone and bool(actual)
            gap = [b-a for a,b in zip(vs,vs[1:])]
            criterion = all(x*k>=rest[-1] for x,k in zip(gap,[n-1]+[n]*(n-3)+[n-1]))
            assert criterion==everyone
            counts['lineups'] += 1
            counts['all_by_first'] += everyone
        census.append(dict(n=n,**counts))
    save('small-box.csv',census)
    return census


def allowed(t,grid):
    return any(a<=t<=b for a,b in grid)


def shape(vs,t):
    # Start just after the smallest phase; keep identities when opponents tie.
    positions = sorted((v*t%1,v) for v in vs)
    gaps = [b[0]-a[0] for a,b in zip(positions,positions[1:])]
    gaps.append(1+positions[0][0]-positions[-1][0])
    assert sum(gaps)==1
    return gaps,{v:(gaps[i-1],gaps[i]) for i,(_,v) in enumerate(positions)}


def sides(vs,t):
    # Both one-sided distances are zero if an opponent coincides with 0.
    return min(v*t%1 for v in vs[1:]),min((-v*t)%1 for v in vs[1:])


def check_families():
    checks = []
    for r in read('family-calls.csv'):
        n,m = int(r['n']),int(r['M'])
        vs = family(n,m)
        joint = ((Q(0),Q(1)),)
        first = []
        for i in range(n):
            grid = intervals(vs,i)
            t = Q(r['zero_witness'] if i==0 else r['one_witness'] if i==1 else r['fast_witness'])
            assert allowed(t,grid)
            if i<2 and r['zero_first' if i==0 else 'one_first']:
                assert grid[0][0]==Q(r['zero_first' if i==0 else 'one_first'])
            first.append(grid[0][0])
            joint = _intersect(joint,grid)
        assert bool(joint)==bool(int(r['center']))
        if m%n==0:
            assert max(first)==Q(r['zero_first'])
        checks.append(dict(n=n,M=m,zero_first=first[0],one_first=first[1],all_served=max(first),
                           regular_center_first=joint[0][0] if joint else ''))
    save('family-checked.csv',checks)
    for n in (17,18,32,64,1000):
        m = 2*n
        vs = family(n,m)
        zero,one,fast = witnesses(n,m)
        for t,targets in ((zero,(0,)),(one,(1,)),(fast,vs[2:])):
            _,near = shape(vs,t)
            assert all(min(near[v])>=Q(1,n) for v in targets)
    print(len(checks),'families and five larger witness-only cases')


def check_twins():
    records = []
    for r in read('order-calls.csv'):
        n,m = int(r['n']),int(r['M'])
        a = family(n,m)
        b = (0,1,m+1,*a[3:])
        speed_gaps = lambda vs: sorted(y-x for x,y in zip(vs,vs[1:]))
        assert speed_gaps(a)==speed_gaps(b)
        tau = Q(1,a[-1])
        for t in (tau/3,3*tau/4,tau):
            assert sorted(shape(a,t)[0])==sorted(shape(b,t)[0])
            assert sides(a,t)==sides(b,t)
        ta,tb = intervals(a,0)[0][0],intervals(b,0)[0][0]
        assert (ta,tb)==(Q(r['A_first']),Q(r['B_first']))
        assert min(sides(a,ta))==min(sides(b,tb))==Q(1,n)
        assert min(sides(a,tb))<Q(1,n)
        records.append(dict(n=n,M=m,A_first=ta,B_first=tb,earlier_by=ta-tb))
    save('order-checked.csv',records)


if __name__=='__main__':
    census = verify_first()
    print('Exhaustive census',sum(r['lineups'] for r in census),sum(r['roles'] for r in census))
    check_families()
    check_twins()
