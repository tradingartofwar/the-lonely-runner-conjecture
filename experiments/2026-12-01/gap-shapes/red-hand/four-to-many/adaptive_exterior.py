"""Witness for a nearby added observer outside all original residue classes."""
from fractions import Fraction

from adaptive_returns import choose_modulus, eta, pick_clear_time, simultaneous_multiple


def near_exterior(clock, additions, red):
    """Return a time for exact rational inputs satisfying the exterior proof's bounds."""
    red = Fraction(red)
    p, n = clock.p, clock.n
    cap = 2*p*p
    if red not in additions or any(((red-c)/p).denominator == 1 for c in clock.columns):
        raise ValueError("Expected an added observer outside all original classes.")
    if max(abs(red-clock.low), abs(red-clock.high)) > cap:
        raise ValueError("Observer exceeds the nearby case's physical span.")
    gaps = [Fraction(s)-red for s in additions if s != red]
    bounded = [d for d in gaps if abs(d) <= cap]
    fast = [abs(d) for d in gaps if abs(d) > cap]
    integral_quotients = [abs(q.numerator) for d in bounded
                          for q in (d/p,) if q.denominator == 1]
    b = choose_modulus(integral_quotients)
    increments = [(c-red)/p for c in clock.columns]
    increments.extend(d/(b*p) for d in bounded)
    clearance = eta(len(increments))
    ruler = Fraction(1,n)
    spare = clearance/b - ruler
    if spare < 0 or (fast and not spare):
        raise ValueError("The folded old clearance is smaller than the physical ruler.")
    numerator = simultaneous_multiple(increments)
    start = Fraction(numerator, b*p)
    if not fast:
        return start
    # The furthest retained speed moves at most cap times the time shift.
    # Spend the actual spare clearance available after reserving one ruler.
    stop = start + spare/cap
    return pick_clear_time(start, stop, fast, ruler)
