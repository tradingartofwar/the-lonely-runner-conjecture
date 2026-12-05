"""Open the exact answer key only after the forecasts have been committed."""
from fractions import Fraction as F
from trial_six import HERE,rows,emit,exit_labels,label
from margins import maximum
from score import feasible_intervals,forbidden_window,physical_blockers

def score():
    cases,pred=rows(HERE/'panel.csv'),rows(HERE/'predictions.csv')
    assert len(cases)==len(pred)==len({r['case_id'] for r in cases})==192
    for r,p in zip(cases,pred,strict=True):
        assert r['case_id']==p['case_id']
        n=int(r['n_total']);d=F(1,n);s=tuple(map(int,r['moving_speeds'].split()))
        start,end=feasible_intervals(s,d)[0]
        assert (start,end)==forbidden_window(s,n)
        assert all(not physical_blockers(s,n,t) for t in (start,end))
        labels=[label(z) for z in exit_labels(s,start,d)]
        peak,when,num=maximum(s)
        checks={method:('first' if p[method] in labels else 'wrong') if p[method] else 'abstain' for method in ('five','one','six')}
        yield dict(**r,observer=0,**checks,reason=p['reason'],max_jumps=p['max_jumps'],first=start,end=end,
                   openers=' '.join(labels),peak=peak,best_over_required=n*peak,first_peak=when,peak_count=num)

if __name__=='__main__':emit(score())
