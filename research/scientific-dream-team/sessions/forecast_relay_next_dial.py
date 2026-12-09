"""Dream Team forecasts for Relay's frozen next-dial comparison.

Only the common probes are evaluated. Replacement times are nominations for
the Representation Lab's independent replay.
"""
from fractions import Fraction
from math import gcd


def first_probes(speeds, q):
    n = len(speeds) + 1
    times = [Fraction(1 + j * q, 3 * q) for j in range(3) if (1 + j * q) % 3]
    return [frozenset(v for v in speeds if n * min((v*t) % 1, (-v*t) % 1) < 1)
            for t in times]


def select(speeds, q):
    n = len(speeds) + 1
    groups = first_probes(speeds, q)
    if any(not group for group in groups):
        return 'initial', None, (), groups, (0, 0)
    best = None
    considered = 0
    eligible = 0
    for d in range(n + 1, 3*q + 1):
        if d in (q, 2*q, 3*q):
            continue
        considered += 1
        orders = [d // gcd(v, d) for v in speeds]
        if 1 in orders:
            continue
        safe = {v for v, order in zip(speeds, orders) if order <= n}
        portions = [Fraction(len(safe & group), len(group)) for group in groups]
        if not min(portions):
            continue
        eligible += 1
        score = (min(portions), len(safe & (groups[0] | groups[1])), len(safe), -d)
        if best is None or score > best[0]:
            best = (score, d, len(safe) == len(speeds))
    work = (considered, eligible)
    if best is None:
        return 'abstain', None, (), groups, work
    _, d, guaranteed = best
    times = []
    for a in range(1, d // 2 + 1):
        if gcd(a, d) == 1:
            times.append(Fraction(a, d))
            if len(times) >= (1 if guaranteed else 2):
                break
    return 'forced' if guaranteed else 'forecast', d, tuple(times), groups, work


PANEL = """13-1|9|13|5,21,67,72,74,79,81,101
13-2|9|13|21,23,40,75,87,115,123,138
13-3|9|13|34,48,70,71,75,87,132,144
13-4|9|13|40,55,56,60,85,109,119,137
13-5|9|13|7,14,47,81,110,128,131,134
13-6|9|13|17,23,24,27,42,103,122,149
13-7|9|13|5,21,23,41,87,98,105,132
13-8|9|13|62,67,70,73,86,100,103,123
17-1|12|17|38,42,67,105,110,112,123,141,159,165,172
17-2|12|17|29,30,59,101,111,113,160,168,185,201,215
17-3|12|17|28,31,33,43,59,60,62,109,121,149,165
17-4|12|17|3,13,36,69,93,96,122,124,126,155,157
17-5|12|17|12,28,32,42,64,74,160,167,175,186,202
17-6|12|17|1,5,30,36,67,76,82,123,126,134,159
17-7|12|17|10,46,88,90,101,107,124,130,134,149,178
17-8|12|17|12,24,57,124,128,134,165,167,169,200,302"""


def format_group(group):
    return ", ".join(map(str, sorted(group))) or "clear"


def main():
    for line in PANEL.splitlines():
        name, count, q, values = line.split("|")
        speeds = list(map(int, values.split(",")))
        assert len(speeds) + 1 == int(count)
        state, d, times, groups, work = select(speeds, int(q))
        fields = (name, format_group(groups[0]), format_group(groups[1]), state,
                  str(d or "—"), ", ".join(map(str, times)) or "—",
                  f"{work[0]}/{work[1]}")
        print("| " + " | ".join(fields) + " |")


if __name__ == "__main__":
    main()
