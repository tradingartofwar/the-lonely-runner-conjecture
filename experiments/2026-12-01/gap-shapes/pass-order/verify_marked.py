"""Score the already recorded decoder output using the independent interval oracle."""
from fractions import Fraction as F
from verify import read, write, reference, sides


def main():
    outcomes = []
    for r in read("marked-calls.csv"):
        speeds = tuple(map(int, r["speeds"].split()))
        observer = int(r["observer"])
        start, end = reference(speeds, observer)[0]
        cw, ccw = sides(speeds, observer, start)
        assert (start, cw, ccw, int(start == end)) == (
            F(r["time"]), r["cw"], r["ccw"], int(r["singleton"]))
        outcomes.append(dict(panel=r["panel"], speeds=r["speeds"], observer=observer,
                             first=start, first_end=end, cw=cw, ccw=ccw,
                             singleton=int(start == end), event=r["event"]))
    write("marked-checked.csv", outcomes)


if __name__ == "__main__":
    main()
