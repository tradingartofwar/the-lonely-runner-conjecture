"""Exact checks for the quarter-turn induction and a distance-preserving reflection."""
from fractions import Fraction
from math import gcd


def gap(numerator, denominator):
    phase = numerator % denominator
    return min(phase, denominator - phase)


def common_step(speeds):
    return gcd(*(v - speeds[0] for v in speeds))


def removable(speeds):
    step = common_step(speeds)
    return [v for i, v in enumerate(speeds)
            if common_step(speeds[:i] + speeds[i+1:]) > step]


def check_large_clock():
    # This base has a common witness. A general four-hand base permits four times.
    speeds = [0, 1, 2, 3]
    times = [1, 1, 1, 1]
    denominator = 4
    for n in range(5, 1001):
        newcomer = 2*n + 1
        speeds = [2*v for v in speeds]
        new_denominator = 2*denominator
        for i, (red, p) in enumerate(zip(speeds, times)):
            if 4*gap((newcomer-red)*p, new_denominator) < new_denominator:
                times[i] = p + denominator
        speeds.append(newcomer)
        times.append(denominator)  # The newcomer sees the old group opposite at 1/2.
        denominator = new_denominator
    achieved = [min(gap((v-red)*p, denominator) for v in speeds if v != red)
                for red, p in zip(speeds, times)]
    assert len(set(speeds)) == 1000 and len(set(times)) == 1000
    assert denominator == 2**998
    assert achieved.count(denominator//4) == 999
    assert achieved.count(denominator//2) == 1
    print("1,000 red choices; 999,000 pairwise comparisons; 999 quarter turns, 1 half turn.")


def check_reflection():
    core = (5, 6, 10)
    distances = [gap(v, 15) for v in core]
    orbit = [b for b in range(15) if [gap(b*v, 15) for v in core] == distances]
    assert orbit == [1, 4, 11, 14]
    assert removable([0, 1, 5, 6, 10]) == []
    assert removable([0, 2, 4, 6, 1]) == [1]
    selected = [0, 0, 0]
    for w in range(1, 1001):
        if w in core:
            continue
        if 5*gap(w, 15) >= 15:
            index, t = 0, Fraction(1, 15)
        elif w % 15:
            index, t = 1, Fraction(4, 15)
        else:
            index, t = 2, Fraction(1, 15) + Fraction(1, 5*w)
        assert all(5*gap(v*t.numerator, t.denominator) >= t.denominator for v in (*core, w))
        selected[index] += 1
    assert selected == [665, 266, 66]
    print("Reflected orbit", orbit, "mod 15; added speeds certified by each time:", selected)


if __name__ == "__main__":
    check_large_clock()
    check_reflection()
