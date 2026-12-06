"""Check two identical boundary-only words with different opposite neighbors."""
from fractions import Fraction as F
from verify import reference, sides, write


def main():
    expected = "C+ 16+ C- C+ 7+"
    rows = []
    for c in (43, 45):
        speeds = (0, 7, 16, c)
        t, end = reference(speeds, 0)[0]
        events = []
        for v in speeds[1:]:
            for lap in range(v):
                for mark, sign in ((F(1, 4), "+"), (F(3, 4), "-")):
                    crossing = (lap + mark)/v
                    if crossing <= t:
                        events.append((crossing, ("C" if v == c else str(v)) + sign))
        word = " ".join(label for _, label in sorted(events))
        cw, ccw = sides(speeds, 0, t)
        assert t == F(1, 28) and word == expected
        assert len(set(time for time, _ in events)) == len(events)
        assert (cw, ccw) == ("7", "16" if c == 43 else "45")
        rows.append(dict(C=c, first=t, first_end=end, cw=cw, ccw=ccw, word=word,
                         pass_with_16=F(1, c - 16)))
    write("boundary-checked.csv", rows)


if __name__ == "__main__":
    main()
