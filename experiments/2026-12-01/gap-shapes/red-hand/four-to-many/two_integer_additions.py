"""Construct exact times for the bounded-span two-column integer clock."""

from fractions import Fraction


def _clear_phase(phase, center, radius):
    remainder = (phase - center) % 1
    return radius <= remainder <= 1 - radius


def _blocked_prefix(phase, width):
    """Integral from zero through phase of the periodic blocker [0, width]."""
    whole = phase // 1
    return whole * width + min(phase - whole, width)


def _blocked_length(left, right, obstacle):
    speed, center, radius = obstacle
    offset = radius - center
    width = 2 * radius
    return (_blocked_prefix(speed * right + offset, width)
            - _blocked_prefix(speed * left + offset, width)) / speed


def _pick_offset(left, right, obstacles):
    """Bisect towards the half with more certified room than its blockers use."""
    def room(lo, hi):
        return hi - lo - sum(_blocked_length(lo, hi, obs) for obs in obstacles)

    remaining = room(left, right)
    if remaining <= 0:
        raise ValueError('The offset interval has no certified positive free measure.')
    while True:
        middle = (left + right) / 2
        if all(_clear_phase(speed * middle, center, radius)
               for speed, center, radius in obstacles):
            return middle
        first_half = room(left, middle)
        if 2 * first_half >= remaining:
            right, remaining = middle, first_half
        else:
            left, remaining = middle, remaining - first_half


def _find_shift(clock, red, offset, groups, other_speeds=(), half_difference=0):
    """Find j at t=(j+offset)/p using one arithmetic interval per column."""
    p, n = clock.p, clock.n
    num, divisor = offset.numerator, offset.denominator
    den = p * divisor
    # Each (origin, span, step) describes an unwrapped forbidden arc calculation.
    arcs = [((low - red) * num, (high - low) * num, (low - red) % p * divisor)
            for low, high in groups]
    arcs.extend(((speed - red) * num, 0, (speed - red) % p * divisor)
                for speed in other_speeds)
    upper = (n - 1) * den
    for j in range(p):
        for origin, span, step in arcs:
            position = (origin + j * step) % den
            if n * position < den or n * (position + span) > upper:
                break
        else:
            if half_difference:
                phase = half_difference * (j * divisor + num) % den
                if n * abs(2 * phase - den) < 4 * den:
                    continue
            return Fraction(j * divisor + num, den)
    raise ValueError('All residue shifts were blocked.')


def near_witness(clock, additions, red, half_difference=0):
    """Construct a time for an original or nearby observer in an old class.

    ``additions`` contains integral new speeds. A nonzero ``half_difference``
    requests clearance 2/N from half a turn for this integral phase difference.
    """
    p, n = clock.p, clock.n
    radius = Fraction(1, n)
    if red % p not in clock.columns:
        raise ValueError('The nearby observer must occupy an original remainder.')
    others = [v for v in additions if v != red]
    obstacles = [(abs(v - red) // p, 0, radius) for v in others
                 if (v - red) % p == 0 and abs(v - red) > p * p]
    half_difference = abs(half_difference)
    if half_difference and half_difference % p == 0:
        obstacles.append((half_difference // p, Fraction(1, 2), 2 * radius))
    offset = _pick_offset(radius, Fraction(2, 3 * p), obstacles)
    groups = [(column[0], column[-1]) for c, column in clock.columns.items()
              if c != red % p]
    different = [v for v in others if (v - red) % p]
    return _find_shift(clock, red, offset, groups, different, half_difference)


def _nearest(value):
    return (2 * value.numerator + value.denominator) // (2 * value.denominator)


def _far_witness(clock, red, companion):
    n, p = clock.n, clock.p
    width = clock.high - clock.low
    low_gap, high_gap = sorted((abs(clock.low - red), abs(clock.high - red)))
    gap = abs(red - companion)
    if 4 * gap >= low_gap:
        start = Fraction(1, 4 * high_gap)
        phase = start * gap
        if _clear_phase(phase, 0, Fraction(1, n)):
            return start
        return (_nearest(phase) + Fraction(1, n)) / gap
    if gap >= 4 * width:
        phase = Fraction(low_gap, 2 * gap)
        return (_nearest(phase - Fraction(1, 2)) + Fraction(1, 2)) / low_gap

    # At time 1/b old hands either coincide or have at least 1/b clearance.
    # Choose b that keeps the companion away and leaves 6/N clearance.
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23)
    scale = p // 10
    choices = (*small, scale, scale + 1, 2 * scale + 1)
    modulus = next(b for b in choices if b > 1 and 6 * b <= n and gap % b)
    return Fraction(1, modulus) + Fraction(1, n * low_gap)


def integer_witness(clock, additions, red):
    """Construct a rational qualifying time for red after two integer additions.

    The original columns have integral speeds, common span below p², and two
    distinct remainders modulo the prime p. The theorem uses p>=101, N>=7p/4.
    Each column sequence is indexed only at its two endpoints.
    """
    first, second = additions
    p, n = clock.p, clock.n
    if red not in (first, second):
        return near_witness(clock, additions, red)
    companion = second if red == first else first
    gap = abs(red - companion)
    if red % p in clock.columns:
        hull_distance = max(clock.low - red, red - clock.high, 0)
        if 4 * hull_distance >= p * p:
            return _far_witness(clock, red, companion)
        return near_witness(clock, additions, red)
    if gap % p:
        return Fraction(1, p)
    if gap == p:
        remainders = [(c - red) % p for c in clock.columns]
        for j in range(1, p):
            if all(1 < c * j % p < p - 1 for c in remainders):
                odd = j if j % 2 else j + p
                return Fraction(odd, 2 * p)
        raise ValueError('No parity shift clears the old columns.')
    offset = Fraction(p, n * gap)
    groups = [(column[0], column[-1]) for column in clock.columns.values()]
    return _find_shift(clock, red, offset, groups)
