"""Score locked forecasts and certify full-period peak for each chosen observer."""
from fractions import Fraction as F
from trial import HERE,rows,emit,label,exit_labels
from margins import maximum
from score import feasible_intervals,forbidden_window,physical_blockers


def checks():
    cases,guesses=rows(HERE/'panel.csv'),rows(HERE/'predictions.csv')
    assert len(cases)==len(guesses)==len({r['case_id'] for r in cases})==192
    for row,p in zip(cases,guesses,strict=True):
        assert row['case_id']==p['case_id']
        speeds=tuple(map(int,row['moving_speeds'].split()))
        n=int(row['n_total']); d=F(1,n)
        first,last=feasible_intervals(speeds,d)[0]
        assert (first,last)==forbidden_window(speeds,n)
        assert all(not physical_blockers(speeds,n,t) for t in (first,last))
        labels=[label(v) for v in exit_labels(speeds,first,d)]
        peak,t,num=maximum(speeds)
        result=dict(**row,observer=0)
        for method in ('four','one','five'):
            if p[method]:assert p[method] in labels
            result[method]='first' if p[method] else 'abstain'
        yield dict(**result,first=first,end=last,openers=' '.join(labels),peak=peak,
                   best_over_required=n*peak,first_peak=t,peak_count=num)


if __name__=='__main__':
    emit(checks())
