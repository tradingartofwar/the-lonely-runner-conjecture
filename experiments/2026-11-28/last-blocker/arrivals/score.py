"""Score forecasts against two independent constructions of the exact first window."""
import csv
from fractions import Fraction as F
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[3]))
from lonely_runner.checker import feasible_intervals

forbidden_window = runpy.run_path(str(HERE.parent/'independent.py'))['first_window']
METHODS = ('old','extra','flat','deferred','jump3')


def rows(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))


def physical_blockers(speeds, n, time):
    p, q = time.as_integer_ratio()
    result = []
    for v in speeds:
        k, rem = divmod(v*p,q)
        if n*min(rem,q-rem) < q:
            result.append(f'{v}:{k+int(2*rem>q)}')
    return ' '.join(result)


def evaluate(row, pred):
    n = int(row['n_total'])
    speeds = tuple(map(int,row['moving_speeds'].split()))
    d = F(1,n)
    first, end = feasible_intervals(speeds,d)[0]
    assert (first,end) == forbidden_window(speeds,n)
    exits = ' '.join(f'{v}:{int(v*first-d)}' for v in speeds if (v*first-d).denominator == 1)
    assert exits and not physical_blockers(speeds,n,first)
    scored = dict(case_id=row['case_id'],arm=row['arm'],first=first,end=end,exits=exits)
    for key in METHODS:
        pair = pred[key]
        blockers = ''
        if not pair:
            outcome = 'abstain'
        else:
            v,k = map(int,pair.split(':'))
            assert v in speeds and 0 <= k < v
            t = (k+d)/v
            blockers = physical_blockers(speeds,n,t)
            if blockers:
                outcome = 'invalid'
            else:
                assert t >= first
                outcome = 'first' if t == first else 'later'
                if outcome == 'first':
                    assert pair in exits.split()
        scored[key] = outcome
        if key in ('old','flat','deferred'):
            scored[key+'_blockers'] = blockers
        if key in ('flat','deferred') and pred[key+'_cert'] == '1':
            assert outcome == 'first'
    for key in ('flat','deferred'):
        guessed = set(pred[key+'_arrivals'].split())
        actual = set(scored['old_blockers'].split())
        assert guessed <= actual
        scored[key+'_identifies'] = int(guessed == actual) if pred['old'] else ''
    return scored


def main():
    cases = rows(HERE/'panel.csv')
    forecasts = rows(HERE/'predictions.csv')
    ids = [r['case_id'] for r in cases]
    assert len(set(ids)) == len(ids) == 288 and ids == [r['case_id'] for r in forecasts]
    results = [evaluate(row,p) for row,p in zip(cases,forecasts)]
    writer = csv.DictWriter(sys.stdout,results[0],lineterminator='\n')
    writer.writeheader()
    writer.writerows(results)


if __name__ == '__main__':
    main()
