"""Trace the two edit directions to physical guard/core contacts in case A8."""
from fractions import Fraction as Q
from audit_classes import verify_height
from geometry import HERE,core_peaks,loss_lines,model,peak_at,speeds,write
from score import circular_distance
from score_height import height_peak


def main():
    core = (1,35,38,46,74)
    u,v = 60,148
    h,times = core_peaks(core)
    assert h==Q(11,30) and times==[Q(23,60),Q(37,60)]
    rows = []
    for q in (105,106):
        for sign,target in ((1,Q(19,30)),(-1,Q(11,30))):
            m = model(core,u,v,sign,h,times)
            peak = peak_at(m,loss_lines(m,q%m.period),q)
            vs = speeds(core,u,v,q,sign)
            assert peak==height_peak(vs[:-1],vs[-1])
            t = verify_height(core,u,v,q,sign,peak)
            active = [n for n,w in zip((*core,u,v),vs) if circular_distance(w*t/q)==peak]
            if q==105:
                k = int(q*target-times[0])
                x = times[0]+k
                dt = Q(1,900)/(46+(148 if sign==1 else 60)+Q(1,q))
                assert (x/q-target)==-Q(1,900)
                assert min(circular_distance(w*x/q) for w in vs)==h-Q(1,900)
                assert min(circular_distance(w*(x+dt)/q) for w in vs)==peak
            rows.append(dict(q=q,edit='+' if sign==1 else '-',peak=peak,loss=h-peak,
                             first_best_time=t,active_original_speeds=' '.join(map(str,active))))
    write(HERE/'example.csv',rows)


if __name__=='__main__':
    main()
