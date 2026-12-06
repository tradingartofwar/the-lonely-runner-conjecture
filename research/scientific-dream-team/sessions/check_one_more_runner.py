"""Exact fixed-red transition checks. Time is in [0,1/2] by reflection."""
from fractions import Fraction as F
from math import ceil, floor, gcd


def intersect(left, right):
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        a, b = left[i]
        c, d = right[j]
        if max(a, c) <= min(b, d):
            out.append((max(a, c), min(b, d)))
        if b <= d:
            i += 1
        if d <= b:
            j += 1
    return out


def windows(speeds, rho):
    out = [(F(0), F(1, 2))]
    for speed in speeds:
        allowed = [((k + rho) / speed, (k + 1 - rho) / speed)
                   for k in range(speed // 2 + 1)]
        out = intersect(out, allowed)
    return out


def gap(x):
    return min(x % 1, (-x) % 1)


def survives(window, speed, rho):
    a, b = window
    return gap(speed * (a + b) / 2) + speed * (b - a) / 2 >= rho


def witness(window, speed, rho):
    a, b = window
    c = (a + b) / 2
    phase = speed * c
    if gap(phase) >= rho:
        return c
    nearest = round(phase)
    sign = 1 if phase >= nearest else -1
    t = (nearest + sign * rho) / speed
    if a <= t <= b:
        return t
    return None


def exceptions(parts, rho):
    # The widest interval suffices for the unbounded tail of added speeds.
    width = max(b - a for a, b in parts)
    assert width > 0
    cutoff = ceil(2 * rho / width)
    lost = set()
    for speed in range(1, cutoff):
        verdicts = [survives(part, speed, rho) for part in parts]
        for (a, b), passed in zip(parts, verdicts):
            # Independent test for intersection with any safe lap of the new hand.
            assert passed == (ceil(speed*a - (1-rho)) <= floor(speed*b - rho))
        if not any(verdicts):
            lost.add(speed)
    return lost, cutoff


def trace():
    core = (1, 4, 5)
    rho = F(1, 5)
    assert windows(core, F(1, 4)) == [(F(5, 16), F(7, 20))]
    parts = windows(core, rho)
    assert parts == [(F(3, 10), F(9, 25)), (F(11, 25), F(9, 20))]
    assert exceptions(parts[:1], rho)[0] == {3}
    assert windows((*core, 3), rho) == parts[1:]
    assert all(gap(d*F(4, 9)) >= rho for d in (*core, 3))

    core = (1, 3, 4, 5)
    rho = F(1, 6)
    parts = windows(core, rho)
    assert parts == [(rho, rho), (F(13, 30), F(11, 24))]
    assert exceptions(parts[1:], rho)[0] == {2, 9}
    assert windows((*core, 9), rho) == [(rho, rho)]
    assert all(gap(d*rho) >= rho for d in (*core, 9))


def lr7_readback():
    core = (3, 9, 12, 13, 14)
    t = F(5, 28)
    new = windows(core, F(1, 7))
    part, = [window for window in new if window[0] <= t <= window[1]]
    assert part == (t, F(10, 49))
    assert intersect([part], windows(core, F(1, 6))) == [(F(13, 72), F(17, 84))]
    assert min(gap(d*t) for d in (*core, 15)) == F(1, 7)


def parent_panel():
    parents = set()
    for n in range(4, 16):
        consecutive = set(range(1, n))
        parents.add(tuple(sorted(consecutive)))
        for r in consecutive:
            parents.add(tuple(sorted((consecutive - {r}) | {n})))
    parents.update([(1, 4, 5), (1, 2, 8, 15), (1, 3, 4, 7),
                    (1, 3, 4, 5, 9), (1, 4, 5, 6, 7, 11)])

    total_finite = 0
    lost_by_old_windows = []
    for core in sorted(parents, key=lambda ds: (len(ds), ds)):
        n = len(core) + 1
        rho = F(1, n + 1)
        old = windows(core, F(1, n))
        new = windows(core, rho)
        lost, cutoff = exceptions(new, rho)
        assert not lost
        for w in range(1, cutoff + 1):
            if w in core:
                continue
            t = next(candidate for part in new
                     if (candidate := witness(part, w, rho)) is not None)
            assert all(gap(t*d) >= rho for d in (*core, w))
            total_finite += 1
        inherited = [part for part in new if intersect([part], old)]
        lost, _ = exceptions(inherited, rho)
        if lost:
            lost_by_old_windows.append((core, sorted(lost)))

    print(f"{len(parents)} fixed-red parents, {total_finite} explicit witnesses in finite checks")
    print(f"{len(lost_by_old_windows)} parents lose every old-witness component for some addition")
    for row in lost_by_old_windows:
        print(row)


def audit_consecutive_completion():
    comparisons = 0
    for m in range(5, 31):
        full = set(range(1, m))
        times = [F(k, m) for k in range(1, m//2 + 1) if gcd(k, m) == 1]
        for removed in sorted(full):
            core = sorted(full - {removed})
            old = windows(core, F(1, m-1))
            relaxed = windows(core, F(1, m))
            for t in times:
                part, = [part for part in relaxed if part[0] <= t <= part[1]]
                k = t.numerator  # t is in lowest terms with denominator m.
                from_old = bool(intersect([part], old))
                expected = (k*removed) % m in (1, m-1)
                assert from_old == expected
                assert expected or part == (t, t)
                comparisons += 1
            if gcd(removed, m) == 1:
                original = F(pow(removed, -1, m), m)
                shifted = original - F(1, m*(m-1)*(m-removed))
                assert min(gap(v*shifted) for v in core) >= F(1, m-1)
    print(f"{comparisons} component checks on primitive half-period ticks, M=5..30")


def audit_consecutive_addition():
    for n in range(4, 41):
        rho = F(1, n+1)
        part = (rho, F(n, (n-1)*(n+1)))
        assert exceptions([part], rho)[0] == set()
        assert part in windows(range(1, n), rho)
        for v in (n, n+1, n+2, 2*n, 12*n+3):
            t = F(1, 2*v - n + 1)
            assert min(gap((v-r)*t) for r in range(n)) == (v-n+1)*t >= rho


if __name__ == "__main__":
    trace()
    lr7_readback()
    audit_consecutive_completion()
    audit_consecutive_addition()
    parent_panel()
