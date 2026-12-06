"""Alternate old-safe interval for an original midpoint observer and p²-aliases.

Let p>=11 be odd prime, q=p², N=2p+4, and choose the original observer red.
All original integer speeds lie in a single interval shorter than q and have
remainders red, red+c, red-c. For any added differences q*l (nonzero integer
l), this construction gives a witness when N>66 times the number with
|l|>N/8. The time is (j/p)+(y/q), where y=1/2-z/N, 7/4<=z<=2.
"""
from fractions import Fraction as F
from math import ceil

from adaptive_returns import pick_clear_time


def distance(value):
    return min(value % 1, (-value) % 1)


def midpoint_band(clock, red):
    """Return j and the endpoints in y of a closed interval where all originals clear."""
    p, n = clock.p, clock.n
    q = p*p
    if p < 11 or p % 2 == 0 or n != 2*p+4 or clock.high-clock.low >= q:
        raise ValueError("The interval requires an odd prime p>=11, N=2p+4 and span<p²")
    r = red % p
    if r not in clock.columns or red not in clock.columns[r]:
        raise ValueError("Expected an original red observer")
    others = [c for c in clock.columns if c != r]
    if len(others) != 2 or (sum(others)-2*r) % p:
        raise ValueError("The other two remainders must be symmetric about red")
    return _signed_band(clock,red,others,2)


