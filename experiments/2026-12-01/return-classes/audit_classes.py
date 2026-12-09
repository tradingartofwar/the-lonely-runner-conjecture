"""Verify each tail class at a representative clock after its certified cutoff.

Intersect closed time intervals at the predicted peak. A nonempty union of
singletons certifies the global maximum: any higher clearance would supply
a positive-width interval by continuity. Python integers avoid overflow.
"""
from collections import Counter
from fractions import Fraction as Q
from geometry import HERE,feasible_intervals,order,read,write


def clip(l,r,v,h,d):
    # Endpoints are unreduced integer fractions in normalized time t/q.
    ln,ld = l
    rn,rd = r
    first = -((ld*(d-h)-v*ln*d)//(ld*d))
    last = (v*rn*d-h*rd)//(rd*d)
    den = v*d
    for j in range(first,last+1):
        lo,hi = j*d+h,(j+1)*d-h
        left = (lo,den) if lo*ld>ln*den else l
        right = (hi,den) if hi*rd<rn*den else r
        yield left,right


def verify_height(core,u,v,q,sign,height):
    h,d = height.as_integer_ratio()
    witness = None
    for a,b in feasible_intervals(core,height):
        an,ad = a.as_integer_ratio()
        bn,bd = b.as_integer_ratio()
        for k in range(q):
            l,r = (k*ad+an,q*ad),(k*bd+bn,q*bd)
            for z,w in clip(l,r,q*u+1,h,d):
                for x,y in clip(z,w,q*v+sign,h,d):
                    assert x[0]*y[1]==y[0]*x[1],(core,q,height,'open interval')
                    t = q*Q(*x)
                    if witness is None or t<witness:
                        witness = t
    assert witness is not None,(core,u,v,q,sign,height,'empty')
    return witness


def height_on_line(h,line,q):
    if line=='exact':
        return h
    a,b = map(Q,line.split())
    return h-1/(a*q+b)


def main():
    cases = {r['case']:r for r in read(HERE/'cases.csv')}
    rows = []
    for cl in read(HERE/'classes.csv'):
        case = cases[cl['case']]
        core = tuple(map(int,case['core'].split()))
        u,v = int(case['u']),int(case['v'])
        period,r = int(cl['period']),int(cl['residue'])
        start = int(cl['valid_from'])
        q = start+(r-start)%period
        heights = []
        row = dict(case=cl['case'],residue=r,q=q)
        for s,k in ((1,'plus'),(-1,'minus')):
            height = height_on_line(Q(case['H']),cl[k+'_line'],q)
            # The recorded leading line need only dominate within its own sign
            # for this value to equal the peak, so certify each side separately.
            t = verify_height(core,u,v,q,s,height)
            heights.append(height)
            row[k+'_peak'],row[k+'_first'] = height,t
        assert order(*heights)==cl['winner']
        rows.append(row)
    write(HERE/'class-audit.csv',rows)
    print(len(rows),'class representatives passed both full-period certificates')


if __name__=='__main__':
    main()
