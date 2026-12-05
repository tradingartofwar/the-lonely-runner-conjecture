"""Draw prospectively from the freeze commit SHA. Contains no answer routine."""
import csv
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, lcm
from random import Random
import sys

from forecast import components, previous


def draws(seed, arm, n):
    key = f'next-arrivals-v1/{seed}/{arm}/{n}'.encode()
    return Random(int.from_bytes(sha256(key).digest(),'big'))


def eligible_pair(speeds, n):
    d = F(1,n)
    pair = previous['predict'](speeds,n)
    if not pair:
        return False
    forecast_time = (pair[1]+d)/pair[0]
    for left, right in components(speeds[:3],d):
        phase = speeds[-1]*left % 1
        if not d <= phase <= 1-d:
            return False
        if left <= forecast_time <= right:
            return left < forecast_time
    return False


def panel(seed):
    if len(seed) != 40 or any(c not in '0123456789abcdef' for c in seed):
        raise ValueError('Supply the full 40-character rule freeze commit SHA')
    for n in (7,8,9):
        seen = set()
        rng = draws(seed,'ordinary',n)
        count = 0
        for attempt in range(100000):
            speeds = tuple(sorted(rng.sample(range(1,15*n+1),n-1)))
            if speeds in seen or gcd(*speeds) != 1 or speeds[-1] <= 10*n:
                continue
            seen.add(speeds)
            count += 1
            yield (f'o{n}-{count:02}','ordinary',attempt+1,n,speeds)
            if count == 32:
                break
        else:
            raise RuntimeError('Ordinary draw cap')
        rng = draws(seed,'twins',n)
        count = 0
        for attempt in range(100000):
            core = sorted(rng.sample(range(1,11),3))
            mid = sorted(rng.sample(range(11,3*n+1),n-5))
            shared = tuple(core+mid)
            v = rng.randint(10*n+1,13*n)
            base = (*shared,v)
            twin = (*shared,v + n*lcm(*core))
            if gcd(*shared) != 1 or base in seen or twin in seen or not eligible_pair(base,n):
                continue
            assert previous['predict'](base,n) == previous['predict'](twin,n)
            seen.update((base,twin))
            count += 1
            yield (f'b{n}-{count:02}','base',attempt+1,n,base)
            yield (f't{n}-{count:02}','extra_laps',attempt+1,n,twin)
            if count == 32:
                break
        else:
            raise RuntimeError('Paired draw cap')


if __name__ == '__main__':
    writer = csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(['case_id','arm','draw_number','n_total','moving_speeds'])
    for case, arm, draw, n, speeds in panel(sys.argv[1]):
        writer.writerow([case,arm,draw,n,' '.join(map(str,speeds))])
