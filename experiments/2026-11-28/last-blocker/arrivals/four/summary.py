"""Replay the development group and report prospective outcomes by count and arm."""
from fractions import Fraction as F
from four_rule import HERE,TRIPLE,label,predict,prior
from score import rows


def run():
    historic = {x['case_id']:x for x in rows(TRIPLE/'answers.csv') if x['arm']=='four'}
    scores=[0,0,0]
    for x in rows(TRIPLE/'panel.csv'):
        r=historic.pop(x['case_id'],None)
        if r is None:
            continue
        n=int(x['n_total'])
        speeds=tuple(map(int,x['moving_speeds'].split()))
        for i,forecast in enumerate((prior(speeds,n),predict(speeds,n,1),predict(speeds,n))):
            if forecast.pair:
                assert label(forecast.pair) in r['openings'].split()
                scores[i]+=1
    assert not historic and scores==[63,51,64]
    print('Archived four-fast group (64):',scores)
    panel=rows(HERE/'answers.csv')
    for arm in ('near','wide','ordinary'):
        for n in (8,9,10):
            group=[r for r in panel if r['arm']==arm and int(r['n'])==n]
            counts=[sum(r[m]=='first' for r in group) for m in ('three','one','four')]
            print(arm,n,len(group),*counts,min(F(r['best_over_required']) for r in group))
    print('Largest tested jump count',max(int(p['max_jumps']) for p in rows(HERE/'predictions.csv')))


if __name__=='__main__':
    run()
