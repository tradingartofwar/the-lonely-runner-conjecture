"""An exact witness for an integer observer near the two original columns."""

from fractions import Fraction as F
from math import lcm

from adaptive_returns import absorb, eta, joint_shift, pick_clear_time, simultaneous_multiple


def _arc(low, high, red, anchor, x, period, p):
    """Initial phase, width and step of a packet on one common integer dial."""
    phase = (low-red)*(anchor+x)/p
    width = (high-low)*x/p
    step = (F(period*(low-red), p)) % 1
    den = lcm(phase.denominator, width.denominator, step.denominator)
    return int(phase*den), int(width*den), int(step*den), den


def near_witness(clock, additions, red):
    """Use original same-column spacing and rotate the opposite column as one arc."""
    p, n = clock.p, clock.n
    k = len(additions)
    red = F(red)
    if red.denominator != 1 or int(red) % p not in clock.columns:
        raise ValueError("Near witness requires an integer observer in an old residue class")
    if 4*max(clock.low-red, red-clock.high, 0) > p*p:
        raise ValueError("The observer exceeds the near-column distance bound")

    ruler = F(1,n)
    increments = [F(v)-red for v in additions if v != red]
    period, low, high = absorb(increments, k)
    if p <= k:
        raise ValueError("The prime must exceed the small orders used for absorption")
    rotating = [delta for delta in low if period*delta % p]
    fixed = [abs(F(delta,p)) for delta in low if period*delta % p == 0]
    fractional = [c for c in fixed if c.denominator > 1]
    anchor = simultaneous_multiple(fractional) if fractional else 1
    clearance = eta(k)
    obstacles = []
    for coefficient in fixed:
        if coefficient.denominator == 1 and 4*coefficient <= 5*p:
            # Modulo one this phase is coefficient*x, between a ruler and 5/6.
            continue
        if coefficient.denominator > 1 and 2*coefficient <= clearance*p:
            # At x=0 we placed it at least clearance from zero. Its subsequent
            # displacement is at most clearance/3 throughout the offset interval.
            continue
        obstacles.append((coefficient, coefficient*anchor, ruler))

    x = pick_clear_time(ruler, F(2,3*p), (), ruler, extra=obstacles)
    packets = [_arc(col[0], col[-1], red, anchor, x, period, p)
               for c, col in clock.columns.items() if c != int(red) % p]
    packets.extend(_arc(red+d, red+d, red, anchor, x, period, p) for d in rotating)
    for j in range(p):
        for origin, width, step, den in packets:
            start = (origin+j*step) % den
            if n*start < den or n*(start+width) > (n-1)*den:
                break
        else:
            base = (anchor+period*j+x)/p
            return joint_shift(base, period, high, ruler, k)
    raise AssertionError("No rotation escaped the projected blocked arcs")
