"""Report frozen outcomes by distribution and n, plus development-only recovery."""
from collections import Counter
from rule import HERE, forecasts
from score import rows


def main():
    outcomes = rows(HERE/'answers.csv')
    issued = rows(HERE/'predictions.csv')
    assert [r['case_id'] for r in outcomes] == [r['case_id'] for r in issued]
    for arm in ('near','wide','third'):
        selected = [(o,p) for o,p in zip(outcomes,issued) if o['arm']==arm]
        for n in ('7','8','9','all'):
            group = [(o,p) for o,p in selected if n=='all' or o['case_id'].split('-')[1]==n]
            print(arm,n,len(group),'first by previous / one jump / full',
                  *(sum(o[k]=='first' for o,p in group) for k in ('previous','one','full')),
                  'full status',dict(Counter(p['full_status'] for o,p in group)))
    dev = list(forecasts(HERE.parent/'stress-inputs.csv'))
    exact = rows(HERE.parent/'stress-answers.csv')
    for p,a in zip(dev,exact,strict=True):
        assert p['case_id']==a['case_id']
        for k in ('previous','one','full'):
            assert not p[k] or p[k] in a['exits'].split()
    print('Development firsts:',*(sum(bool(r[k]) for r in dev) for k in ('previous','one','full')))


if __name__=='__main__':
    main()
