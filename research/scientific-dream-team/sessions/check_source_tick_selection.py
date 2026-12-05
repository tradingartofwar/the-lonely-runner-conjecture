"""Select a failed parent tick from speed residues. Independent Fraction replay."""
import argparse
import hashlib
from fractions import Fraction

DEVELOPMENT = (13, [40, 15, 55, 17, 70, 128, 6, 7])
SPLITS = (2, 3)


def fixtures():
    for q, n in [(13, 9), (17, 12)]:
        m = (q - 1) // 2
        for row in range(1, 9):
            speeds = []
            for i in range(n - 1):
                key = f"session28|{q}|{row}|{i}".encode("ascii")
                b = hashlib.sha256(key).digest()
                r = i + 1 if i < m else 1 + b[0] % m
                residue = r if b[1] % 2 == 0 else q - r
                v = residue + q * (b[2] % 12)
                while v in speeds:
                    v += 6 * q
                speeds.append(v)
            yield f"{q}-{row}", q, speeds


def half_marks(speeds, q):
    """Cross out inverse classes of odd speeds and halved even speeds."""
    m = (q - 1) // 2
    occupied = {(v // 2 if v % 2 == 0 else v) % q for v in speeds}
    erased = {pow(a, -1, q) for a in occupied}
    return {(k, 2): (() if k in erased or q - k in erased else (1,))
            for k in range(1, m + 1)}


def third_marks(speeds, q):
    """Project small forbidden offsets to source ticks, once for each hand."""
    n = len(speeds) + 1
    cutoff = (3 * q - 1) // n
    erased = {1: set(), 2: set()}
    for v in speeds:
        inverse = pow(v, -1, q)
        for e in range(-cutoff, cutoff + 1):
            for b in (1, 2):
                if (e - b * v) % 3 == 0:
                    erased[b].add((e * inverse) % q)
    return {(k, 3): tuple(b for b in (1, 2) if k not in erased[b])
            for k in range(1, (q - 1) // 2 + 1)}


def predict(speeds, q):
    n = len(speeds) + 1
    assert n < q and 2 * q <= 3 * n
    return half_marks(speeds, q) | third_marks(speeds, q)


def distance(v, time):
    phase = (v * time) % 1
    return min(phase, 1 - phase)


def clearance(speeds, time):
    return min(distance(v, time) for v in speeds)


def replay(speeds, q):
    n = len(speeds) + 1
    ruler = Fraction(1, n)
    assert all(clearance(speeds, Fraction(k, q)) < ruler for k in range(q))
    actual = {}
    for p in SPLITS:
        good = {h for h in range(p * q)
                if clearance(speeds, Fraction(h, p * q)) >= ruler}
        for k in range(1, (q - 1) // 2 + 1):
            actual[k, p] = tuple(sorted(h % p for h in good if h % q == k))
    return actual


def first_choice(marks, q, candidates):
    for p in SPLITS:
        for k in candidates:
            keep = marks[k, p]
            if keep:
                b = min(keep)
                j = ((b - k) * pow(q, -1, p)) % p
                return k, p, Fraction(k + q * j, p * q)
    return None


def call_text(call):
    return "-" if call is None else f"{call[0]}@{call[2]}"


def report(name, speeds, q, marks):
    ticks = range(1, (q - 1) // 2 + 1)
    near = first_choice(marks, q, [1, 5])
    whole = first_choice(marks, q, ticks)
    by_source = [first_choice(marks, q, [k]) for k in (1, 5)]
    cols = [name] + ["-" if c is None else str(c[1]) for c in by_source]
    cols += [call_text(near), call_text(whole)]
    for p in SPLITS:
        cols.append(" ".join(str(k) for k in ticks if marks[k, p]) or "-")
    return " | ".join(cols)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["forecast", "replay"])
    args = parser.parse_args()
    print("row | from 1 | from 5 | pair pick | all-source pick | sources for 2 | sources for 3")
    for name, q, speeds in [("dev", *DEVELOPMENT), *fixtures()]:
        if args.mode == "forecast":
            marks = predict(speeds, q)
        else:
            marks = replay(speeds, q)
            assert marks == predict(speeds, q), name
        print(report(name, speeds, q, marks))


if __name__ == "__main__":
    main()
