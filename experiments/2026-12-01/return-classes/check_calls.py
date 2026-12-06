"""Global opposite-slope clock enumeration, independent of the phase polygons."""
from collections import Counter
from fractions import Fraction as Q
from geometry import HERE,order,read,speeds,write
from score_height import height_peak


def check():
    cases = {r['case']:r for r in read(HERE/'cases.csv')}
    output = []
    stats = Counter()
    for call in read(HERE/'predictions.csv'):
        name = call['case']
        c = cases[name]
        core = tuple(map(int,c['core'].split()))
        u,v,q = int(c['u']),int(c['v']),int(call['q'])
        heights = []
        for sign,prefix in ((1,'p'),(-1,'m')):
            vs = speeds(core,u,v,q,sign)
            actual = height_peak(vs[:-1],vs[-1])
            heights.append(actual)
            ok = actual==Q(call[prefix+'_pred'])
            certified = int(call[prefix+'_cert'])
            if certified:
                assert ok,(name,sign,q)
            if name!='prior-seven':
                stats['height',certified,ok] += 1
        winner = order(*heights)
        tail_ok = winner==call['tail']
        if int(call['tail_cert']):
            assert tail_ok,(name,q)
        if name!='prior-seven':
            stats['tail',int(call['tail_cert']),tail_ok] += 1
            stats['finite',min(int(call['p_cert']),int(call['m_cert'])),winner==call['finite']] += 1
        output.append(dict(case=name,q=q,p_peak=heights[0],m_peak=heights[1],winner=winner,
                           tail_call=call['tail'],tail_cert=call['tail_cert']))
    write(HERE/'checked.csv',output)
    print(dict(stats))


if __name__=='__main__':
    check()
