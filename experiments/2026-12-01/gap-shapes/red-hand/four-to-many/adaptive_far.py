"""Exact rational witness for an added observer far from an original integer clock."""

from fractions import Fraction

from adaptive_returns import choose_modulus, eta, pick_clear_time, simultaneous_multiple


def far_witness(clock, additions, red):
    """Clear two or more unrestricted companions using the original speed span."""
    red = Fraction(red)
    p, n = clock.p, clock.n
    square = p*p
    nearest = max(clock.low-red, red-clock.high)
    if red not in additions or 4*nearest < square or clock.high-clock.low >= square:
        raise ValueError("Expected a far added observer and a bounded original interval")
    gaps = [abs(Fraction(v)-red) for v in additions if v != red]
    ruler = Fraction(1,n)
    middle = nearest <= 32*square
    base_scale = nearest if middle else square
    guaranteed = eta(len(gaps)) if gaps else Fraction(1)
    # Choose the modulus using every bounded integral gap before deciding
    # which gaps to clear by integer returns. This permits the cutoff to grow
    # with b without making the choice of b circular.
    bounded_integers = [gap.numerator for gap in gaps
                        if gap <= base_scale and gap.denominator == 1]
    b = choose_modulus(bounded_integers)
    fraction = min(Fraction(1), 10*b*guaranteed)
    cutoff = fraction*base_scale
    slow = [gap for gap in gaps if gap < cutoff]
    fast = [gap for gap in gaps if gap >= cutoff]
    j = simultaneous_multiple([gap/b for gap in slow]) if slow else 1
    start = Fraction(j,b)
    if slow and guaranteed/2 < ruler:
        raise ValueError("The simultaneous-return clearance is too short")

    # A middle-case interval has width at least 1/(24*b*A) when N>=120*b.
    # A fast gap occupies a fraction at most (2/N)*(1+24*b/fraction).
    # The large-distance interval uses 32 in place of 24. For either bound
    # b/fraction = max(b, 1/(10*eta(m))), independent of their product.
    if middle:
        # All b times the absolute old phases at start have the same residue.
        # Move away from the nearest integer, on the side of that residue.
        phase = b*nearest*start % 1
        inner, outer = ruler/nearest, 1/(20*b*nearest)
        if outer <= inner or 4*b > n:
            raise ValueError("Insufficient room inside a shifted lattice cell")
        if phase <= Fraction(1,2):
            left, right = start+inner, start+outer
        else:
            left, right = start-outer, start-inner
        return pick_clear_time(left, right, fast, ruler)

    # During this interval b times each old phase stays within 1/32 turn
    # of the representative b*nearest*t, up to an integer.
    stop = start+Fraction(1,32*b*square)
    forbidden = [(b*nearest, 0, b*ruler+Fraction(1,32))]
    return pick_clear_time(start, stop, fast, ruler, extra=forbidden)