def _signed_band(clock,red,others,divisor):
    """All opposing magnitudes <=q-p/divisor, except possibly one signed gap."""
    p,n = clock.p,clock.n
    q = p*p
    c = (others[0]-red) % p
    j = ((p-1)//2)*pow(c,-1,p) % p
    # Column extrema suffice to detect the at-most-one exceptional old speed.
    extreme = {v-red for group in others for v in
               (clock.columns[group][0], clock.columns[group][-1])
               if divisor*abs(v-red) > divisor*q-p}
    assert len(extreme) <= 1
    if extreme:
        d, = extreme
        residue = d*j % p
        # Positive d needs positive centered phase. Negative d needs negative.
        if (2*residue < p) != (d > 0):
            j = p-j
    return j,F(p,n),F(1,2)-F(7,4*n)


def alias_witness(clock, additions, red):
    """Find an exact time for integer p²-multiple differences from this red."""
    j,left,right = midpoint_band(clock,red)
    return _clear_aliases(clock,additions,red,j,left,right)


def _clear_aliases(clock,additions,red,j,left,right):
    p,n = clock.p,clock.n
    q = p*p
    if any((v-red) % q or v == red for v in additions):
        raise ValueError("Each new difference must be a nonzero integer multiple of p²")
    frequencies = [abs((v-red)//q) for v in additions]
    fast = [d for d in frequencies if 8*d > n]
    if 66*len(fast) >= n:
        raise ValueError("The fast-frequency exclusion estimate is insufficient")
    # For slow odd d, d/2 is opposite and the drift is <=2d/N<=1/4.
    # For slow even d>=2, absolute drift is between 7d/(4N) and 1/4.
    # Each fast d excludes <(2/N)*(1+32) of the y window of length 1/(4N).
    y = pick_clear_time(left,right,fast,F(1,n))
    return F(j,p)+y/q



def alias_family_witness(clock, additions, origin, red):
    """All-red witness for the million-original-hand AP family with 22 common-slot additions.

    Every new speed lies in origin+p²*Z. The common offset can be any real in
    the proof; this executable accepts integer and exact rational inputs.
    """
    from adaptive_exterior import near_exterior
    from adaptive_far import far_witness
    from adaptive_near import near_witness

    p,n,k = clock.p,clock.n,len(additions)
    q = p*p
    if (p,k,n) != (500009,22,1000022):
        raise ValueError("All-role certificate is for the million-plus-22 parameters")
    if any(F(v-origin,q).denominator != 1 for v in additions):
        raise ValueError("All additions must share the chosen speed modulo p²")
    labels = tuple(clock.columns)
    midpoints = [c for c in labels if (sum(labels)-3*c) % p == 0]
    if len(labels) != 3:
        raise ValueError("Expected three original classes")
    middle = midpoints[0] if midpoints else None
    new_red = red in additions
    a = max(clock.low-red,red-clock.high,0)
    if 4*a >= q:
        return far_witness(clock,additions,red)
    if red.denominator != 1 or int(red)%p not in labels:
        return near_exterior(clock,additions,red)
    red = int(red)
    if red%p != middle:
        return near_witness(clock,additions,red,max_offset=F(8,15*p))
    other_labels = [c for c in labels if c != middle]
    c = min((s-red)%p for s in other_labels)
    if not new_red:
        if (origin-red)%q == 0:
            return alias_witness(clock,additions,red)
        # All newcomers coincide with each other at these times. The old
        # stationary-frame differences are invariant under integer shifts.
        u = ((p-1)//2)*pow(c,-1,p) % p
        t = F(u,q)
        gap = F(origin-red)
        if distance(gap*t) >= F(1,n):
            return t
        if gap.denominator > 1:
            return t + ceil(1/(3*distance(gap)))
        # The p-divisible non-alias case was already safe. Otherwise at
        # most one of the p rotations can fail, since 2/N<1/p.
        return t + F(1,p)

    others = tuple(v for v in additions if v != red)
    if a == 0:
        # The unoccupied common slot lies inside the old physical hull.
        j,left,right = _signed_band(clock,red,other_labels,2)
    elif 3*a >= 2*p:
        # Fold to positive absolute old differences in [a,a+q), a<q/4.
        # Their y/q phases are in [1/(2p),31/32), for every y below.
        y = pick_clear_time(F(3,4),F(31,40),
                            [abs(F(v-red,q)) for v in others],F(1,n))
        return y/q
    else:
        # Only c or p-c can be the nearest positive magnitude below 2p/3.
        # If a=c, q+c is excluded by the strict span. If a=p-c, c>p/3
        # and only q+c can lie above q-p/3, with q+p-c excluded.
        assert a in (c,p-c)
        j,left,right = _signed_band(clock,red,other_labels,2 if a==c else 3)
    return _clear_aliases(clock,others,red,j,left,right)


def family_replay():
    from check_adaptive_additions import Clock, check
    p,k = 500009,22
    q = p*p
    sizes = (333334,333333,333333)
    nums = [0,3,-2,2*p+4,10**90,*range(10,27)]
    assert len(nums) == k
    count = 0

    def trial(clock,origin,extras,reds):
        nonlocal count
        for red in reds:
            time = alias_family_witness(clock,extras,origin,red)
            check(clock,extras,red,time=time)
            count += 1

    # For an added midpoint red at zero, prescribe a positive nearest old
    # gap (and then reflect). The other nonzero class is placed as far away
    # as the <q hull permits, including q+c in the p-c case.
    for c,a in ((11,11),(p//2-100,p-(p//2-100)),(2,p-2)):
        by_magnitude = {}
        for label,size in zip((0,c,p-c),sizes):
            first = a+(label-a)%p
            if label != a%p:
                first += (p-size)*p
            by_magnitude[label] = range(first,first+size*p,p)
        if a!=c and 3*a<2*p:
            assert by_magnitude[c][-1] == q+c
        for sign in (-1,1):
            cols = {(sign*label)%p: col if sign==1 else range(-col[-1],-col[0]+p,p)
                    for label,col in by_magnitude.items()}
            clock = Clock(p,cols,k)
            extras = tuple(sign*q*h for h in nums)
            trial(clock,0,extras,(0,sign*q*10**90))

    # Mark an added unoccupied slot inside the old hull. Change the common
    # offset to test integer outer/unused classes and nonintegral returns.
    base = {c:range(c-(size//2)*p,c+(size-size//2)*p,p)
            for c,size in zip((0,1,p-1),sizes)}
    base[0] = range(p,(sizes[0]+1)*p,p)
    clock = Clock(p,base,k)
    for origin in (0,-1,2,F(1,10**70+1)):
        # The outer old class already contains -1, so move its red near and
        # just outside the old hull while staying in that same residue class.
        if origin == -1:
            origin += (sizes[0]+120)*p
        extras = tuple(origin+q*h for h in nums)
        old = base[0][0]
        trial(clock,origin,extras,(origin, old, base[1][0]))

    # Exercise an original middle observer sharing the slot and one that
    # does not, as well as every newcomer in a full million-hand clock.
    origin = base[0][2]
    extras = tuple(origin+q*h for h in (*range(1,22),10**90))
    trial(clock,origin,extras,(origin, base[0][0], *extras))
    cols = {c:range(c-(size//2)*p,c+(size-size//2)*p,p)
            for c,size in zip((0,1,4),sizes)}
    clock = Clock(p,cols,k)
    extras = tuple(2+q*h for h in nums)
    trial(clock,2,extras,(cols[0][0],2))
    print(f'All-red same-slot family: {count} witnesses with every one of {clock.n-1} opponents.')

def replay():
    from check_adaptive_additions import Clock, check
    checked = 0
    # Include both signs of the extreme opposing speed just below p².
    for p in (101,503,500009):
        k = min(22, (2*p+3)//66)
        n = 2*p+4
        keep = n-k
        mid = keep-2*(p-1)
        if mid < 1:
            mid = 2
        sizes = (mid,(keep-mid)//2,keep-mid-(keep-mid)//2)
        columns = {c:range(c+(p-size)*p,c+p*p,p) for c,size in zip((0,1,p-1),sizes)}
        columns[0] = range(0,sizes[0]*p,p)
        for sign in (-1,1):
            cols = {((sign*c)%p):
                    (col if sign==1 else range(-col[-1],-col[0]+p,p)) for c,col in columns.items()}
            clock = Clock(p,cols,k)
            q = p*p
            frequencies = [1,-2,n,-n*10**40,*range(7,k+7)][:k]
            additions = tuple(q*f for f in frequencies)
            j,left,right = midpoint_band(clock,0)
            assert left < right
            for y in (left,right):
                t = F(j,p)+y/q
                den,num = t.denominator,t.numerator
                assert all(den <= n*(v*num % den) <= (n-1)*den for col in cols.values() for v in col if v)
            check(clock,additions,0,time=alias_witness(clock,additions,0))
            checked += 1
    print(f'Alias band: {checked} witnessed clocks, both ends of every old-safe band checked.')


if __name__ == '__main__':
    replay()
    family_replay()
