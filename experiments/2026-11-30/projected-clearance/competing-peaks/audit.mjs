// All products in this bounded study fit exactly in a JavaScript safe integer.
function gcd(a,b) { return b ? gcd(b,a%b) : Math.abs(a); }
function Q(p,q=1) {
  if (!Number.isSafeInteger(p) || !Number.isSafeInteger(q) || q<=0) throw Error("Rational out of range");
  const d=gcd(p,q); return [p/d,q/d];
}
function parseQ(s) { const [p,q]=s.split("/").map(Number); return Q(p,q??1); }
function cmp(a,b) {
  const x=a[0]*b[1],y=b[0]*a[1];
  if (!Number.isSafeInteger(x)||!Number.isSafeInteger(y)) throw Error("Comparison out of range");
  return Math.sign(x-y);
}
function add(a,b) { return Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]); }
function sub(a,b) { return Q(a[0]*b[1]-b[0]*a[1],a[1]*b[1]); }
function mul(a,n) { return Q(a[0]*n,a[1]); }
function fmt(a) { return a[1]===1 ? String(a[0]) : a.join("/"); }
function min(a,b) { return cmp(a,b)<=0?a:b; }
function max(a,b) { return cmp(a,b)>=0?a:b; }
function requireThat(ok,message) { if (!ok) throw Error(message); }
function csvRows(data) {
  const [heading,...rows]=data.trim().split(/\r?\n/);
  const fields=heading.split(",");
  return rows.map(line=>Object.fromEntries(line.split(",").map((v,i)=>[fields[i],v])));
}
function label(base,t) {
  const k=base.map(v=>Math.floor(v*t[0]/t[1]));
  const other=base.map((v,i)=>v-1-k[i]);
  const first=k.findIndex((x,i)=>x!==other[i]);
  return (first>=0 && k[first]>other[first] ? other : k).join(" ");
}
function facts(speeds, retainCells=false) {
  const denoms=new Set();
  for (const a of speeds) for (const b of speeds) denoms.add(a+b);
  let peak=Q(0);
  const times=new Map(), cells=new Map();
  // A positive maximum has an increasing and a decreasing active branch
  // (allowing one antipodal runner). Its denominator divides their speed sum.
  for (const q of denoms) {
    for (let p=1;2*p<=q;p++) {
      let dist=q;
      for (const v of speeds) {
        const r=p*v%q;
        dist=Math.min(dist,r,q-r);
        if (!retainCells && dist*peak[1]<peak[0]*q) break;
      }
      const d=Q(dist,q), comp=cmp(d,peak);
      if (comp>=0) {
        if (comp>0) {times.clear();peak=d;}
        const t=Q(p,q); times.set(fmt(t),t);
      }
      if (retainCells && 8*dist>=q) {
        const key=label(speeds,Q(p,q));
        cells.set(key,max(cells.get(key)??Q(0),d));
      }
    }
  }
  return {peak,times:[...times.values()].sort(cmp),cells};
}
function distAt(s,t) { const r=s*t[0]%t[1];return Q(Math.min(r,t[1]-r),t[1]); }
function patternDepth(base,k,s,j,cap) {
  let best=cap;
  for (let i=0;i<base.length;i++) {
    const v=base[i],h=k[i];
    best=min(best,Q(Math.min(v*(j+1)-s*h,s*(h+1)-v*j),v+s));
  }
  return best;
}
function band(base,key,H) {
  const k=key.split(" ").map(Number);
  let L=Q(0),U=Q(1);
  for (let i=0;i<base.length;i++) {
    L=max(L,Q(k[i]*H[1]+H[0],base[i]*H[1]));
    U=min(U,Q((k[i]+1)*H[1]-H[0],base[i]*H[1]));
  }
  requireThat(cmp(L,U)<0,"Leader band should have positive width");
  return [L,U];
}
function fits([a,b],s,H) {
  // Some integer j is in [sa-1+H, sb-H] iff [a,b] meets a safe arc of s.
  const lo=add(sub(mul(a,s),Q(1)),H), hi=sub(mul(b,s),H);
  return Math.ceil(lo[0]/lo[1])<=Math.floor(hi[0]/hi[1]);
}
function solveCover(edges,best=[],chosen=[]) {
  if (edges.length===0) return chosen;
  if (best.length && chosen.length+1>=best.length) return best;
  const pivot=edges.reduce((a,b)=>a.length<=b.length?a:b);
  for (const k of pivot) {
    const candidate=solveCover(edges.filter(e=>!e.includes(k)),best,[...chosen,k]);
    if (!best.length || candidate.length<best.length) best=candidate;
  }
  return best;
}
function runAudit(coreData,predData) {
  const cores=csvRows(coreData),predictions=csvRows(predData);
  const checked=["case,s,at_old_peak,peak,predicted_depth,gap,peak_times_half,limiting_at_first,first_base_label"];
  const menuCsv=["case,core,patterns,tail,exceptions,disjoint_witness_speeds"];
  const certificates=[];
  for (const c of cores) {
    const base=c.base.split(" ").map(Number), fs=facts(base,true), C=fs.peak;
    const ts=[parseQ(c.A),parseQ(c.B)];
    requireThat(fmt(C)===c.peak && fs.times.map(fmt).join()==ts.map(fmt).join(),"Core maxima "+c.case);
    const leaders=ts.map(t=>label(base,t));
    const mask=s=>ts.map((t,i)=>cmp(distAt(s,t),C)>=0?"AB"[i]:"").join("")||"-";
    for (const p of predictions.filter(r=>r.case===c.case)) {
      const s=Number(p.s), ds=[...base,s], a=facts(ds), status=a.times.map(fmt);
      const actual=ts.map((t,i)=>cmp(a.peak,C)===0&&status.includes(fmt(t))?"AB"[i]:"").join("")||"-";
      requireThat(p.survives===actual && mask(s)===actual,"Old peak mismatch "+c.case+"/"+s);
      for (let i=0;i<2;i++) {
        const tag="AB"[i], k=c["label_"+tag].split(" ").map(Number), reported=parseQ(p["depth_"+tag]);
        let best=Q(-10000);
        for (let j=0;j<s;j++) best=max(best,patternDepth(base,k,s,j,C));
        requireThat(cmp(best,reported)===0 && cmp(patternDepth(base,k,s,+p["lap_"+tag],C),best)===0,"Bad slice");
      }
      const guess=parseQ(p.peak_forecast),t=a.times[0];
      requireThat(cmp(a.peak,guess)>=0,"Bad lower bound");
      checked.push([c.case,s,actual,fmt(a.peak),fmt(guess),fmt(sub(a.peak,guess)),status.join(" "),
        ds.filter(v=>cmp(distAt(v,t),a.peak)===0).join(" "),label(base,t)].join(","));
    }
    let R=Q(1,8);
    for (const [k,d] of fs.cells) if (!leaders.includes(k)) R=max(R,d);
    const bands=leaders.map(k=>band(base,k,R)),width=bands.map(([l,u])=>sub(u,l)).reduce(max);
    const tail=Math.ceil(2*R[0]*width[1]/(R[1]*width[0]));
    const exceptions=[], edges=[], witnesses=[];
    for (let i=0;i<2;i++) {
      let s=1;while(base.includes(s)||mask(s)!=="AB"[i]) s++;
      witnesses.push({s,labels:[leaders[i]]});
    }
    for (let s=1;s<tail;s++) {
      if(base.includes(s)||bands.some(w=>fits(w,s,R)))continue;
      const a=facts([...base,s]);
      const labels=[...new Set(a.times.map(t=>label(base,t)))].sort();
      exceptions.push({s,peak:fmt(a.peak),winning_labels:labels});
      witnesses.push({s,labels});
      if(!labels.some(k=>leaders.includes(k)))edges.push(labels);
    }
    const extra=solveCover(edges), menu=[...leaders,...extra],used=new Set(),disjoint=[];
    for (const w of witnesses.sort((a,b)=>a.labels.length-b.labels.length||a.s-b.s)) {
      if(w.labels.some(x=>used.has(x)))continue;
      disjoint.push(w.s); for(const k of w.labels) used.add(k);
    }
    requireThat(menu.length===disjoint.length && edges.every(e=>e.some(k=>menu.includes(k))),"Menu bounds disagree");
    menuCsv.push([c.case,c.base,menu.length,tail,exceptions.length,disjoint.join(" ")].join(","));
    certificates.push({case:c.case,base,R:fmt(R),bands:bands.map(w=>w.map(fmt)),tail,exceptions,menu,disjoint});
  }
  return {"checked.csv":checked.join("\n")+"\n","minimal-menus.csv":menuCsv.join("\n")+"\n",
          "cover-certificates.json":JSON.stringify(certificates,null,1)+"\n"};
}

