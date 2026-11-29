"""Generate speed-only fresh panels keyed to the rule-freeze commit."""
import csv
from hashlib import sha256
from math import gcd
from random import Random
import sys
from rule import HERE
from stress import emit


def rng_from(seed, group, n):
    key = f'pair-at-opening/v1/{seed}/{group}/{n}'.encode()
    return Random(int.from_bytes(sha256(key).digest(), 'big'))


def historical():
    seen = set()
    for path in (HERE.parent/'stress-inputs.csv', HERE.parent/'panel.csv'):
        with path.open(newline='') as stream:
            seen.update(tuple(map(int,r['moving_speeds'].split())) for r in csv.DictReader(stream))
    return seen


def sample(seed):
    if len(seed)!=40 or any(c not in '0123456789abcdef' for c in seed):
        raise ValueError('Full freeze SHA required')
    seen = historical()
    for n in (7,8,9):
        for group in ('paired','third'):
            rng = rng_from(seed,group,n)
            count = 0
            for attempt in range(1,100001):
                size = n-3 if group=='paired' else n-4
                slow = tuple(sorted(rng.sample(range(1,3*n+1),size)))
                u = rng.randint(100*n+1,130*n)
                close = u+rng.randint(1,2*n)
                if group=='paired':
                    arms = [('near',(*slow,u,close)),('wide',(*slow,u,rng.randint(4*u,9*u)))]
                else:
                    arms = [('third',(*slow,u,close,close+rng.randint(1,2*n)))]
                if gcd(*slow)!=1 or any(speeds in seen for _,speeds in arms):
                    continue
                count += 1
                for arm,speeds in arms:
                    seen.add(speeds)
                    yield dict(case_id=f'{arm}-{n}-{count:02}',arm=arm,n_total=n,
                               draw=attempt,moving_speeds=' '.join(map(str,speeds)))
                if count==32:
                    break
            else:
                raise RuntimeError('Draw cap exceeded')


if __name__=='__main__':
    emit(sample(sys.argv[1]))
