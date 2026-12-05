"""Create the locked seven-local-speed predictions without consulting the phase model."""
from itertools import permutations
import csv
import sys

def forecasts():
    for middle in permutations('bcdef'):
        second='g'+''.join(middle)+'g'
        rank=second.index('f')+1
        yield dict(first='fbgdecf',second=second,rank=rank,
                   prediction='excluded' if rank<5 else 'undecided',
                   named_positive='yes' if second=='gbdefcg' else '')

def emit(rows):
    rows=iter(rows)
    first=next(rows)
    w=csv.DictWriter(sys.stdout,fieldnames=first,lineterminator='\n')
    w.writeheader();w.writerow(first);w.writerows(rows)

if __name__=='__main__':emit(forecasts())
