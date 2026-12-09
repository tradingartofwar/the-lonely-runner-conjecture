"""Check the prime-grid half-turn criterion using integer distances."""
from fractions import Fraction
from math import isqrt


def signed(value, p):
    return min(value % p, (-value) % p)


def first_relation(p):
    """Return length and exponent for the first directed cycle."""
    half_order = (p - 1) // 2
    powers_of_three = [1]
    power_of_two = 1
    for length in range(1, half_order + 1):
        power_of_two = 2 * power_of_two % p
        powers_of_three.append(3 * powers_of_three[-1] % p)
        for exponent, power in enumerate(powers_of_three):
            if signed(power, p) == signed(power_of_two, p):
                return length, exponent
    raise AssertionError('Multiplication by 1/2 must have finite order')


def cycle_classes(p, length, exponent):
    inverse_two = pow(2, -1, p)
    classes = []
    r = 1
    for step in range(length):
        classes.append(signed(r, p))
        r = r * inverse_two % p
        if step < exponent:
            r = 3 * r % p
    assert signed(r, p) == 1 and len(set(classes)) == length
    return classes


def safety_masks(p):
    """For each time, calculate all per-hand allowed parities from raw distances."""
    n = (p + 1) // 2
    q = 2*p
    masks = []
    for numerator in range(q):
        must_odd = 0
        must_even = 0
        for r in range(1, n):
            even = r if r % 2 == 0 else r + p
            odd = r if r % 2 else r + p
            if n * signed(numerator*even, q) < q:
                must_odd |= 1 << (r-1)
            if n * signed(numerator*odd, q) < q:
                must_even |= 1 << (r-1)
        masks.append((must_odd, must_even))
    return masks


def compare(p):
    h = (p-1)//2
    all_odd = (1 << h)-1
    masks = safety_masks(p)
    g, exponent = first_relation(p)
    expected_cycle = sum(1 << (r-1) for r in cycle_classes(p, g, exponent))
    neighbors = {}
    for a in range(1,p):
        r = pow(a, -1, p)
        one = 1 << (signed(r,p)-1)
        two = (1 << (signed(r*pow(2,-1,p),p)-1)
               | 1 << (signed(3*r*pow(2,-1,p),p)-1))
        neighbors[(2*a+p) % (2*p)] = one, two
    failed = 0
    for odd in range(1 << h):
        direct = {i for i,(required,forbidden) in enumerate(masks)
                  if (odd & required) == required and (odd & forbidden) == 0}
        predicted = {i for i,(one,two) in neighbors.items() if (odd & one) and not (odd & two)}
        if odd == all_odd:
            predicted.add(p)
        assert direct == predicted
        if odd and not direct:
            failed += 1
            assert odd.bit_count() >= g
        if odd == expected_cycle:
            assert not direct
    print(f'p={p}, {1 << h} patterns, g={g}, j={exponent}, {failed} nonempty patterns failing.')


def sample():
    p = 2_000_003
    assert all(p % d for d in range(2, isqrt(p)+1))
    g, exponent = first_relation(p)
    assert (g, exponent) == (674,469)
    odd = set(cycle_classes(p,g,exponent))
    inverse_two = pow(2,-1,p)
    assert all(signed(r*inverse_two,p) in odd or signed(3*r*inverse_two,p) in odd for r in odd)
    assert len(odd) < (p-1)//2
    assert min(Fraction(signed(9*d,14),14) for d in (1,2,4)) == Fraction(2,7)
    print(f'p={p}, g={g}, j={exponent}, primitive minimum-size failure certified.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions for this verifier')
    for p in (7,11,13,17,19,23,29,31):
        compare(p)
    sample()