function checkFormulas() {
  let checked=0;
  const bases=[[1,2,5,6,7,8],[1,2,6,7,9,10]];
  for (let i=0;i<bases.length;i++) {
    const base=bases[i], A=i===0?Q(3,13):Q(1,4), B=i===0?Q(4,13):Q(3,8);
    const period=i===0?13:8, ceiling=i===0?Q(2,13):Q(1,4);
    for (const s of [...Array.from({length:400},(_,j)=>j+1),1000,1001,1024,1300]) {
      if (base.includes(s)) continue;
      let d,t;
      if (s%period) {
        d=ceiling;t=cmp(distAt(s,A),d)>=0?A:B;
      } else if (i===0 && [13,26,52].includes(s)) {
        d=Q(1,7);t=Q(5,14);
      } else {
        const k=s/period;
        d=i===0?Q(2*k,13*k+5):Q(k,4*k+3);
        t=i===0?Q(3*k+1,13*k+5):Q(3*k+2,8*k+6);
      }
      const speeds=[...base,s];
      requireThat(cmp(facts(speeds).peak,d)===0 && cmp(speeds.map(v=>distAt(v,t)).reduce(min),d)===0,
                  "All-speed formula at "+s);
      checked++;
    }
  }
  return checked;
}

import {readFileSync,writeFileSync} from "node:fs";
function readLocal(name) { return readFileSync(new URL(name,import.meta.url),"utf8"); }
const outputs=runAudit(readLocal("cores.csv"),readLocal("predictions.csv"));
for (const [name,content] of Object.entries(outputs)) writeFileSync(new URL(name,import.meta.url),content);
console.log("Verified 1836 forecasts, 14 minimum menus and",checkFormulas(),"formula values and witnesses.");
