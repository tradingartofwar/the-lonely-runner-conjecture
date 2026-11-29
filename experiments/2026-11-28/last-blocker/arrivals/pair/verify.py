"""Open the committed panel. The two physical oracles do not call the predictor."""
from fractions import Fraction as F
from rule import HERE, exit_labels, label
from score import feasible_intervals, forbidden_window, physical_blockers, rows
from stress import emit


def checks():
    inputs = rows(HERE/'panel.csv')
    predictions = rows(HERE/'predictions.csv')
    assert len(inputs)==len(predictions)==288
    assert len(set(r['case_id'] for r in inputs))==288
    for row,p in zip(inputs,predictions,strict=True):
        assert row['case_id']==p['case_id']
        speeds = tuple(map(int,row['moving_speeds'].split()))
        n = int(row['n_total'])
        d = F(1,n)
        first,end = feasible_intervals(speeds,d)[0]
        assert (first,end)==forbidden_window(speeds,n)
        assert not physical_blockers(speeds,n,first) and not physical_blockers(speeds,n,end)
        openers = list(map(label,exit_labels(speeds,first,d)))
        result = dict(case_id=row['case_id'],arm=row['arm'],first=first,window_end=end,
                      openings=' '.join(openers))
        for method in ('previous','one','full'):
            result[method]='abstain'
            if p[method]:
                v,k=map(int,p[method].split(':'))
                t=(k+d)/v
                assert v in speeds and t==first and p[method] in openers
                assert not physical_blockers(speeds,n,t)
                result[method]='first'
        yield result


if __name__=='__main__':
    emit(checks())
