"""Score the sealed forecasts with two exact interval constructions and the full-period peak."""
from fractions import Fraction as F
from four_rule import HERE,TRIPLE,emit,exit_labels,label,predict
from score import feasible_intervals,forbidden_window,physical_blockers,rows
from margins import maximum


def score_panel():
    inputs = rows(HERE/'panel.csv')
    predictions = rows(HERE/'predictions.csv')
    assert len(inputs)==len(predictions)==len({r['case_id'] for r in inputs})==288
    for x,p in zip(inputs,predictions,strict=True):
        assert x['case_id']==p['case_id']
        n = int(x['n_total'])
        speeds = tuple(map(int,x['moving_speeds'].split()))
        d = F(1,n)
        first,last = feasible_intervals(speeds,d)[0]
        assert (first,last)==forbidden_window(speeds,n)
        assert not any(physical_blockers(speeds,n,t) for t in (first,last))
        labels = [label(y) for y in exit_labels(speeds,first,d)]
        peak,peak_time,num_peaks = maximum(speeds)
        r = dict(case_id=x['case_id'],arm=x['arm'],n=n,observer=0,moving_speeds=x['moving_speeds'])
        for m in ('three','one','four'):
            if p[m]:
                assert p[m] in labels
                v,k = map(int,p[m].split(':'))
                assert (k+d)/v==first
            r[m]='first' if p[m] else 'abstain'
        yield dict(**r,first=first,end=last,openers=' '.join(labels),peak=peak,
                   best_over_required=n*peak,first_peak=peak_time,peak_count=num_peaks)


if __name__=='__main__':
    emit(score_panel())
