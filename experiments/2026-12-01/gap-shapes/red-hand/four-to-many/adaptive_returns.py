"""Exact rational implementation of the finite returns and interval estimates."""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil, isqrt
from random import Random
from itertools import count, product


@lru_cache(None)
def eta(r):
    """Uniform simultaneous clearance for r nonintegral increments."""
    if not r:
        return F(1,2)
    unit_ratio = F(1)
    for prime in range(2,r+1):
        if all(prime % d for d in range(2,isqrt(prime)+1)):
            unit_ratio *= F(prime,prime-1)
    return 1/max(F(4*r+2),2*r*unit_ratio)


def choose_modulus(positive_integers):
    """The least b >= 2 dividing none of these nonzero integers."""
    values = tuple(positive_integers)
    return next(b for b in count(2) if all(v % b for v in values))


def absorb(increments, r):
    """Make small orders integral, recalculating orders after each dilation."""
    high = list(map(F, increments))
    low = []
    factor = 1
    while True:
        for i, v in enumerate(high):
            order = (factor*v).denominator
            if order <= r:
                low.append(high.pop(i))
                factor *= order
                break
        else:
            return factor, tuple(low), tuple(high)


def _clear(x, radius):
    return radius <= x % 1 <= 1-radius


def joint_shift(base, factor, increments, ruler, r):
    """Search the product of r+1 well-separated returns for each increment."""
    steps = []
    for v in increments:
        x = F(factor*v)
        q = x.denominator
        if q <= r:
            raise ValueError("A low-order increment still needs absorption.")
        step = ((q//(r+1))*pow(x.numerator, -1, q)) % q
        steps.append(step)
    def trials():
        # Try the base and a reproducible sample before the finite exhaustive
        # fallback, to avoid a long lexicographic prefix on correlated inputs.
        yield (0,)*len(steps)
        if len(steps) >= 3:
            sample = Random(35711)
            for _ in range(4*(r+1)):
                yield tuple(sample.randrange(r+1) for s in steps)
        yield from product(range(r+1), repeat=len(steps))

    for indices in trials():
        t = base + factor*sum(i*s for i,s in zip(indices, steps))
        if all(_clear(v*t, ruler) for v in increments):
            return t
    raise ArithmeticError("Finite return bound did not supply a witness.")


def simultaneous_multiple(increments):
    """Choose a positive integer a making all ||a*x|| >= eta(len(increments))."""
    r = len(increments)
    if any(F(x).denominator == 1 for x in increments):
        raise ValueError("Simultaneous clearance needs nonintegral increments.")
    b, low, high = absorb(increments, r)
    radius = eta(r)
    # The low phases repeat modulo b. The simultaneous-clearance lemma
    # proves that this finite scan has a survivor, including the sieve bound.
    low_phases = [min(x%1,(-x)%1) for x in low]
    start = 1
    while start <= b:
        jumps = [ceil((round(start*v)+radius)/v)
                 for v in low_phases if not _clear(start*v,radius)]
        if not jumps:
            break
        # Every skipped integer remains within the current forbidden band
        # of the phase that gave the furthest right endpoint.
        start = max(jumps)
    else:
        raise ArithmeticError("No simultaneous low-order starting residue found.")
    return joint_shift(start,b,high,radius,r)


def _prefix(x, width):
    lap = x//1
    return lap*width + min(x-lap, width)


def pick_clear_time(left, right, speeds, ruler, extra=()):
    """Bisect a window with positive length left after summing forbidden lengths.

    An extra constraint (f,o,r) requires distance of f*t+o to integers >= r.
    """
    constraints = [(F(s),F(0),ruler) for s in speeds] + list(extra)
    positive = []
    for frequency, offset, radius in constraints:
        if not frequency:
            if not _clear(offset,radius):
                raise ValueError("A constant phase blocks the whole window.")
            continue
        if frequency < 0:
            frequency, offset = -frequency, -offset
        positive.append((frequency,offset,radius))

    def room(lo, hi):
        free = hi-lo
        for f,o,r in positive:
            blocked = _prefix(f*hi+o+r,2*r) - _prefix(f*lo+o+r,2*r)
            free -= blocked/f
        return free

    left, right = F(left), F(right)
    free = room(left,right)
    if free <= 0:
        raise ValueError("No positive interval measure certified.")
    while True:
        mid = (left + right)/2
        if all(_clear(f*mid+o,r) for f,o,r in positive):
            return mid
        first = room(left,mid)
        if 2*first >= free:
            right, free = mid, first
        else:
            left, free = mid, free-first
