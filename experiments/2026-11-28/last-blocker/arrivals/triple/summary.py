"""Summarize the frozen comparisons; confirm the eleven old abstentions."""
from collections import Counter
from fractions import Fraction as F
from predict import HERE, PAIR, forecasts
from score import rows


def development():
    answers = {r['case_id']:r for r in rows(PAIR/'answers.csv') if r['arm']=='third'}
    counts = Counter()
    for p in forecasts(PAIR/'panel.csv'):
        r = answers.pop(p['case_id'],None)
        if r is None:
            continue
        assert bool(p['previous'])==(r['full']=='first')
        for method in ('previous','one','triple'):
            if p[method]:
                assert p[method] in r['openings'].split()
                counts[method] += 1
        counts['recovered'] += int(r['full']=='abstain' and bool(p['triple']))
    assert not answers
    print('Earlier three-fast development group',dict(counts))


def fresh():
    panel = rows(HERE/'margins.csv')
    assert len(panel)==352
    for arm in ('near','spread','ordinary','four'):
        for n in (7,8,9):
            group = [r for r in panel if r['case_id'].startswith(f'{arm}-{n}-')]
            if group:
                counts = [sum(r[m]=='first' for r in group) for m in ('pair','one_jump','triple')]
                print(arm,n,len(group),*counts,'smallest peak ratio',
                      min(F(r['best_over_required']) for r in group))
    print('Triple abstentions',[r['case_id'] for r in panel if r['triple']=='abstain'])


if __name__=='__main__':
    development()
    fresh()
