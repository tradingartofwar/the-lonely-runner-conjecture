"""Post-score ablation: apply the same trial policy to simpler upper bounds."""
from fractions import Fraction as Q
from collections import defaultdict,Counter
from forecast_edges import core_patterns,pack,write
from verify_edges import nums,read,verify_trial


def compare():
    grouped = defaultdict(list)
    for e in read('edges.csv'):
        if e['group']=='challenge':
            grouped[e['number']].append(e)
    rows = []
    for r,c in zip(read('predictions.csv'),read('checked.csv')):
        if r['group']!='challenge':
            continue
        base,s = nums(r['base']),int(r['addition'])
        ps = core_patterns(base)
        owners = nums(r['positive'])
        caps = {i:ps[i].ceiling for i in owners}
        es = grouped[r['number']]
        bare = {i:max(Q(e['contact']) for e in es if int(e['owner'])==i) for i in owners}
        trials = dict(core=min(caps.values()),edges=min(bare.values()),both=Q(r['trial']))
        assert trials['both']==min(trials['core'],trials['edges'])
        row = dict(number=r['number'])
        for name,d in trials.items():
            call = pack(verify_trial(base,s,d)[1])
            assert not call or call==c['winners']
            row[name+'_height'],row[name+'_call'] = d,call
        rows.append(row)
    write('bounds-compared.csv',rows)
    print({n:sum(bool(r[n+'_call']) for r in rows) for n in ('core','edges','both')})


if __name__=='__main__':
    compare()
