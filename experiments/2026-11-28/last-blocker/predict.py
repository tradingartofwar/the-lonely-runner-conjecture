"""Frozen predictor. Run with the speed-only CSV as its sole argument.

The stationary observer counts in n. Inspect only the first two closed
components for the three slowest speeds, up to 12 individual lap advances.
At component entry L, take the last exit E of the currently blocked runners.
Discard a component if E > R. Otherwise forecast E without inspecting it.
Earliest-time ties go to the smallest speed. No successor checks, exact
checker, later components, or fallback. Exhausting either budget abstains.
"""
import csv
from fractions import Fraction as F
import re
import sys


def components(core, d):
    laps = [0] * len(core)
    used = emitted = 0
    while all(j < v for j, v in zip(laps, core)):
        left = max((j + d) / v for j, v in zip(laps, core))
        ends = [(j + 1 - d) / v for j, v in zip(laps, core)]
        right = min(ends)
        if left <= right:
            yield left, right
            emitted += 1
            if emitted == 2:
                return
        finishing = [i for i, end in enumerate(ends) if end == right]
        used += len(finishing)
        if used > 12:
            return
        for i in finishing:
            laps[i] += 1


def predict(speeds, n):
    d = F(1, n)
    for left, right in components(sorted(speeds)[:3], d):
        blocks = []
        opening = []
        for v in speeds:
            x = v * left
            k = (x + F(1, 2)) // 1
            if abs(x - k) < d:
                blocks.append(((k + d) / v, v, k))
            if (x - d).denominator == 1:
                opening.append((v, int(x - d)))
        if not blocks:
            return min(opening)
        exit_time = max(t for t, v, k in blocks)
        if exit_time <= right:
            return min((v, k) for t, v, k in blocks if t == exit_time)
    return None


def main(path):
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['case_id', 'predicted_speed', 'predicted_lap'])
    with open(path, newline='') as rows:
        for row in csv.DictReader(rows):
            n = int(row['n_total'])
            speeds = list(map(int, re.findall(r'\d+', row['moving_speeds'])))
            if len(set(speeds)) != n - 1 or min(speeds) <= 0:
                raise ValueError(row['case_id'])
            writer.writerow([row['case_id'], *(predict(speeds, n) or ('', ''))])


if __name__ == '__main__':
    main(sys.argv[1])
