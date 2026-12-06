"""Find unanswered two-window cases, then ask the first interrupting runner."""
from fractions import Fraction as Q
from random import Random
from forecast_edges import (core_patterns, decision, edges, pack, positive,
                            predict, start, windows, write)


def revised(base,patterns,s,d,rows):
    speeds = (*base,s)
    bounds,details = {},[]
    for r in rows:
        if r.left==r.right:
            continue
        p = patterns[r.owner]
        laps = dict(zip(speeds,(*p.laps,r.lap)))
        e = edges(base,patterns,s,d,r)
        u,w = e['left_speed'],e['right_speed']
        t = r.left+(e['contact']-d)/u
        margins = {v:min(v*t-k,k+1-v*t) for v,k in laps.items()}
        blocker = min(speeds,key=lambda v:(margins[v],v))
        active = {u,w,blocker}
        bound = min(p.ceiling,min(Q(v*(laps[z]+1)-z*laps[v],v+z)
                                  for v in active for z in active))
        assert d<bound<=e['upper']
        details.append(dict(owner=r.owner,lap=r.lap,old_bound=e['upper'],
                            left_speed=u,right_speed=w,contact_time=t,
                            third=blocker,margin=margins[blocker],new_bound=bound))
        bounds[r.owner] = max(bounds.get(r.owner,d),bound)
    h = min(bounds.values())
    return h,decision(windows(base,patterns,s,h,sorted(bounds))),details


def generate():
    seeds,edits = Random(813405),Random(813406)
    used = set()
    checked_edits = two_rows = 0
    predictions,details = [],[]
    while len(used)<160 and len(predictions)<6:
        base = (1,*sorted(seeds.sample(range(2,201),5)))
        if base[-1]<=160 or base in used:
            continue
        used.add(base)
        patterns = core_patterns(base)
        order = [s for s in range(2,221) if s not in base]
        edits.shuffle(order)
        for s in order:
            checked_edits += 1
            d,rows = start(base,patterns,s)
            if len(positive(rows))!=2:
                continue
            two_rows += 1
            num = len(predictions)+1
            old,_ = predict('stress',num,base,patterns,s,(d,rows))
            if old['edge_call']:
                continue
            h,call,parts = revised(base,patterns,s,d,rows)
            predictions.append(dict(number=num,base=pack(base),addition=s,d=d,
                                    positive=old['positive'],old_trial=old['trial'],
                                    trial=h,call=pack(call),cores_seen=len(used),
                                    additions_seen=checked_edits,two_positive_seen=two_rows))
            details.extend(dict(number=num,**p) for p in parts)
            break
    if predictions:
        write('stress-predictions.csv',predictions)
        write('stress-edges.csv',details)
    print(len(used),'eligible cores,',checked_edits,'additions,',two_rows,
          'two-positive rows,',len(predictions),'abstentions retained')


if __name__=='__main__':
    generate()
