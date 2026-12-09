"""Independent relay-speed-cap-v1 replay, Python 3.10+ with assertions enabled."""
import csv
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from replay import HERE, clocks, read_tsv, formatted, clearance
from retry import evaluate, grid
from larger_replay import SCI, prior, handoffs, scores, independent_gram, energy
from window_replay import component

PANEL = HERE/'speed-cap-panel.tsv'


def key(text):
    return int(sha256(text.encode()).hexdigest(),16)


def core_draw(n,q,f,k):
    prefix = f'relay-speed-cap-v1/core/{q}/{f}/{k}/'
    pool = sorted((v for v in range(1,12*q+1) if v%q),key=lambda v:(key(prefix+str(v)),v))
    used = set()
    main,rest = [],[]
    for v in pool:
        if v%q in used:
            rest.append(v)
        else:
            main.append(v)
            used.update([v%q,(-v)%q])
    assert used == set(range(1,q))
    return tuple(sorted(main+rest[:n-2-len(main)]))


def additions(core,q,f,k,band):
    cap = 12*q*10**(band-1)
    lo = max(cap//2,core[-1])+1
    length = cap-lo+1
    if length<=0:
        return
    seed = f'relay-speed-cap-v1/added/{q}/{f}/{k}/{band}/'
    position = key(seed+'offset')%length
    stride = max(1,key(seed+'stride')%length)
    while gcd(stride,length)>1:
        stride += 1
    for j in range(length):
        yield j,lo+position
        position = (position+stride)%length


def family(n,q,f,k,core,excluded):
    if gcd(*core)>1 or handoffs(core,n):
        return
    # C4 is necessarily above the core sum. In that range the shifted
    # polynomial supports are disjoint, so all such lifts have the same Gram.
    total = sum(core)
    assert total < 6000*q
    large = scores(core+(total+1,),n)
    if isinstance(large,str):
        return
    result = []
    for band in range(1,5):
        for j,v in additions(core,q,f,k,band):
            vs = core+(v,)
            if v%q==0 or vs in excluded or handoffs(vs,n):
                continue
            cover = [next((w for w in vs if w%d==0),None) for d in range(2,n+1)]
            if None in cover:
                continue
            tests = large if v>total else scores(vs,n)
            if isinstance(tests,str):
                continue
            result.append((j,vs,cover,tests))
            break
        else:
            return
    return result


def verify():
    assert sha256(PANEL.read_bytes()).hexdigest()=='5767cd7cc160f7189a85d397cef76b2fbe2df98a3d91ba1c623cd585cbc11091'
    assert sha256((SCI/'check_frequency_interference.py').read_bytes()).hexdigest()=='b7aa9753eacafd3f38883cdbf2c283fd356570cc1e9058407c709da90489823e'
    old = prior() | {c.speeds for c in clocks(HERE/'larger-panel.tsv')}
    data = list(zip(clocks(PANEL),read_tsv(PANEL),strict=True))
    assert len(data)==32
    stream = iter(data)
    cores = set()
    for n,q in ((9,13),(12,17)):
        for f in range(1,5):
            group = [next(stream) for _ in range(4)]
            name = f'{q}-M{f}'
            for k in range(int(group[0][1]['core_draw'])+1):
                core = core_draw(n,q,f,k)
                if core in cores:
                    continue
                found = family(n,q,f,k,core,old)
                if found:
                    break
            else:
                raise AssertionError(name)
            cores.add(core)
            for b,((c,p),(j,vs,cover,tests)) in enumerate(zip(group,found,strict=True),1):
                cap = 12*q*10**(b-1)
                assert (p['family'],c.case,c.n,c.q,c.speeds)==(name,f'{name}-C{b}',n,q,vs)
                assert tuple(int(p[x]) for x in ('band','speed_cap','fastest','dial_cap',
                       'core_draw','added_draw'))==(b,cap,vs[-1],3*q,k,j)
                assert vs[:-1]==core and cap//2<vs[-1]<=cap and gcd(*vs)==1 and vs not in old
                assert p['cover_2_through_N']==formatted(cover) and not handoffs(vs,n)
                assert all(clearance(vs,F(i,q))==F(1,q) for i in range(1,q))
                assert independent_gram(vs)==energy.data(vs)
                assert scores(vs,n)==tests
                assert tuple(str(x) if x is not None else 'non-PD' for x in tests)==tuple(
                    p[x] for x in ('diagonal_score','best_pair_score_lower','published_matrix_score'))
                old.add(vs)
            print(name,'core draw',k,'added draws',[x[0] for x in found])
    assert len(cores)==8
    return data


def fold(v,d):
    return min(v%d,-v%d)


def units(d):
    return [a for a in range(1,d//2+1) if gcd(a,d)==1]


def shortcut(vs,d):
    zero = [v for v in vs if v%d==0]
    if zero:
        return [],'zero',formatted(zero)
    classes = defaultdict(list)
    for v in vs:
        if gcd(v,d)==1:
            classes[fold(v,d)].append(v)
    missing = set(units(d))-classes.keys()
    if not missing:
        return [],'complete',' '.join(f'{u}={formatted(classes[u])}' for u in sorted(classes))
    return sorted(fold(pow(u,-1,d),d) for u in missing),'missing',formatted(sorted(missing))


def search(c):
    n,vs = c.n,c.speeds
    for d in range(n+1,2*n):
        possible,_,_ = shortcut(vs,d)
        if possible:
            return F(possible[0],d),'below'
    for d in range(2*n,3*c.q+1):
        for a in units(d):
            if all(n*fold(a*v,d)>=d for v in vs):
                return F(a,d),'at' if d==2*n else 'above'
    return None,'miss'


def direct(c):
    # Independent exact Fraction checks, including unvisited short dials.
    allowed = defaultdict(list)
    for t in grid(c.q):
        gap,blockers = evaluate(c,t)
        if not blockers:
            allowed[t.denominator].append(t.numerator)
    for d in range(2,c.n+1):
        assert not allowed[d]
    for d in range(c.n+1,2*c.n):
        assert sorted(allowed[d])==shortcut(c.speeds,d)[0]
    return next((F(min(allowed[d]),d) for d in range(c.n+1,3*c.q+1) if allowed[d]),None)


def obstruction(c,stop):
    for d in range(2,stop):
        possible,kind,explanation = shortcut(c.speeds,d)
        assert not possible and (d>c.n or kind=='zero')
        # Give a concrete blocking speed for each reduced numerator as well.
        explicit = []
        for a in units(d):
            v = next(v for v in c.speeds if c.n*fold(a*v,d)<d)
            explicit.append(f'{a}={v}')
        yield dict(case=c.case,d=d,reason=kind,zero_speeds_or_class_to_speeds=explanation,
                   numerator_to_first_blocker=' '.join(explicit))


def replay(c,p):
    t,category = search(c)
    assert t==direct(c)
    row = dict(case=c.case,family=p['family'],n=c.n,q=c.q,band=p['band'],speed_cap=p['speed_cap'],
               fastest=c.speeds[-1],cutoff=2*c.n,cap=3*c.q,category=category,first=t,
               denominator=None,gap=None,equality=None,nearest_speeds=None,residues=None,
               lower=None,upper=None,opens=None,closes=None)
    if t:
        vs,h = c.speeds,F(1,c.n)
        gap,blockers = evaluate(c,t)
        assert not blockers and gap>=h
        d,a = t.denominator,t.numerator
        lo,hi,w,op,cl = component(vs,h,t)
        assert clearance(vs,lo)==clearance(vs,hi)==h
        assert (gap>h)==(lo<t<hi)
        row.update(denominator=d,gap=gap,equality=gap==h,
                   nearest_speeds=formatted([v for v in vs if F(fold(v*a,d),d)==gap]),
                   residues=formatted([a*v%d for v in vs]),lower=lo,upper=hi,opens=op,closes=cl)
    return row


def write(name,rows,fields):
    with (HERE/name).open('w',newline='') as out:
        writer = csv.DictWriter(out,fields,delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def main():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    panel = verify()
    old = read_tsv(HERE/'larger-results.tsv')
    for c,r in zip(clocks(HERE/'larger-panel.tsv'),old,strict=True):
        assert search(c)==(F(r['first']),'below') and direct(c)==F(r['first'])
    rows,failures = [],[]
    for c,p in panel:
        row = replay(c,p)
        rows.append(row)
        stop = min(row['denominator'] or 2*c.n,2*c.n)
        failures.extend(obstruction(c,stop))
    write('speed-cap-results.tsv',rows,list(rows[0]))
    write('speed-cap-blockers.tsv',failures,['case','d','reason','zero_speeds_or_class_to_speeds',
                                            'numerator_to_first_blocker'])
    for field in ('n','band','family'):
        for key in sorted({r[field] for r in rows}):
            print(key,Counter(r['category'] for r in rows if r[field]==key))
    print('All',Counter(r['category'] for r in rows),'equality',[r['case'] for r in rows if r['equality']])


if __name__=='__main__':
    main()
