"""Independently replay the sealed trial: modular mask intersection on each reference."""
import gzip
import hashlib
import json
import sys
from collections import Counter
from fractions import Fraction
from functools import cache
from pathlib import Path

root = Path(__file__).resolve().parents[1]
trial = root / "prospective"
pinned = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(pinned/"observatory/escape_trial/ordinary_adoption"), str(pinned)]
from verify import compare

@cache
def allowed(g, q):
    return sum(1<<a for a in range(1,q//2+1) if 16*min(a*g%q,-a*g%q)>=q)

def possible(vs,r,q):
    mask=(1<<(q//2+1))-2
    for s in vs:
        if s!=r:
            mask &= allowed((s-r)%q,q)
            if not mask: break
    return mask

def main():
    data = (trial/"inputs.json").read_bytes()
    assert hashlib.sha256(data).hexdigest()=="d54b25ec14d74bdb481800bc97b94ca0220a657af7a5b9b90d32b7b84be38153"
    raw=gzip.decompress((trial/"witnesses.jsonl.gz").read_bytes())
    assert hashlib.sha256(raw).hexdigest()=="0f74bcf8aa3f993b963d97fe75b7642a3276a5f75e31849c511e7ff12c5d7efe"
    expected=[(band["band"],i,w) for band in json.loads(data)["bands"] for i,w in enumerate(band["rows"])]
    records=[json.loads(line) for line in raw.splitlines()]
    assert len(records)==len(expected)
    counts=Counter(); residual=[]
    for row,(band,i,w) in zip(records,expected):
        assert (row["band"],row["row"],row["weights"])==(band,i,w)
        assert len(row["grid"])==16
        vs=[sum(w[j] for j in range(4) if index&(1<<j)) for index in range(16)]
        independent=compare(w)["times"]
        for name,replay in zip(("fixed4","adaptive"),independent):
            item=row["stationary"][name]
            if replay is None:
                assert item is None
            else:
                assert Fraction(replay)==Fraction(item[0],item[1])
                counts[name]+=1
        for r,receipt in zip(vs,row["grid"]):
            qs=[q for q in (17,19,23,29,31) if possible(vs,r,q)]
            if qs:
                counts["small"]+=1
                assert receipt[1]==qs[0]
            else:
                assert (receipt is not None)==bool(possible(vs,r,961))
            if receipt is not None:
                a,q,mag=receipt
                assert min(min((v-r)*a%q,(r-v)*a%q) for v in vs if v!=r)==mag
                assert mag*16>=q
                counts["verified"]+=1
            else:
                collisions=[v for v in vs if v!=r and (v-r)%961==0]
                assert collisions
                # Opened-data diagnostic, outside the scored menu.
                for d in range(2,129):
                    mask=possible(vs,r,d)
                    if mask:
                        a=(mask&-mask).bit_length()-1
                        residual.append(dict(weights=w,ref=r,collision=collisions[0],witness=[a,d]))
                        break
                else: residual.append(dict(weights=w,ref=r,collision=collisions[0],witness=None))
    print(dict(counts),len(residual),sum(x["witness"] is not None for x in residual))
    assert counts==dict(fixed4=3128,adaptive=3129,small=46366,verified=50014)
    assert len(residual)==66
    (Path(__file__).parent/"opened_residuals.json").write_text(json.dumps(residual,indent=2)+"\n")
if __name__=="__main__": main()
