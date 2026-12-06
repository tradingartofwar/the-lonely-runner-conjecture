// Integer operations stay exact for the finite, small-speed presets in this experiment.
const MutingModel = (() => {
  const gcd = (a,b) => b === 0 ? Math.abs(a) : gcd(b,a%b);
  function frac(p,q=1) {
    if (!Number.isSafeInteger(p)||!Number.isSafeInteger(q)||q<=0) throw Error("Invalid rational");
    const g=gcd(p,q); return [p/g,q/g];
  }
  const compare=(a,b)=>a[0]*b[1]-b[0]*a[1];
  const value=a=>a[0]/a[1];
  const label=a=>a[1]===1?String(a[0]):a.join("/");
  function phase(v,t) {return frac(((v*t[0])%t[1]+t[1])%t[1],t[1]);}
  function distance(v,t) {const [p,q]=phase(v,t);return frac(Math.min(p,q-p),q);}
  function clearance(s,t) {
    if(!s.length)return null;
    return s.map(v=>distance(v,t)).reduce((a,b)=>compare(a,b)<=0?a:b);
  }
  function events(s) {
    const items=new Map(),n=s.length+1;
    function add(p,q) {if(p>=0 && p<=q){const a=frac(p,q);items.set(label(a),a);}}
    const dens=new Set();
    for(const v of s) {
      dens.add(2*v);
      for(let k=0;k<=v;k++){add(n*k+1,n*v);add(n*k-1,n*v);}
      for(const u of s) if(u<v){dens.add(v+u);dens.add(v-u);}
    }
    for(const den of dens)for(let p=0;p<=den;p++)add(p,den);
    return Array.from(items.values()).sort(compare);
  }
  function analyze(s,times,threshold) {
    if(!s.length)return {ys:[],best:null,peaks:[],windows:[]};
    const ys=times.map(t=>clearance(s,t));
    const best=ys.reduce((a,b)=>compare(a,b)>=0?a:b);
    const peaks=[],windows=[];
    let start=null;
    for(let i=0;i<times.length;i++){
      if(compare(ys[i],best)===0)peaks.push(times[i]);
      if(compare(ys[i],threshold)>=0){if(start===null)start=i;}
      else if(start!==null){windows.push([times[start],times[i-1]]);start=null;}
    }
    if(start!==null)windows.push([times[start],times.at(-1)]);
    return {ys,best,peaks,windows};
  }
  return {frac,compare,value,label,phase,distance,clearance,events,analyze};
})();
if(typeof module!=="undefined")module.exports=MutingModel;
