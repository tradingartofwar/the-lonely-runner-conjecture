"""Draw from speed conditions alone using the freeze SHA as seed."""
import csv
from hashlib import sha256
from math import gcd
from random import Random
import sys
from predict import HERE, PAIR, emit


def sample(seed):
    if len(seed)!=40 or any(c not in '0123456789abcdef' for c in seed):
        raise ValueError('Expected the full freeze SHA')
    seen = set()
    for path in (PAIR/'panel.csv',HERE.parent/'panel.csv',HERE.parent/'stress-inputs.csv'):
        with path.open(newline='') as stream:
            seen.update(tuple(map(int,r['moving_speeds'].split())) for r in csv.DictReader(stream))
    for n in (7,8,9):
        groups = ('near','spread','ordinary') if n==7 else ('near','spread','ordinary','four')
        for group in groups:
            seed_bytes = sha256(f'three-at-an-opening/{seed}/{group}/{n}'.encode()).digest()
            rng = Random(int.from_bytes(seed_bytes,'big'))
            count = 0
            for attempt in range(1,100001):
                if group=='ordinary':
                    speeds = tuple(sorted(rng.sample(range(1,15*n+1),n-1)))
                    eligible = gcd(*speeds)==1
                else:
                    size = n-5 if group=='four' else n-4
                    slow = tuple(sorted(rng.sample(range(1,3*n+1),size)))
                    if group=='spread':
                        u = rng.randint(8*n,11*n)
                        v = rng.randint(4*u,7*u)
                        fast = [u,v,rng.randint(4*v,7*v)]
                    else:
                        fast = [rng.randint(100*n+1,130*n)]
                        for _ in range(3 if group=='four' else 2):
                            fast.append(fast[-1]+rng.randint(1,2*n))
                    speeds = (*slow,*fast)
                    eligible = gcd(*slow)==1
                if not eligible or speeds in seen:
                    continue
                seen.add(speeds)
                count += 1
                yield dict(case_id=f'{group}-{n}-{count:02}',arm=group,draw=attempt,n_total=n,
                           moving_speeds=' '.join(map(str,speeds)))
                if count==32:
                    break
            else:
                raise RuntimeError('Draw cap exceeded')


if __name__ == '__main__':
    emit(sample(sys.argv[1]))
