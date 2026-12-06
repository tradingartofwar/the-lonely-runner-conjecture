"""Audit the two-return formula against independent full-period clock peaks."""
from forecast import HERE,Q,feasible_intervals,floor,order,speeds,write
from score import circular_distance,exact_peak

CORE = (1,15,43,50,55)
H = Q(3,7)


def estimate_peak(q,sign):
    inc = Q(1,q)
    ideal = Q(4 if sign==1 else 3,7)
    floor_k = floor(q*ideal-H)
    options = []
    for k in (floor_k,floor_k+1):
        error = (k+H)/q-ideal
        if sign==1 and error>=0:
            dt = -error/(99+inc)
            loss = -50*dt
        elif sign==1:
            dt = -error/(78+inc)
            loss = 55*dt
        elif error>=0:
            dt = error/(78-inc)
            loss = 55*dt
        else:
            dt = -error/(104+inc)
            loss = 55*dt
        options.append((H-loss,(k+H+dt)%q))
    return max(options)


def prove_residue_order():
    # Rigorous outward bounds on 7q times each shortfall, for 0 <= 1/q <= .01.
    end = Q(1,100)
    for j in range(7):
        a,b = (4*j-3)%7,(3*j-3)%7
        p_low = min(55*a/(78+end),50*(7-a)/(99+end))
        p_high = min(Q(55*a,78),Q(50*(7-a),99))
        m_low = min(55*b/(104+end),Q(55*(7-b),78))
        m_high = min(Q(55*b,104),55*(7-b)/(78-end))
        if j in (0,2,4,6):
            assert p_high<m_low
        else:
            assert m_high<p_low


def main():
    prove_residue_order()
    a,b = Q(107,250),Q(118,275)
    assert feasible_intervals(CORE,Q(2,5))==((a,b),(1-b,1-a))
    result = []
    for q in [*range(2,114),702,703]:
        row = dict(q=q,residue=q%7)
        peaks = []
        for sign,key in ((1,'plus'),(-1,'minus')):
            ds = speeds(CORE,49,23,q,sign)
            expected,time = estimate_peak(q,sign)
            at_time = min(circular_distance(v*time/q) for v in ds)
            actual = exact_peak(ds)
            if q>=100:
                assert actual==expected==at_time
            row[key+'_predicted'] = expected
            row[key+'_at_witness'] = at_time
            row[key+'_witness'] = time
            row[key+'_peak'] = actual
            peaks.append(actual)
        row['winner'] = order(*peaks)
        result.append(row)
    write(HERE/'residues.csv',result)
    print('Disagreements:',[(r['q'],k) for r in result for k in ('plus','minus')
          if r[k+'_predicted']!=r[k+'_peak']])
    print('Winner exceptions:',[(r['q'],r['winner']) for r in result
          if r['winner']!=('+' if r['residue'] in (0,2,4,6) else '-')])
    for r in result:
        if r['q'] in (7,31,100,101,702,703):
            print(r['q'],r['plus_peak'],r['minus_peak'],r['winner'])


if __name__=='__main__':
    main()
