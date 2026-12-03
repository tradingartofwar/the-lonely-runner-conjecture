"""Rational bounds for arbitrary class occupancy via trigonometric polynomials."""
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import ceil, comb, gcd

from adaptive_exterior import near_exterior
from adaptive_far import far_witness
from adaptive_near import near_witness
from adaptive_returns import eta
from check_adaptive_additions import Clock, budgets, check, modulus_bound

P = 500009
LABELS = (0, 1, 142195, 483474, 108889, 346675)
DEGREES = {4: 4, 5: 5, 6: 5}


def hyperplanes(groups, degree):
    """Count precise affine resonance conditions, besides equality of labels."""
    maxlabel = groups - 1
    seen = set()
    for row in product(range(-degree, degree + 1), repeat=maxlabel):
        if sum(x != 0 for x in row) < 2:
            continue
        for red in range(groups):
            coeffs = row[:red] + (-sum(row),) + row[red:]
            if sum(x != 0 for x in coeffs) < 3:
                continue
            norm = reduce(gcd, coeffs)
            if next(x for x in coeffs if x) < 0:
                norm = -norm
            seen.add(tuple(x // norm for x in coeffs))
    return seen


def rotation_budget(groups, degree):
    others = groups - 1
    mean = F(comb(2 * degree, degree), 4**degree)
    outer_bump = F(13, 25)**degree
    return P * mean**(others - 1) * (mean - others * outer_bump)


def verify_uniform(groups, degree):
    planes = hyperplanes(groups, degree)
    expected = {4: 571, 5: 17990, 6: 255106}
    assert len(planes) == expected[groups]
    assert all(sum(x*y for x,y in zip(row, LABELS[:groups])) % P for row in planes)
    allowed = 1 - F(len(planes), P - groups + 1)
    protected = ceil(rotation_budget(groups, degree))
    assert protected == {4: 2023, 5: 701, 6: 103}[groups]
    max_exterior = F(0)
    for k in range(2,23):
        n = 1_000_000 + k
        ruler, upper = F(1,n), F(65,64*n)
        assert P*upper + 2*ruler < F(51,100)
        assert (1+F(22,7)/100)/2 < F(13,25)
        assert upper <= F(2,3*P) and protected > k*ceil(2*P*ruler)
        assert 2*k*ruler*(1+65/(eta(k)-ruler)) < 1
        for s in range(k):
            b = modulus_bound(2*P,s)
            spare = eta(groups+s)/b - ruler
            assert spare > 0
            loss = 2*(k-1-s)*(1+1/spare)
            assert loss < n
            max_exterior = max(max_exterior,loss)
        size_bounds = budgets(P,n,k)
        for key in ('grid and return sizes', 'fractional starting clearance',
                    'far grid spacing', 'far starting clearance',
                    'middle interval loss', 'far interval loss'):
            assert size_bounds[key] < n
    print(f'{groups} groups: {len(planes)} distinct exceptional relations; '
          f'nonresonant proportion at least {allowed}; at least {protected} rotations '
          f'before newcomers; exterior cost below {ceil(max_exterior)}.')


def full_spread_columns(p, labels, sizes):
    """Give every class both end positions while omitting a long interior interval."""
    columns = {}
    for index,(label,size) in enumerate(zip(labels,sizes)):
        split = (index+1)*size//(len(sizes)+1)
        slots = [*range(split), *range(p-size+split,p)]
        columns[label] = [label+p*i for i in slots]
    return columns


def replay(clock, additions, roles):
    count = 0
    for red in roles:
        distance = max(clock.low-red, red-clock.high, 0)
        if 4*distance >= clock.p**2:
            time = far_witness(clock,additions,red)
        elif red.denominator == 1 and red%clock.p in clock.columns:
            time = near_witness(clock,additions,red,max_offset=F(65,64*clock.n))
        else:
            time = near_exterior(clock,additions,red)
        check(clock,additions,red,time)
        count += 1
    return count


def replay_tests():
    # Test every single hand on three reduced clocks; these are direct
    # arithmetic replays, not applications of the million-size bounds.
    small_count = 0
    for g in DEGREES:
        p = 61
        labels = (0, 1, 7, 19, 37, 50)[:g]
        sizes = [120//g + (i < 120%g) for i in range(g)]
        clock = Clock(p,{c:range(c,c+p*size,p) for c,size in zip(labels,sizes)},2)
        additions = (-p, -2*p)
        all_roles = [v for col in clock.columns.values() for v in col] + list(additions)
        small_count += replay(clock,additions,all_roles)
    print(f'Reduced clocks: {small_count} witnesses spanning every hand on three clocks.')

    counts = []
    p, q, k = P, P**2, 22
    additions = (F(3,2),7,q,*(j*q for j in range(2,21)))
    for g in DEGREES:
        sizes = [1_000_000//g + (i < 1_000_000%g) for i in range(g)]
        cols = full_spread_columns(p,LABELS[:g],sizes)
        clock = Clock(p,cols,k)
        # Every original class and every newcomer may serve as observer.
        roles = [col[len(col)//2] for col in cols.values()] + list(additions)
        counts.append(replay(clock,additions,roles))
    # Test unbalanced populations and fractional newcomers with distinct orders.
    sizes = [499999,250000,200000,50001]
    clock = Clock(p,full_spread_columns(p,LABELS[:4],sizes),k)
    mixed = (F(p,2), F(p,3), F(q,5), F(1,29), F(3,31),-10**65,
             *(j*q for j in range(1,17)))
    counts.append(replay(clock,mixed,[0,*LABELS[1:4],*mixed[:6]]))
    print(f'Million-original-hand clocks: {counts} witnesses ({sum(counts)} total), '
          f'each checked against all {clock.n-1} opponents.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    for groups, degree in DEGREES.items():
        verify_uniform(groups, degree)
    replay_tests()
