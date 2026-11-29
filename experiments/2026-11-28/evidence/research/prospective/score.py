"""Score positive-weight baselines and relative-speed grids. Supply pinned source as argv[1]."""
import collections
import gzip
import hashlib
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from observatory.escape_trial.ordinary_adoption import measure

def physical(delta, a, q):
    residual = min(min(a*v % q, -a*v % q) for v in delta)
    if 16 * residual < q:
        raise ValueError("Issued an unsafe time")
    return [a, q, residual]

def small_grid(delta, work):
    for q in (17,19,23,29,31):
        work['prime_masks'] += 1
        occupied = {min(v % q, -v % q) for v in delta}
        if 0 in occupied:
            continue
        for r in range(1, 1 + q//2):
            if r not in occupied:
                work['prime_certificates_checked'] += 1
                return physical(delta, pow(r,-1,q), q)
    return None

def lift(delta, work):
    for a in range(1,481):
        work['lift_candidates'] += 1
        for v in delta:
            work['lift_distances'] += 1
            if 16*min(a*v % 961,-a*v % 961) < 961:
                break
        else:
            work['lift_certificates_checked'] += 1
            return physical(delta,a,961)
    return None

def encode(obj):
    return (json.dumps(obj,sort_keys=True,separators=(",",":"))+"\n").encode()

def run():
    raw = (HERE/"inputs.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest()==(HERE/"inputs.sha256").read_text().strip()
    inputs = json.loads(raw)
    stats = []
    work = collections.Counter()
    ledger_hash = hashlib.sha256()
    with (HERE/'witnesses.jsonl.gz').open('wb') as fp, gzip.GzipFile(fileobj=fp,mode='wb',mtime=0,filename='') as out:
        for band in inputs['bands']:
            counts = collections.Counter()
            for row,w in enumerate(band['rows']):
                vs = [0]
                for w_i in w:
                    vs += [y+w_i for y in vs]
                assert len(set(vs))==16
                base = {}
                for name,arm in [('fixed4',measure.fixed_final),('adaptive',measure.adaptive_final)]:
                    start = time.perf_counter_ns()
                    t = measure.full_policy(w,arm)
                    base[name] = None if t is None else physical(vs[1:],t.numerator,t.denominator)
                    work[name+'_ns'] += time.perf_counter_ns()-start
                    work[name+'_checked'] += int(t is not None)
                roles = []
                for i,x in enumerate(vs):
                    delta = [v-x for j,v in enumerate(vs) if j!=i]
                    start = time.perf_counter_ns()
                    sw = collections.Counter()
                    witness = small_grid(delta, sw)
                    sw['prime_ns'] += time.perf_counter_ns()-start
                    if witness is None:
                        start = time.perf_counter_ns()
                        witness = lift(delta,sw)
                        sw['lift_ns'] += time.perf_counter_ns()-start
                    for key,val in sw.items():
                        work[key] += val
                        if i==0:
                            for name,b in base.items():
                                if b is None:
                                    work[name+'_fallback_'+key] += val
                    roles.append(witness)
                output = encode(dict(band=band['band'],row=row,weights=w,stationary=base,grid=roles))
                out.write(output)
                ledger_hash.update(output)
                counts['lineups']+=1
                counts['roles']+=16
                counts['full_small']+=all(x is not None and x[1]!=961 for x in roles)
                counts['full_any']+=all(x is not None for x in roles)
                counts['small']+=sum(x is not None and x[1]!=961 for x in roles)
                counts['any']+=sum(x is not None for x in roles)
                for name, t in base.items():
                    counts[name]+=t is not None
                    counts[name+'_small']+=(t is not None or roles[0] is not None and roles[0][1]!=961)
                    counts[name+'_any']+=(t is not None or roles[0] is not None)
            stats.append(dict(band=band['band'],counts=dict(counts)))
    totals = collections.Counter()
    for b in stats:
        totals.update(b['counts'])
    out = dict(by_band=stats,total=dict(totals),work=dict(work),witness_jsonl_sha256=ledger_hash.hexdigest())
    (HERE/'summary.json').write_bytes(encode(out))
    print(json.dumps(out,indent=2))
if __name__=='__main__': run()
