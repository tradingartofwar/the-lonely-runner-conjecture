"""Check the uniform bounds, then verify actual witnesses on full clocks."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt, lcm
from random import Random

from adaptive_exterior import near_exterior
from adaptive_far import far_witness
from adaptive_near import near_witness
from adaptive_returns import eta, simultaneous_multiple


def modulus_bound(cap, count):
    """lcm(1,...,h) > cap**count prevents every b <= h dividing the product."""
    h, multiple = 2, 2
    while multiple <= cap**count:
        h += 1
        multiple = lcm(multiple, h)
    return h


def budgets(p, n, k):
    """Sufficient inequalities for any k distinct real additions at these p,N."""
    m = k-1
    far_b = modulus_bound(32*p*p,m)
    ratio = max(far_b, 1/(10*eta(m)))
    lengths, coverings = [], []
    for s in range(k):
        b = modulus_bound(2*p,s)
        unit = 2*b/eta(s+2)
        lengths.append(unit)
        coverings.append(2*(m-s)*(1+unit))
    return {
        'grid and return sizes': 2*(2*k+1),
        'fractional starting clearance': 2/eta(k),
        'near offset loss': 2*k*(1+21/eta(k)),
        'near rotation loss scaled to N': n*F(2,3)+2+F(n*(1+2*k),p),
        'new-class initial clearance': max(lengths),
        'new-class interval loss': max(coverings),
        'far grid spacing': 120*far_b,
        'far starting clearance': 2/eta(m),
        'middle interval loss': 2*m*(1+24*ratio),
        'far interval loss': F(n,8)+4*far_b+2*m*(1+32*ratio),
    }


@dataclass
class Clock:
    p: int
    columns: dict
    k: int

    def __post_init__(self):
        self.n = sum(map(len,self.columns.values())) + self.k
        self.low = min(col[0] for col in self.columns.values())
        self.high = max(col[-1] for col in self.columns.values())
        assert len(self.columns) >= 2 and self.high-self.low < self.p**2
        assert 4*self.n >= 7*self.p and self.p > self.k
        assert self.p >= 2 and all(self.p % d for d in range(2,isqrt(self.p)+1))
        for c, col in self.columns.items():
            assert col[0] % self.p == c and col[-1] % self.p == c
            if isinstance(col,range):
                assert col.step == self.p
            else:
                assert all(a % self.p == c for a in col)
                assert all(a < b for a,b in zip(col,col[1:]))


def witness(clock, additions, red):
    distance = max(clock.low-red, red-clock.high, 0)
    if 4*distance >= clock.p**2:
        return far_witness(clock,additions,red)
    if red.denominator == 1 and red % clock.p in clock.columns:
        return near_witness(clock,additions,red)
    return near_exterior(clock,additions,red)


def check(clock, additions, red, time=None):
    """Verify the true phase of every opponent independently on one integer dial."""
    assert len(additions) == clock.k and len(set(additions)) == clock.k
    assert all(d not in col for d in additions if d.denominator == 1
               for col in clock.columns.values())
    t = witness(clock,additions,red) if time is None else time
    assert t > 0
    scale = lcm(red.denominator, *(v.denominator for v in additions))
    period = t.denominator*scale
    red_tick = int(red*scale)
    nearest, count = period, 0
    for col in clock.columns.values():
        for v in col:
            offset = v*scale-red_tick
            if offset:
                phase = offset*t.numerator % period
                nearest = min(nearest,phase,period-phase)
                count += 1
    for d in additions:
        offset = int(d*scale)-red_tick
        if offset:
            phase = offset*t.numerator % period
            nearest = min(nearest,phase,period-phase)
            count += 1
    assert count == clock.n-1 and nearest*clock.n >= period, (clock.p,additions,red,t)
    return t,F(nearest,period)


def small_replay():
    rng = Random(32374)
    p = 101
    left = range(0,p*p,p)
    right = sorted(3+p*i for i in rng.sample(range(p),83))
    count = 0
    # All inherited roles plus all inserted roles in these individual integer
    # clocks. The all-input numerical sufficient test is reserved for large p.
    for k in (3,4,8,13,22):
        extras = tuple(-p*i for i in range(1,k+1))
        clock = Clock(p,{0:left,3:right},k)
        for red in (*left,*right,*extras):
            check(clock,extras,red)
            count += 1
    for r in range(1,23):
        for _ in range(20):
            increments = [F(1,rng.randrange(2,100)) for i in range(r)]
            a = simultaneous_multiple(increments)
            assert a > 0 and all(min((a*v)%1,(-a*v)%1) >= eta(r) for v in increments)
    print(f'Small replay: {count} all-opponent witnesses; 440 simultaneous-return checks.')


def million_replay():
    p, k = 500_009, 22
    q = p*p
    clock = Clock(p,{c: range(c,c+500_000*p,p) for c in (0,1)},k)
    aliases = tuple(i*q for i in range(1,k+1))
    # Distinct integers that all agree with red zero at every j/q.
    counts = []
    for red in (0,*aliases):
        counts.append(check(clock,aliases,red))
    explicit = (1+F(1,clock.n))/p
    counts.append(check(clock,aliases,0,explicit))
    assert counts[-1][1] == F(1,clock.n)
    # Near observer in an unused class, with two formerly independent old
    # groups and a mix of very fast and bounded companions.
    root = F(3,2)
    mix = (root, *(root+v for v in (1,2*p,3*p,5*p,7*p,q,2*q,
                                      7*q,41*q,-101*q,11**70,F(1,101))))
    mix += tuple(root + q*j for j in range(111,120))
    for red in (root,0,mix[8]):
        counts.append(check(clock,mix,red))
    # Middle-distance and very distant observers, fractional starting phases,
    # slow and fast companions, and a 100+ digit relative speed.
    for far in (q+q//2+F(1,97), -10**114+F(1,97)):
        extras = (far, *(far+v for v in (1,2,3,5,7,11,13,F(1,31),
                                          -q-1,41*q,-10**95,10**110)))
        extras += tuple(far + q*j for j in range(111,120))
        counts.append(check(clock,extras,far))
    # Low-order fractional directions mixed with very large rational gaps.
    halfs = tuple(F(p,2**j) for j in range(1,k+1))
    counts.append(check(clock,halfs,0))
    print(f'Million replay: {len(counts)} witnesses, all {clock.n-1} opponents each.')
    print(f'All twenty-two coincide with red zero on the old grid: time {counts[0][0]}, '
          f'nearest clearance {counts[0][1]}; explicit {explicit} gives 1/{clock.n}.')


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    for k in range(2,23):
        n = 1_000_000+k
        checks = budgets(500_009,n,k)
        assert all(x < n for x in checks.values())
    print('Uniform inequalities passed for k = 2 through 22.')
    print('k=22 bounds:', {label:str(value) for label,value in checks.items()})
    following = budgets(500_009,1_000_023,23)
    assert following['new-class interval loss'] >= 1_000_023
    small_replay()
    million_replay()


if __name__ == '__main__':
    main()
