"""Neon's single recentering check, separate from the search panel."""
from fractions import Fraction as F
from math import floor, fsum, log, pi, sin, sqrt, tan

from window_replay import component, distances, feasible_intervals

VS = (5,14,22,31,34,41,88,97)
PICKS = (F(11,36), F(2,37))
H = F(1,9)


def wave(t):
    phases = [pi*((v*t)%1) for v in VS]
    g = fsum(log(2*sin(x)**2) for x in phases)
    slope = fsum(2*pi*v/tan(x) for v,x in zip(VS,phases))
    curvature = fsum(2*pi*pi*v*v/sin(x)**2 for v,x in zip(VS,phases))
    return g,slope,curvature


def recenter(t):
    lo = max(F(floor(v*t),v) for v in VS)
    hi = min(F(floor(v*t)+1,v) for v in VS)
    x = float(t)
    g,s,k = wave(x)
    initial = s,1/sqrt(k)
    for _ in range(3):
        for j in range(21):
            y = x + (s/k)/(2**j)
            if lo < y < hi and wave(y)[0] > g:
                x = y
                g,s,k = wave(x)
                break
        else:
            break
    return (*initial,1/sqrt(k),x)


def main():
    assert min(distances(VS,sum(PICKS)/2)) == F(59,1332) < H
    predictions = [recenter(t) for t in PICKS]
    assert predictions[0][0]<0<predictions[1][0]
    assert predictions[0][1]<predictions[1][1] and predictions[0][2]>predictions[1][2]
    intervals = feasible_intervals(VS,H)
    for label,t,p in zip('AB',PICKS,predictions):
        lo,hi,w,opening,closing = component(VS,H,t)
        assert [(a,b) for a,b in intervals if a<=t<=b] == [(lo,hi)]
        assert (t-lo > hi-t) if label=='A' else (t-lo < hi-t)
        assert w == (F(19,3492) if label=='A' else F(5,1746))
        print(label,t,'gap',min(distances(VS,t)),'slope, original, recentered, final t',p)
        print('interval',lo,hi,'width',w,'left',t-lo,'right',hi-t,'end speeds',opening,closing)


if __name__ == '__main__':
    main()
