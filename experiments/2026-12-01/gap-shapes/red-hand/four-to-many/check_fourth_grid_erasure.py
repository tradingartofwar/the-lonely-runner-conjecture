"""Exact weighted erasure budget and two matched four-class million-hand clocks."""
from decimal import Decimal, Inexact, Rounded, localcontext
from fractions import Fraction as F
from math import ceil

P = 500009
Q = P*P
M = 40000


def inverse_weight():
    """Count the omitted row weights for every nonzero symmetric class label."""
    # In exponent coordinates for the generator 3, sum 1_bad(u) w(c/u)
    # is a circular convolution. Pack coefficients in radix 10^9. A single
    # multiplication gives all linear coefficients without any digit carry.
    order = P-1
    powers = []
    v = 1
    for _ in range(order):
        powers.append(v)
        v = v*3 % P
    assert v == 1 and len(set(powers)) == order
    bad = [int(1000*u < 16*P or P-u <= 23) for u in powers]
    weights = [max(0, M-abs(z-P//2)) for z in powers]
    assert sum(bad) == 8023 and M*sum(bad) < 10**9
    with localcontext() as ctx:
        digits = 18*order
        ctx.prec = ctx.Emax = digits
        ctx.traps[Inexact] = ctx.traps[Rounded] = True
        def pack(values):
            return Decimal(''.join(f'{value:09d}' for value in reversed(values)))
        product = str(pack(bad)*pack(weights)).zfill(digits)
    def coefficient(i):
        j = digits - 9*(i+1)
        return int(product[j:j+9])
    numer, idx = max((coefficient(i)+coefficient(i+order), i) for i in range(order))
    assert numer == 28_831_942
    c = powers[idx]
    direct = sum(max(0,M-abs((c*pow(u,-1,P))%P-P//2))
                 for u,flag in zip(powers,bad) if flag)
    assert direct == numer
    print(f'Maximum omitted weight {numer}/{M}, attained at label {c}.')
    return F(numer,M)


def budget(omitted, fourth_size, k):
    n = 1_000_000+k
    small = 101837+fourth_size
    large = 161502
    average = F(small+large,2)
    main = F(M*small*large,P)
    spectral_loss = 1416*average*(1-average/P)
    per_fourth_hand = M+max(0, ceil(F(2*P*P,n)-P))
    per_newcomer = max(per_fourth_hand,average*ceil(F(2*P,n)))
    return main-spectral_loss-omitted*average-fourth_size*per_fourth_hand-k*per_newcomer


def check_budgets(omitted):
    limit = 38860
    sparse_min = (476*P)//1000+1
    short_max = (201*P)//1000+1
    assert (1_000_000-464325-sparse_min, sparse_min, short_max)==(297670,238005,100502)
    assert 161502 == P-short_max-sparse_min
    assert 101837 == P-short_max-297670
    # The upper endpoint minimizes the lower bound on the whole range.
    # The positive derivative from the main term is <13000; the centered
    # spectral, omitted-row and newcomer terms are nonincreasing.
    assert F(M*161502,P)<13000<M
    assert F(101837+limit+161502,2)<P/2
    least = min((budget(omitted,limit,k),k) for k in range(2,23))
    assert least[0]>5990 and least[1]==17
    assert budget(omitted,limit+1,17)<0
    print(f'Fourth class size {limit:,} leaves more than {int(least[0]):,} '
          f'weighted pairs for every k=2..22 (minimum at k={least[1]}).')


def matched_row():
    n = 1_000_022
    u0 = (P-3)//2
    inverse = pow(u0,-1,P)
    denominator = Q*n
    def clear(d,tick):
        r = d*(n*tick+1) % denominator
        return Q<=r<=denominator-Q
    def centered(v):
        return (v+P//2)%P-P//2

    branch = {}
    for label in (0,2,3):
        count = 0
        first = None
        remainder = label*u0 % P
        for j in range(P):
            tick = u0+P*j
            if not clear(1,tick):
                continue
            if label:
                h = (remainder-label*tick)//P * inverse % P
                # All other slots start at least one p-tick away and the
                # centered speeds can drift by less than 0.255 p-ticks.
                if not all(clear(label+P*centered(i),tick) for i in (h,h-inverse)):
                    continue
            count += 1
            if first is None:
                first = tick
        branch[label] = count,first
    assert {label:entry[0] for label,entry in branch.items()} == {0:500008,2:0,3:166673}
    tick = branch[3][1]
    assert tick == 41_670_500_054
    def opponents(fourth_label):
        yield from (P*i for i in range(-249994,249995) if i)
        yield -1
        yield 1
        yield from (fourth_label+P*i for i in range(-(P//2),P//2+1))
        yield from (Q*i for i in range(1,23))
    count = 0
    nearest = denominator
    for d in opponents(3):
        r = d*(n*tick+1)%denominator
        nearest = min(nearest,r,denominator-r)
        count += 1
    assert count==1_000_021 and nearest==Q
    alternate = (P//5+F(1,n))/P
    for label in (2,3):
        count = 0
        nearest = alternate.denominator
        for d in opponents(label):
            r = d*alternate.numerator % alternate.denominator
            nearest = min(nearest,r,alternate.denominator-r)
            count += 1
        assert count==n-1 and F(nearest,alternate.denominator)==F(1,n)
    print(f'Both matched clocks clear at t={alternate}, exact red clearance 1/{n}.')
    assert F(16,100)+F(P*65,64*n)*(F(1,2)+F(3,Q)) < F(P,n)
    print(f'Same row U={u0} (inverse {inverse}): baseline 500,008; label 2 zero; '
          f'label 3 166,673. Witness {F(n*tick+1,denominator)}, clearance 1/{n}.')


def boundary_clock():
    n = 1_000_022
    counts = {0:464325, 1:238005, P-1:258810, 2737:38860}
    assert sum(counts.values()) == 1_000_000
    tick = (P-3)//2+P
    t = F(128*n*tick+129,128*n*Q)
    def opponents():
        for label,population in counts.items():
            low = population//2
            high = population-low
            yield from (label+P*i for i in range(low) if i or label)
            yield from (label+P*i for i in range(P-high,P))
        yield from (Q*i for i in range(1,23))
    nearest,count = t.denominator,0
    for d in opponents():
        r = d*t.numerator % t.denominator
        nearest = min(nearest,r,t.denominator-r)
        count += 1
    assert count==1_000_021 and F(nearest*n,t.denominator)==F(129,128)
    print(f'Full 38,860-hand fourth class: time {t}, clearance 129/128 rulers.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    check_budgets(inverse_weight())
    matched_row()
    boundary_clock()
