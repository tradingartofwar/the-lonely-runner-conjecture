(() => {
  const M=MutingModel, $=id=>document.getElementById(id), NS='http://www.w3.org/2000/svg';
  const cases={
    six:{s:[1,3,4,6,18,24],muted:[1,6],startActive:true,t:[3,7],muteTime:[6,7],note:'Start at 3/7: four opponents are exactly 2/7 away. Double the time. Only speeds 1 and 6 are now closer than 3/7. Muting them raises the full-period peak to 3/7.'},
    nine:{s:[1,3,4,6,10,15,18,24,25],muted:[1,6,15],startActive:true,t:[3,7],muteTime:[6,7],note:'Start at 3/7: six opponents are exactly 2/7 away. Double the time to see speeds 1, 6 and 15 take their place near zero. Mute those three to expose the new peak at 6/7.'},
    exchange:{s:[1,3,4,6,10,13,18,24,25],muted:[1,6,13],startActive:true,t:[8,23],muteTime:[6,7],note:'Every pair mute preserves the peak of 2/7. Mute 1, 6 and 13 to reach 3/7 at time 6/7.'},
    triple:{s:[1,2,4,5,7,8],muted:[1,2,4],t:[1,13],note:'In this race every single and every pair mute keeps the full-period peak at 1/3. Mute speeds 1, 2 and 4 together, then inspect 1/13.'},
    pair:{s:[1,3,8,10],muted:[1,10],t:[2,11],note:'Speeds 1 and 10 flank zero at 2/11. Either one alone keeps the peak at 4/11. Mute both to see the opening between speeds 3 and 8.'},
    tight:{s:[1,4,5,6,7,11,13],muted:[],t:[1,8],note:'The original best clearance is exactly 1/8. Each single mute exposes more room somewhere in the period. Try speed 4, then inspect the revised peak.'},
    sixteen:{s:Array.from({length:15},(_,i)=>i+1),muted:[],t:[1,16],note:'With all runners active, zero qualifies at eight isolated instants. Each diamond on the original strip is a valid time, including exact equality.'}
  };
  const color={orig:'#6747a0',rev:'#096958',thr:'#9b5412',muted:'#7e8883',eye:'#192b35',grid:'#dae3dd'};
  let c,mutes,times,base,revised,active,threshold,t;
  function svg(tag,attrs,parent,txt) {
    const n=document.createElementNS(NS,tag);
    for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);
    if(txt!==undefined)n.textContent=txt;
    parent.append(n);return n;
  }
  const fmt=x=>x===null?'—':M.label(x);
  function load(key, selectedTime, selectedMutes) {
    c=cases[key];threshold=M.frac(1,c.s.length+1);times=M.events(c.s);
    base=M.analyze(c.s,times,threshold);mutes=new Set(selectedMutes ?? (c.startActive?[]:c.muted));t=selectedTime ?? c.t;
    $('race').value=key;
    $('teams').hidden=key!=='nine' && key!=='exchange';
    if (!$('teams').hidden) {
      $('swap').textContent=key==='nine'?'Replace 15 with 13':'Replace 13 with 15';
      $('teamReason').textContent=key==='nine'
        ? 'With speed 15, each of these teams covers the whole period: (1, 3, 4), (6, 18, 24) and (10, 15, 25).'
        : 'At 8/23, speeds 3, 6 and 18 need different teams. At 5/14, speed 25 must take the same team as 18. At 7/16, both 18 and 25 must cover different teams.';
    }
    $('reading').textContent=c.note;$('timeError').textContent='';update();
  }
  function update() {
    active=c.s.filter(v=>!mutes.has(v));revised=M.analyze(active,times,threshold);
    $('originalPeak').textContent=fmt(base.best);$('revisedPeak').textContent=fmt(revised.best);$('threshold').textContent=fmt(threshold);
    const ctr=$('runners');ctr.replaceChildren();
    for(const v of c.s){
      const muted=mutes.has(v),b=document.createElement('button');
      b.className='runner '+(muted?'muted':'active');b.setAttribute('aria-pressed',String(muted));b.setAttribute('aria-label','Mute speed '+v);
      b.innerHTML='<i class="dot '+(muted?'off':'on')+'"></i><b>'+v+'</b><span class="state">'+(muted?'Muted':'Active')+'</span>';
      b.onclick=()=>{toggle(v);$('runners').children[c.s.indexOf(v)].focus({preventScroll:true});};ctr.append(b);
    }
    $('example').hidden=!c.muted.length;$('reset').disabled=mutes.size===0;
    inspect(t);
  }
  function toggle(v){if(mutes.has(v))mutes.delete(v);else mutes.add(v);update();}
  function inspect(time){
    t=time;$('selectedTime').textContent=fmt(t);$('exactTime').value=fmt(t);$('timeError').textContent='';
    $('hereOld').textContent=fmt(M.clearance(c.s,t));$('hereNew').textContent=fmt(M.clearance(active,t));
    if (!$('teams').hidden) {
      $('closeSpeeds').textContent=c.s.filter(v=>M.compare(M.distance(v,t),base.best)<=0).join(', ');
      for (const button of $('witnessTimes').children) {
        button.setAttribute('aria-pressed', String(button.textContent===fmt(t)));
      }
    }
    const peaks=$('peaks');peaks.replaceChildren();
    if(!revised.best)peaks.textContent='Restore an opponent to measure clearance.';
    for(const p of revised.peaks){
      const b=document.createElement('button');b.textContent=fmt(p);b.className=M.compare(p,t)===0?'sel':'';
      b.setAttribute('aria-pressed',String(M.compare(p,t)===0));
      b.onclick=()=>{inspect(p);Array.from($('peaks').children).find(e=>e.textContent===fmt(p))?.focus({preventScroll:true});};peaks.append(b);
    }
    const rows=$('positions');rows.replaceChildren();
    for(const v of [0,...c.s]){
      const tr=document.createElement('tr'),role=v===0?'Observer':mutes.has(v)?'Muted':'Active';
      for(const item of [v,role,fmt(M.phase(v,t)),fmt(M.distance(v,t))]){
        const td=document.createElement('td');td.textContent=item;tr.append(td);
      }
      const dot=document.createElement('i');dot.className='dot '+(v===0?'eye':mutes.has(v)?'off':'on');tr.children[1].prepend(dot);rows.append(tr);
    }
    chart();track();
  }
  function chart(){
    const g=$('chart');g.replaceChildren();
    const W=Math.max(280,Math.round(g.getBoundingClientRect().width)||650),H=270,L=57,R=10,Y=17,B=179;
    g.setAttribute('viewBox','0 0 '+W+' '+H);
    const x=p=>L+(W-L-R)*M.value(p), y=p=>B-2*M.value(p)*(B-Y);
    const line=(x1,y1,x2,y2,attrs)=>svg('line',{x1,y1,x2,y2,...attrs},g);
    for(const p of [[0,1],[1,8],[1,4],[3,8],[1,2]]){
      line(L,y(p),W-R,y(p),{stroke:color.grid});
      svg('text',{x:L-8,y:y(p)+4,'text-anchor':'end'},g,fmt(p));
    }
    for(const p of [[0,1],[1,4],[1,2],[3,4],[1,1]]){
      line(x(p),Y,x(p),B,{stroke:color.grid,'stroke-dasharray':'2 4'});
      svg('text',{x:x(p),y:B+18,'text-anchor':'middle'},g,fmt(p));
    }
    function curve(result,ink,width,dash){
      if(!result.best)return;
      const points=result.ys.map((v,i)=>x(times[i]).toFixed(2)+','+y(v).toFixed(2)).join(' ');
      svg('polyline',{points,fill:'none',stroke:ink,'stroke-width':width,'stroke-linejoin':'round','stroke-dasharray':dash},g);
    }
    line(L,y(threshold),W-R,y(threshold),{stroke:color.thr,'stroke-width':1.6,'stroke-dasharray':'2 4'});
    curve(revised,color.rev,3,'none');curve(base,color.orig,1.8,'6 4');
    line(x(t),Y,x(t),B,{stroke:'#273b37','stroke-width':1,'stroke-dasharray':'3 3'});
    svg('circle',{cx:x(t),cy:y(M.clearance(c.s,t)),r:5.5,fill:'white',stroke:color.orig,'stroke-width':2},g);
    if(revised.best){
      for(const p of revised.peaks){
        svg('circle',{cx:x(p),cy:y(revised.best),r:4,fill:'white',stroke:color.rev,'stroke-width':2},g);
      }
      svg('circle',{cx:x(t),cy:y(M.clearance(active,t)),r:3.5,fill:color.rev},g);
    }
    function strip(result,row,ink,name){
      svg('text',{x:0,y:row+4},g,name);line(L,row,W-R,row,{stroke:color.grid,'stroke-width':2});
      for(const [a,b] of result.windows){
        const xx=x(a);
        if(M.compare(a,b)===0)svg('path',{d:'M'+xx+' '+(row-5)+'l5 5 -5 5 -5 -5z',fill:ink},g);
        else line(xx,row,x(b),row,{stroke:ink,'stroke-width':5,'stroke-linecap':'round'});
      }
    }
    strip(base,219,color.orig,'Original');strip(revised,242,color.rev,'Revised');
    // All chart taps choose a rational event; a nearby peak or singleton wins over an ordinary knot.
    g.onclick=e=>{
      const pt=g.createSVGPoint();pt.x=e.clientX;pt.y=e.clientY;
      const loc=pt.matrixTransform(g.getScreenCTM().inverse());
      let candidates=times;
      if(loc.y<202&&revised.best&&Math.abs(loc.y-y(revised.best))<14){
        const p=revised.peaks.find(p=>Math.abs(x(p)-loc.x)<11);if(p){inspect(p);return;}
      }
      if(loc.y>=202){const set=loc.y<231?base:revised;const ends=set.windows.flat();if(ends.length)candidates=ends;}
      const nearest=candidates.reduce((a,b)=>Math.abs(x(a)-loc.x)<=Math.abs(x(b)-loc.x)?a:b);
      inspect(nearest);
    };
  }
  function track(){
    const g=$('track');g.replaceChildren();const cx=160,cy=159,r=105;
    svg('circle',{cx,cy,r,fill:'#f7faf7',stroke:'#a8bbb0','stroke-width':2},g);
    for(let k=0;k<24;k++){
      const z=2*Math.PI*k/24-Math.PI/2;
      svg('line',{x1:cx+r*Math.cos(z),y1:cy+r*Math.sin(z),x2:cx+(r+(k%6===0?8:3))*Math.cos(z),y2:cy+(r+(k%6===0?8:3))*Math.sin(z),stroke:'#8fa499'},g);
    }
    for(const [lab,xx,yy] of [['0',cx,25],['¼',294,cy+5],['½',cx,295],['¾',26,cy+5]]){
      svg('text',{x:xx,y:yy,'text-anchor':'middle',fill:'#50655d','font-size':14},g,lab);
    }
    const groups=new Map();
    for(const v of [0,...c.s]){
      const pos=M.phase(v,t),key=fmt(pos);
      if(!groups.has(key))groups.set(key,{pos,vs:[]});groups.get(key).vs.push(v);
    }
    for(const {pos,vs} of groups.values()){
      const a=2*Math.PI*M.value(pos)-Math.PI/2,dx=Math.cos(a),dy=Math.sin(a),ax=cx+r*dx,ay=cy+r*dy;
      for(let i=0;i<vs.length;i++){
        const v=vs[i],col=i%4,row=Math.floor(i/4),count=Math.min(4,vs.length-row*4);
        const along=(col-(count-1)/2)*22,inset=vs.length===1?0:18+row*22;
        const xx=ax-inset*dx-along*dy,yy=ay-inset*dy+along*dx;
        if(vs.length>1)svg('line',{x1:ax,y1:ay,x2:xx,y2:yy,stroke:'#84958c','stroke-width':1},g);
        const group=svg('g',v===0?{}:{class:'trackHandle',role:'button',tabindex:0,'aria-label':'Mute speed '+v,'aria-pressed':mutes.has(v)},g);
        svg('title',{},group,(v===0?'Observer':'Speed '+v+(mutes.has(v)?' (muted)':''))+' · position '+fmt(pos));
        svg('circle',{cx:xx,cy:yy,r:14,fill:'transparent'},group);
        svg('circle',{cx:xx,cy:yy,r:10,fill:v===0?color.eye:mutes.has(v)?color.muted:color.rev,stroke:'white','stroke-width':1.5},group);
        svg('text',{x:xx,y:yy+3.8,'text-anchor':'middle',fill:'white','font-size':11,'font-weight':650,'pointer-events':'none'},group,String(v));
        if(v){group.onclick=()=>toggle(v);group.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();toggle(v);$('runners').children[c.s.indexOf(v)].focus({preventScroll:true});}};}
      }
    }
  }
  for (const button of $('witnessTimes').children) {
    const [n,d]=button.textContent.split('/').map(Number);
    button.onclick=()=>inspect(M.frac(n,d));
  }
  $('swap').onclick=()=>{
    const [oldSpeed,newSpeed]=c===cases.nine?[15,13]:[13,15];
    const selectedMutes=Array.from(mutes, v=>v===oldSpeed?newSpeed:v);
    load(oldSpeed===15?'exchange':'nine',t,selectedMutes);
  };
  $('race').onchange=e=>load(e.target.value);$('reset').onclick=()=>{mutes.clear();update();};
  $('example').onclick=()=>{mutes=new Set(c.muted);t=c.muteTime||c.t;update();};
  $('doubleTime').onclick=()=>inspect(M.frac(2*t[0]%t[1],t[1]));
  $('timeform').onsubmit=e=>{
    e.preventDefault();const raw=$('exactTime').value.trim(),m=/^(\d{1,6})(?:\/(\d{1,6}))?$/.exec(raw);
    if(!m||Number(m[2]||1)===0||Number(m[1])>Number(m[2]||1)){$('timeError').textContent='Enter a fraction from 0 to 1, such as 2/11.';return;}
    inspect(M.frac(Number(m[1]),Number(m[2]||1)));
  };
  const key=new URLSearchParams(location.search).get('race');
  const initial=Object.hasOwn(cases,key)?key:'triple';
  $('race').value=initial;load(initial);new ResizeObserver(()=>chart()).observe($('chartbox'));
})();
