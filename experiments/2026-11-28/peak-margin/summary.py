"""Print the audit and compare budgeted search and global margins within each n."""
import csv
import gzip
from collections import Counter
from fractions import Fraction as F
from measure import HERE, read, unpack


def main():
    observers=read(HERE/'observers.csv'); lineups=read(HERE/'lineups.csv')
    with gzip.open(HERE/'bounded.csv.gz','rt',newline='') as stream:
        bounded=list(csv.DictReader(stream))
    invalid=[r for r in observers if r['group']=='historical' and r['observer']=='0' and r['search']=='invalid']
    later=sum(any(F(t)>F(r['forecast_time']) for t in r['maximizing_times'].split()) for r in invalid)
    ids={r['case_id'] for r in invalid}
    worst=[F(r['weakest_ratio']) for r in lineups if r['group']=='historical' and r['case_id'] in ids]
    assert len(invalid)==len(worst)==24
    for tag,margins in [('speed zero',[F(r['ratio']) for r in invalid]),('worst observer',worst)]:
        print(tag,'minimum',min(margins),'at least 25%, 50% extra',*(sum(x>=t for x in margins) for t in (F(5,4),F(3,2))))
    print('Later peak in same period:',later)
    for tag,rows in [('historical',[r for r in observers if r['group']=='historical']),
                     ('ordinary',[r for r in observers if r['group']=='ordinary']),('box',bounded)]:
        for n in (7,8,9):
            group=[r for r in rows if int(r['n'])==n];focal=[r for r in group if r['observer']=='0']
            for role,data in [('zero',focal),('all',group)]:
                status=Counter(r['search'] for r in data)
                tight=[r for r in data if F(r['ratio'])==1]
                near=[r for r in data if 1<F(r['ratio'])<=F(11,10)]
                misses=[r for r in data if r['search']!='found']
                print(tag,n,role,len(data),dict(status),'tight/near',len(tight),len(near),
                      'missed tight/near',*(sum(r['search']!='found' for r in cat) for cat in (tight,near)),
                      'least missed R',min(F(r['ratio']) for r in misses))
    close=[r for r in bounded if r['search']!='found' and F(r['ratio'])<=F(11,10)]
    profiles={tuple(sorted({abs(v-int(r['observer'])) for v in unpack(r['speeds']) if v!=int(r['observer'])})) for r in close}
    print('Bounded close missed roles:',len(close),'distinct distance profiles:',sorted(profiles))
    return 0


if __name__=='__main__':
    main()
