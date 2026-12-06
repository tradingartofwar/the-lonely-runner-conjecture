"""Compare the browser's event model with both rational Python checker methods."""
from itertools import combinations
from pathlib import Path
import json,subprocess
from study import measured,feasible_intervals,F
HERE=Path(__file__).resolve().parent
cases=[]
for speeds in [(1,2,4,5,7,8),(1,3,8,10),(1,3,4,6,18,24),(1,3,4,6,10,15,18,24,25),(1,3,4,6,10,13,18,24,25),(1,4,5,6,7,11,13),tuple(range(1,16))]:
    masks=([speeds,speeds[1:],()] if len(speeds)==15 else
           [s for k in range(len(speeds)+1) for s in combinations(speeds,k)])
    for active in masks:
        cases.append({'speeds':speeds,'active':active})
source="""
const fs=require('fs'),m=require('./viewer/model.js');
const results=JSON.parse(fs.readFileSync(0,'utf8')).map(({speeds,active})=>{
 const r=m.analyze(active,m.events(speeds),[1,speeds.length+1]);
 return [r.best===null?null:m.label(r.best),r.peaks.map(m.label),r.windows.map(w=>w.map(m.label))];
});process.stdout.write(JSON.stringify(results));
"""
results=json.loads(subprocess.run(['node','-e',source],input=json.dumps(cases),text=True,
                                 capture_output=True,cwd=HERE,check=True).stdout)
for c,res in zip(cases,results,strict=True):
    s,active=c['speeds'],c['active']
    if not active:
        assert res==[None,[],[]];continue
    best=measured((0,*s),0,set(s)-set(active))
    windows=feasible_intervals(active,F(1,len(s)+1))
    assert res==[str(best.value),list(map(str,best.times)),[[str(a),str(b)] for a,b in windows]],(c,res)
print(f'{len(cases)} display states agree, including full peak lists and closed threshold windows.')
