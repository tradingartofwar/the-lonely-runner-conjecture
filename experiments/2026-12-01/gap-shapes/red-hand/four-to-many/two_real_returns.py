"""Exact rational witnesses for the real-speed cases of the two-addition theorem."""

from fractions import Fraction
from itertools import product
from math import ceil, floor

from two_integer_additions import integer_witness, near_witness


def _distance(value):
    phase = value % 1
    return min(phase, 1 - phase)


def _separated_shift(value):
    """Move a nonintegral phase by at least one third of a turn."""
    return ceil(Fraction(1, 3) / _distance(value))


def _return_list(value):
    """Integer returns that separate two or three copies of a nonintegral phase."""
    distance = _distance(value)
    if distance == Fraction(1, 2):
        return (0, 1)
    step = 2 if distance > Fraction(2, 5) else 1
    step *= ceil(Fraction(1, 5) / _distance(step * value))
    return (0, step, 2 * step)


def _joint_return(base, offsets, ruler):
    """Sweep the two return lists, counting even coincident times with multiplicity."""
    first, second = offsets
    for i, j in product(_return_list(first), _return_list(second)):
        time = base + i + j
        if all(_distance(speed * time) >= ruler for speed in offsets):
            return time
    raise AssertionError("Joint return bound was violated")


def _red_with_integral_difference(clock, red, difference, ruler):
    """Witness for a nonintegral red with an integer difference to its companion."""
    if difference % 2:
        # The smallest such odd numerator puts red away from both parity classes.
        numerator = ceil(Fraction(1, 4) / _distance(red))
        if numerator % 2 == 0:
            numerator += 1
        return Fraction(numerator, 2)

    shift = _separated_shift(red)
    if difference % clock.p:
        first, second = sorted(clock.columns)
        base = Fraction(pow(second - first, -1, clock.p), clock.p)
        for time in (base, base + shift):
            if all(_distance((red - column) * time) >= ruler for column in clock.columns):
                return time
    else:
        base = ruler / abs(difference)
        # The expanded original interval has length <1/3, less than the
        # separation of the two candidate red positions on the circle.
        for time in (base, base + shift):
            lower = clock.low * base - red * time - ruler
            upper = clock.high * base - red * time + ruler
            if ceil(lower) > floor(upper):
                return time
    raise AssertionError("Both red positions met the forbidden original arc")


def real_witness(clock, additions, red):
    """Return an exact Fraction for integer or rational inputs satisfying the theorem."""
    first, second = additions
    if any(not isinstance(value, (int, Fraction)) for value in (first, second, red)):
        raise TypeError("Exact witnesses require int or Fraction speeds")
    first, second = Fraction(first), Fraction(second)
    red = Fraction(red)
    ruler = Fraction(1, clock.n)
    integral = tuple(int(value) for value in (first, second) if value.denominator == 1)

    if len(integral) == 2:
        return integer_witness(clock, integral, int(red))
    if len(integral) == 1:
        incoming = second if first.denominator == 1 else first
        if red == incoming:
            return Fraction(_separated_shift(red))
        dummy = max(clock.high, integral[0]) + 1
        base = integer_witness(clock, (*integral, dummy), int(red))
        for time in (base, base + _separated_shift(incoming)):
            if _distance((incoming - red) * time) >= ruler:
                return time
        raise AssertionError("A single forbidden interval covered both returns")

    if red in (first, second):
        companion = second if red == first else first
        difference = companion - red
        if difference.denominator == 1:
            return _red_with_integral_difference(clock, red, int(difference), ruler)
        return _joint_return(Fraction(0), (red, difference), ruler)

    offsets = (first - red, second - red)
    if first.denominator == second.denominator == 2:
        difference = int(second - first)
        base = near_witness(clock, (), int(red), half_difference=difference)
        for time in (base, base + 1):
            if all(_distance(speed * time) >= ruler for speed in offsets):
                return time
        raise AssertionError("Complementary half-integer failures violated the half-center bound")

    dummies = (clock.high + 1, clock.high + 2)
    base = integer_witness(clock, dummies, int(red))
    return _joint_return(base, offsets, ruler)
