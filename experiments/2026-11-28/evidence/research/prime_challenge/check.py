"""Verify sealed predictor via subprocess, integer arithmetic and full physical comparisons."""
from pathlib import Path
import hashlib
import json
from subprocess import run
import sys

here=Path(__file__).resolve().parent
filename=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'checks'/'construct_lifts.py'
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
assert sha(filename)=='ed3f3e48b45d5d263d6061c0ed6fda542da44498c65cbd1d800858ba9d494f1d'
assert sha(filename.with_name('prime_audit.py'))=='adff13ae6902e33a3378bf56be9623bf54183a7b8c9dae4e22a92144a4db0819'
inputs=here/'inputs.json'
assert sha(inputs)=='bd9fc2f2ba2919b518655763bc4c44eda3ef789a76d4712e2b5fd9c661933d85'
records=[]
for row in json.loads(inputs.read_text()):
    replacements={int(k):v for k,v in row['replace'].items()}
    original=[*range(1,18),19]
    v=[replacements.get(k,k) for k in original]
    field=[0,*v]
    assert len(set(field))==19
    assert all((s-k)%37==0 for s,k in zip(v,original))
    result=run([sys.executable,str(filename),json.dumps(v)],capture_output=True,timeout=15,check=True)
    witness={int(r):s for r,s in json.loads(result.stdout).items()}
    assert set(witness)==set(field)
    worst=None
    for r,s in witness.items():
        fields=s.split('/')
        a,b=(int(fields[0]),int(fields[1])) if len(fields)==2 else (int(fields[0]),1)
        for w in field:
            if w!=r:
                p=(a*(w-r))%b
                clear=min(p,b-p)
                assert 19*clear>=b,(row['label'],r,w,a,b)
                if worst is None or clear*worst[1]<b*worst[0]:
                    worst=(clear,b,r,w)
    rec={'label':row['label'],'stationary_time':witness[0], 'limiting_pair':worst[2:], 'minimum_fraction':f'{worst[0]}/{worst[1]}','witnesses':witness}
    records.append(rec)
    print(row['label'],rec['stationary_time'],rec['minimum_fraction'],flush=True)
(here/'records.json').write_text(json.dumps(records,indent=1)+'\n')
