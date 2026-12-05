"""Exact independent verification of returned times. Run with Python 3.10+."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt, lcm
from random import Random

from two_integer_additions import integer_witness
from two_real_returns import real_witness


@dataclass
class Clock:
    p: int
    columns: dict

    def __post_init__(self):
        self.low = min(col[0] for col in self.columns.values())
        self.high = max(col[-1] for col in self.columns.values())
        self.n = sum(map(len, self.columns.values())) + 2
        assert self.p >= 101 and all(self.p % d for d in range(2, isqrt(self.p) + 1))
        assert len(self.columns) == 2 and self.high - self.low < self.p ** 2
        assert 4 * self.n >= 7 * self.p
        for residue, col in self.columns.items():
            assert 0 <= residue < self.p and col[0] % self.p == residue
            if isinstance(col, range):
                assert col.step == self.p
            else:
                assert all(v % self.p == residue for v in col)
                assert all(u < v for u, v in zip(col, col[1:]))

    def speeds(self):
        for col in self.columns.values():
            yield from col


def verify(clock, pair, red, time):
    """Inspect actual opponents on a common integer dial, independent of witnesses."""
    assert time > 0
    scale = lcm(red.denominator, *(s.denominator for s in pair))
    red_tick = int(red * scale)
    period = time.denominator * scale
    num = time.numerator
    nearest = period
    count = 0
    for col in clock.columns.values():
        for speed in col:
            delta = speed * scale - red_tick
            if delta:
                phase = delta * num % period
                nearest = min(nearest, phase, period - phase)
                count += 1
    for speed in pair:
        delta = int(speed * scale) - red_tick
        if delta:
            phase = delta * num % period
            nearest = min(nearest, phase, period - phase)
            count += 1
    assert count == clock.n - 1
    assert clock.n * nearest >= period, (clock.p, pair, red, time, F(nearest, period))
    return F(nearest, period)


def check_red(clock, pair, red):
    if all(s.denominator == 1 for s in pair):
        t = integer_witness(clock, tuple(map(int, pair)), int(red))
    else:
        t = real_witness(clock, pair, red)
    return verify(clock, pair, red, t)


def check_pair(clock, pair, observers):
    assert pair[0] != pair[1]
    for v in pair:
        if v.denominator == 1:
            assert all(int(v) not in col for col in clock.columns.values())
    for red in observers:
        check_red(clock, pair, red)
    return len(observers)


def small_replay():
    rng = Random(71329)
    # First fixture has a full class. Second has independent internal holes,
    # negative speeds, and the minimum admissible integer N for p=101.
    p = 101
    full = range(0, p * p, p)
    smaller = range(1, 86 * p, p)
    core1 = Clock(p, {0: full, 1: smaller})
    seq1 = sorted(-4000 + k * p for k in rng.sample(range(p), 90))
    seq2 = sorted(-3993 + k * p for k in rng.sample(range(p), 85))
    core2 = Clock(p, {seq1[0] % p: seq1, seq2[0] % p: seq2})
    total = cases = 0
    for clock in (core1, core2):
        origin = clock.columns[next(iter(clock.columns))][0]
        q = p * p
        far = origin + 1000 * q
        third = next(r for r in range(p) if r not in clock.columns)
        novel = clock.low - p + (third - clock.low) % p
        big = p ** 36
        half = F(1, 2)
        a = F(1, 17)
        b = F(1, 10**24 + 7)
        pairs = [
            (origin + q, origin + 2*q), (origin - q, origin + q),
            (origin - p, origin - 2*p), (origin + big, origin - big*p),
            (novel, novel + p), (novel, novel - 2*p),
            (novel, novel + q), (novel, novel - 1 - q),
            (far, far + 1), (far, far + 2310),
            (far, far + 4*q), (far, far + 999*q),
            (origin - q, b), (a, far), (a, a+1), (b, b+2),
            (a, a-2*p), (b, -b), (a, a+half), (half, a),
            (half, half+1), (half, half+p), (half, half+91*p),
            (half, half+big), (F(-5, 2), F(-5, 2)-q),
        ]
        for _ in range(5):
            pairs.append(tuple(rng.sample(range(clock.high+1, clock.high+20*q), 2)))
        for pair in pairs:
            observers = [*clock.speeds(), *pair]
            total += check_pair(clock, pair, observers)
            cases += 1
    print(f"Small replay: {cases} lineups, {total} observer witnesses, all passed.")


def million_replay():
    p = 500_009
    q = p*p
    old_per_column = 500_000
    clock = Clock(p, {r: range(r, r + old_per_column*p, p) for r in (0, 1)})
    big = p**22
    half = F(1, 2)
    samples = [
        ((q, 2*q), (0, q, 2*q)),
        ((-big, big), (0,)),
        ((2, 2+p), (2,)),
        ((2, 2+q), (2+q,)),
        ((big, big+1), (big,)),
        ((big, big+4*q), (big,)),
        ((half, half+91*p), (0,)),
        ((F(1, 17), F(1, 17)+2*p), (F(1, 17),)),
        ((F(1, 37), F(1, 37)+1), (F(1, 37),)),
        ((F(1, 17), half), (half,)),
        ((F(1, 17), -q), (-q,)),
    ]
    total = sum(check_pair(clock, pair, reds) for pair, reds in samples)
    # A closed-form boundary witness for a core with the most obvious
    # possible collision on the entire old j/q grid.
    explicit = (1 + F(1, clock.n)) / p
    clearance = verify(clock, (q, 2*q), 0, explicit)
    assert clearance == F(1, clock.n)
    print(f"Million replay: {total + 1} witnesses, {clock.n-1} opponents each, all passed.")
    print(f"Repeated old slot: red 0, time {explicit}, clearance {clearance}.")


if __name__ == "__main__":
    small_replay()
    million_replay()
