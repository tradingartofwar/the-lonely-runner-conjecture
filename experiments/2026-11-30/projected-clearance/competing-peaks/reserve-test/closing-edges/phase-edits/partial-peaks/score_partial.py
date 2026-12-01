"""Independent peak scoring by global clock enumeration and interval intersection."""
from collections import Counter
from forecast import HERE, Q, feasible_intervals, order, read, speeds, write
from score import exact_peak


def check():
    checked = []
    methods = ('ideal','uniform','fixed_call','local_call','level_call')
    counts = Counter()
    for r in read(HERE/'predictions.csv'):
        c = tuple(map(int,r['core'].split()))
        u,v,q = (int(r[key]) for key in ('u','v','q'))
        row = {key:r[key] for key in ('case','core','u','v','q','target')}
        peaks = []
        for sign,prefix,field in ((1,'p_','plus_status'),(-1,'m_','minus_status')):
            ds = speeds(c,u,v,q,sign)
            peak = exact_peak(ds)
            windows = feasible_intervals(ds,peak)
            assert windows and all(a==b for a,b in windows)
            peaks.append(peak)
            assert Q(r[prefix+'local'])<=peak<=Q(r[prefix+'upper'])
            assert peak<Q(r['target'])
            if peak==Q(r[prefix+'upper']):
                assert Q(r[prefix+'fixed'])==peak
            level = Q(r['test_level'])
            assert r[field]==('above' if peak>level else 'below' if peak<level else 'equal')
            row[prefix+'peak'] = peak
            row[prefix+'times'] = ' '.join(str(q*a) for a,b in windows)
            row[prefix+'shortfall'] = Q(r['target'])-peak
        row['winner'] = order(*peaks)
        group = r['case'].split('-')[0]
        for method in methods:
            state = 'blank' if r[method]=='?' else 'right' if r[method]==row['winner'] else 'wrong'
            assert method=='ideal' or state!='wrong'
            counts[group,method,state] += 1
        checked.append(row)
    write(HERE/'checked.csv',checked)
    for group in ('archive','fresh'):
        for method in methods:
            print(group,method,[counts[group,method,state] for state in ('right','wrong','blank')])
    fresh = [r for r in checked if r['case'].startswith('fresh')]
    print('q pairs',Counter((a['winner'],b['winner']) for a,b in zip(fresh[::2],fresh[1::2])))


if __name__=='__main__':
    check()
