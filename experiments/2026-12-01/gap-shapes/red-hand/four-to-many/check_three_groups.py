"""Width and rotation certificates, with exact direct checks on three-group clocks."""
from fractions import Fraction as F
from math import ceil

from adaptive_near import near_witness
from adaptive_returns import eta
from check_adaptive_additions import Clock, budgets, check, modulus_bound, witness


def rotation_floor(p, labels, heights, red_class, n, k, upper):
    """Guaranteed good j, including rotating low additions, before high returns."""
    others = [c for c in labels if c != red_class]
    losses = [ceil(p*heights[c]*upper + F(2*p,n)) for c in others]
    good = p-sum(losses)
    if len(others) == 2 and (others[0]+others[1]-2*red_class) % p:
        length = min(p//2, p-max(losses))
        if 3*length >= p:
            # h<=ceil(p/6), and the corresponding shift of the second
            # interval has circular length at least ceil(p/3).
            overlap = ceil(F(2*length+ceil(F(p,3))-ceil(F(p,6))-p,2))
            good = max(good, overlap)
    return good-k*ceil(F(2*p,n))


def verify_uniform_bounds(clock, upper):
    p,n,k = clock.p,clock.n,clock.k
    g = len(clock.columns)
    if not F(1,n) < upper <= F(2,3*p):
        raise ValueError('Unusable offset interval')
    old = budgets(p,n,k)
    for label in ('grid and return sizes','fractional starting clearance',
                  'far grid spacing','far starting clearance','middle interval loss',
                  'far interval loss'):
        assert old[label] < n, (label,old[label],n)
    window = upper-F(1,n)
    assert eta(k) > F(1,n)
    offset_cost = 2*k*(1+upper/((eta(k)-F(1,n))*window))
    assert offset_cost < n
    exterior_cost = F(0)
    for slow in range(k):
        b = modulus_bound(2*p,slow)
        spare = eta(g+slow)/b-F(1,n)
        assert spare > 0
        exterior_cost = max(exterior_cost,2*(k-1-slow)*(1+1/spare))
    assert exterior_cost < n
    heights = {c:(col[-1]-col[0])//p for c,col in clock.columns.items()}
    good = min(rotation_floor(p,clock.columns,heights,r,n,k,upper) for r in clock.columns)
    assert good > 0
    return good,exterior_cost


def make_columns(p, labels, sizes, full_span=False):
    """Each noncompact column omits an interval of slots but retains both ends."""
    columns = {}
    for i,(c,size) in enumerate(zip(labels,sizes)):
        if full_span:
            gap_at = (i+1)*size//(len(labels)+1)
            columns[c] = [c+p*(h if h < gap_at else h+p-size) for h in range(size)]
        else:
            columns[c] = range(c,c+size*p,p)
    return columns


def packet_counts(clock, numerator, divisor):
    """Exact losses for red zero and offset x=numerator/(divisor*p)."""
    p,n = clock.p,clock.n
    den = divisor*p*p
    good, losses, both = [], [0,0], 0
    opponents = [clock.columns[c] for c in (1,p-1)]
    assert all(isinstance(col,range) and col.step == p for col in opponents)
    assert F(numerator,divisor*p) < F(2,n)  # Blocking arcs of adjacent hands overlap strictly.
    for j in range(p):
        bad = []
        for i,col in enumerate(opponents):
            start = col[0]*(divisor*p*(1+j)+numerator) % den
            width = (col[-1]-col[0])*numerator
            blocked = n*start < den or n*(start+width) > (n-1)*den
            losses[i] += blocked
            bad.append(blocked)
        both += all(bad)
        if not any(bad):
            good.append(j)
    return losses,both,good


def compact_controls(clock):
    p,n = clock.p,clock.n
    den = 3*p*p
    losses,both,good = packet_counts(clock,2,3)
    assert losses == [222222,222222] and both == 0
    assert good == list(range(222222,277787))
    # Check the actual hands at each transition of this grid certificate.
    for j,works in [(222221,False),(222222,True),(277786,True),(277787,False)]:
        numerator = 3*p*(1+j)+2
        actual = all(den <= n*(v*numerator % den) <= (n-1)*den
                     for col in clock.columns.values() for v in col if v)
        assert actual == works
    print(f'Wide offset: {losses} excluded, {both} common, {len(good)} old-safe rotations.')


def slope_check():
    """Exhaust all pairs of translated intervals at several small primes.

    Translating j normalizes the first interval while allowing all shifts
    of the second one. Also inspect all actual hands on matched sparse cores.
    """
    tests = 0
    for p in (17,23,31,43):
        for length in range(ceil(F(p,3)),p//2+1):
            for slope in range(2,p-1):
                images = [slope*j % p for j in range(length)]
                lower = ceil(F(2*length+ceil(F(p,3))-ceil(F(p,6))-p,2))
                for start in range(p):
                    assert sum((v-start)%p < length for v in images) >= lower
                    tests += 1
    p,n = 101,201
    x = F(8,15*p)
    def count(labels):
        old = [c+p*h for c in labels for h in range(p) if h%3 != 1]
        assert len(old) == n
        totals = []
        for red in labels:
            good = 0
            for j in range(p):
                t = (1+j+x)/p
                den,num = t.denominator,t.numerator
                good += all(den <= n*((v-red)*num % den) <= (n-1)*den for v in old if v != red)
            totals.append(good)
        return totals
    assert count((0,1,100)) == [0,23,30]
    assert count((0,1,4)) == [23,16,23]
    print(f'Finite-interval lemma: {tests} exact checks. Matched sparse controls passed.')


def direct(clock,extras,reds,upper):
    for red in reds:
        near_class = (red.denominator == 1 and int(red)%clock.p in clock.columns and
                      4*max(clock.low-red,red-clock.high,0) < clock.p**2)
        t = near_witness(clock,extras,red,max_offset=upper) if near_class else witness(clock,extras,red)
        check(clock,extras,red,time=t)
    return len(reds)


def million():
    p,k = 500009,22
    sizes = (333334,333333,333333)
    cols = make_columns(p,(0,1,p-1),sizes)
    clock = Clock(p,cols,k)
    compact_controls(clock)
    unbalanced = Clock(p,make_columns(p,(0,1,p-1),(2,499999,499999)),k)
    assert packet_counts(unbalanced,8,15) == ([266667,266666],33324,[])
    q = p*p
    aliases = tuple(i*q for i in range(1,k+1))
    narrow = F(8,15*p)
    total = direct(clock,aliases,(0,1,p-1,*aliases),narrow)
    # A mixed lineup in which the old hulls exhaust their physical spans.
    sparse = Clock(p,make_columns(p,(0,1,4),sizes,True),k)
    root = F(3,2)
    mixed = (root, *(root+v for v in (1,2*p,3*p,5*p,7*p,q,2*q,
                                        7*q,41*q,-101*q,11**70,F(1,101))),
             *(root+q*j for j in range(111,120)))
    total += direct(sparse,mixed,(0,1,4,root,mixed[8],mixed[1]),narrow)
    frac = tuple(F(p,2**j) for j in range(1,k+1))
    total += direct(sparse,frac,(0,frac[0]),narrow)
    for i in range(2,23):
        balanced = Clock(p,cols,i)
        wide_count,ext = verify_uniform_bounds(balanced,F(2,3*p))
        verify_uniform_bounds(balanced,narrow)
        unbalanced_spans = Clock(p,sparse.columns,i)
        no_compact_count,_ = verify_uniform_bounds(unbalanced_spans,narrow)
    print(f'k=22: compact >= {wide_count}; full spans with non-AP labels >= {no_compact_count}.')
    print(f'k=22 outside-class interval cost times N = {ext}, below {clock.n}.')
    # A different modulus: density alone certifies all triples of labels/spans.
    dense_p = 350003
    dense = Clock(dense_p,make_columns(dense_p,(0,1,dense_p-1),sizes,True),k)
    denser_upper = F(2,5*dense_p)
    for i in range(2,23):
        good,_ = verify_uniform_bounds(Clock(dense_p,dense.columns,i),denser_upper)
    total += direct(dense,aliases,(0,1,dense_p-1,aliases[-1]),denser_upper)
    print(f'Denser prime: full spans including AP midpoint, >= {good} rotations.')
    print(f'Million replay: {total} witnesses; all {clock.n-1} opponents checked per witness.')


def other_group_counts():
    p,n_old = 500009,1_000_000
    for groups,k in ((4,5),(6,4),(10,3)):
        size, remainder = divmod(n_old,groups)
        columns = make_columns(p,range(groups),[size+(i < remainder) for i in range(groups)])
        clock = Clock(p,columns,k)
        upper = (1+F(1,6*groups))/clock.n
        count,_ = verify_uniform_bounds(clock,upper)
        print(f'{groups} compact groups, {k} free additions: >= {count} rotations.')


def small():
    p = 101
    labels = (4,13,80)
    cols = make_columns(p,labels,(65,68,67))
    total = 0
    for extras in ((-97,-198,30304),(F(3,2),F(5,2),F(7,2))):
        clock = Clock(p,cols,len(extras))
        total += direct(clock,extras,(*cols[4],*cols[13],*cols[80],*extras),F(8,15*p))
    print(f'Small replay: {total} all-opponent witnesses.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    slope_check()
    small()
    million()
    other_group_counts()
