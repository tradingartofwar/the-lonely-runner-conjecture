"""Score the sealed panel with independent allowed/forbidden interval constructions."""
from fractions import Fraction as F
from predict import HERE, emit, exit_labels, label
from score import feasible_intervals, forbidden_window, physical_blockers, rows


def checks():
    cases = rows(HERE/'panel.csv')
    forecasts = rows(HERE/'predictions.csv')
    assert len(cases)==len(forecasts)==len({r['case_id'] for r in cases})==352
    for s,p in zip(cases,forecasts,strict=True):
        assert s['case_id']==p['case_id']
        n = int(s['n_total'])
        speeds = tuple(map(int,s['moving_speeds'].split()))
        left,right = feasible_intervals(speeds,F(1,n))[0]
        assert (left,right)==forbidden_window(speeds,n)
        assert not physical_blockers(speeds,n,left)
        assert not physical_blockers(speeds,n,right)
        openers = tuple(map(label,exit_labels(speeds,left,F(1,n))))
        assert openers
        result = dict(case_id=s['case_id'],arm=s['arm'],first=left,window_end=right,openings=' '.join(openers))
        for method in ('previous','one','triple'):
            result[method]='abstain'
            if p[method]:
                assert p[method] in openers
                v,k = map(int,p[method].split(':'))
                t = (k+F(1,n))/v
                assert t==left and not physical_blockers(speeds,n,t)
                result[method]='first'
        yield result


if __name__=='__main__':
    emit(checks())
