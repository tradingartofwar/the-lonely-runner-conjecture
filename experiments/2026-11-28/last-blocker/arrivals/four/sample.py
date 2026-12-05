"""Choose prospective lineups from the protocol without inspecting any answers."""
import csv
from hashlib import sha256
from math import gcd
from random import Random
import sys
from four_rule import HERE,TRIPLE,emit


def draws(seed):
    if len(seed)!=40 or any(c not in '0123456789abcdef' for c in seed):
        raise ValueError('Supply the full freeze SHA')
    seen = set()
    for path in (TRIPLE/'panel.csv',HERE.parent/'pair/panel.csv',HERE.parent/'panel.csv',
                 HERE.parent/'stress-inputs.csv'):
        with path.open(newline='') as stream:
            seen.update(tuple(map(int,r['moving_speeds'].split())) for r in csv.DictReader(stream))
    for n in (8,9,10):
        for arm in ('near','wide','ordinary'):
            rng = Random(int.from_bytes(sha256(f'four/{seed}/{n}/{arm}'.encode()).digest(),'big'))
            count = 0
            for attempt in range(1,100001):
                if arm=='ordinary':
                    speeds = tuple(sorted(rng.sample(range(1,15*n+1),n-1)))
                else:
                    slow = tuple(sorted(rng.sample(range(1,3*n+1),n-5)))
                    if gcd(*slow)!=1:
                        continue
                    if arm=='near':
                        fast = [rng.randint(100*n,130*n)]
                        for _ in range(3):
                            fast.append(fast[-1]+rng.randint(1,2*n))
                    else:
                        fast = [rng.randint(5*n,7*n)]
                        for _ in range(3):
                            fast.append(rng.randint(2*fast[-1],4*fast[-1]))
                    speeds = (*slow,*fast)
                if gcd(*speeds)!=1 or speeds in seen:
                    continue
                seen.add(speeds)
                count+=1
                yield dict(case_id=f'{arm}-{n}-{count:02}',arm=arm,n_total=n,draw=attempt,
                           moving_speeds=' '.join(map(str,speeds)))
                if count==32:
                    break
            else:
                raise RuntimeError('Draw limit exceeded')


if __name__=='__main__':
    emit(draws(sys.argv[1]))
