"""Summarize preserved ledgers and replay the old 27 rows as development data."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from forecast import predictions
from score import METHODS, physical_blockers, rows

HERE = Path(__file__).resolve().parent


def development():
    inputs = rows(HERE.parents[1]/'missing-representations/handoff-test/last-blocker-inputs.csv')
    old = rows(HERE.parent/'answers.csv')
    totals = {k:Counter() for k in METHODS}
    correct_lists = Counter()
    for row,truth in zip(inputs,old,strict=True):
        pred = predictions(row)
        assert truth['case_id']==pred['case_id']
        n = int(row['n_total']); speeds = tuple(map(int,row['moving_speeds'].split()))
        for k in METHODS:
            status = 'abstain'
            if pred[k]:
                v,lap = map(int,pred[k].split(':'))
                t = (lap+F(1,n))/v
                if physical_blockers(speeds,n,t):
                    status = 'invalid'
                else:
                    status = 'first' if t==F(truth['first_time']) else 'later'
            totals[k][status] += 1
        if truth['score']=='invalid':
            actual = physical_blockers(speeds,n,F(truth['predicted_time']))
            for k in ('flat','deferred'):
                correct_lists[k] += (pred[k+'_arrivals']==actual)
    print('Development 27:',totals,'complete incoming labels on 24 misses:',correct_lists)


def main():
    development()
    results = rows(HERE/'answers.csv'); forecasts = rows(HERE/'predictions.csv')
    joined = list(zip(results,forecasts,strict=True))
    assert all(a['case_id']==p['case_id'] for a,p in joined)
    for arm in ('ordinary','base','extra_laps'):
        group = [(a,p) for a,p in joined if a['arm']==arm]
        print(arm, 'first / later / invalid / abstain:')
        for k in METHODS:
            statuses = Counter(a[k] for a,p in group)
            print(' ',k,*(statuses[c] for c in ('first','later','invalid','abstain')))
        for k in ('flat','deferred'):
            print(' ',k,'certified',sum(p[k+'_cert']=='1' for a,p in group),
                  'all blockers identified',sum(a[k+'_identifies']=='1' and a['old']=='invalid' for a,p in group))
    bases = {a['case_id'][1:]:a for a in results if a['arm']=='base'}
    twins = {a['case_id'][1:]:a for a in results if a['arm']=='extra_laps'}
    print('Paired first times differ:',sum(a['first']!=twins[i]['first'] for i,a in bases.items()))
    print('Certified deferred hits missed by three jumps:',sum(p['deferred_cert']=='1' and a['jump3']!='first' for a,p in joined))
    for n in '789':
        grp = [r for r in rows(HERE/'stress-answers.csv') if r['case_id'][1]==n]
        print('two-fast n='+n, 'baseline / repair', *(sum(r[k]=='first' for r in grp) for k in ('guard','repair')))


if __name__=='__main__':
    main()
