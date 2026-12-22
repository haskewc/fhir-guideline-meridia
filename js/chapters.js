/* Every chapter except the journey itself (js/journey.js, which also defines K, T, esc, G and the token drawings). */
{
const $=i=>document.getElementById(i);
const {K,T,esc,PAL,paint}=window.journey;
const BL='#185FA5',AM='#8A6D00',RED='#A32D2D';
const small=matchMedia('(max-width:820px)'),still=matchMedia('(prefers-reduced-motion: reduce)');
const mono=`style="font-family:'IBM Plex Mono',monospace"`;
const sheet=(s,c=AM,f='#FBF3D3')=>`<path d="M-17 -21H17V21H-17Z" fill="${f}" stroke="${c}" stroke-width="2"/>${s}`;
K.hl7=sheet([-12,-4,4,12].map((y,i)=>`<path d="M-12 ${y}h${[6,5,8,4][i]}m4 0h${[5,9,4,8][i]}" stroke="${AM}" stroke-width="2.4"/><path d="M10 ${y-3}v6" stroke="${AM}" stroke-width="1.6"/>`).join(''));
K.csv=sheet(`<text y="-2" font-size="10" text-anchor="middle" font-weight="600" fill="${AM}" ${mono}>a,b</text><text y="12" font-size="10" text-anchor="middle" font-weight="600" fill="${AM}" ${mono}>1,2</text>`);
K.bad=sheet(`<text y="7" font-size="18" text-anchor="middle" font-weight="700" fill="${RED}" ${mono}>?</text>`,RED,'#FCEFEF');
K.qn=`<path d="M-16 -16H16V16H-16Z" fill="#FBF3D3" stroke="${AM}" stroke-width="2.2"/><text y="8" font-size="21" text-anchor="middle" font-weight="700" fill="${AM}">?</text>`;

/* ---------- the problem: one link per pair, or one shared layer ---------- */
{const N=['Lomaru clinic','Provincial hospital','Laboratory','Vaccine stock','Pharmacy','Reporting','Health insurance'];let n=4,hub=false;
 const draw=()=>{const p=small.matches,W=p?400:760,H=p?400:400,cx=W/2,cy=H/2,rx=p?130:285,ry=158,bw=p?106:168,bh=46;
  const P=N.slice(0,n).map((_,i)=>{const a=-Math.PI/2+i*2*Math.PI/n;return[cx+rx*Math.cos(a),cy+ry*Math.sin(a)]});let h='';
  if(hub)P.forEach(q=>h+=`<path d="M${q[0]} ${q[1]}L${cx} ${cy}" stroke="${BL}" stroke-width="3"/>`);
  else P.forEach((q,i)=>P.slice(i+1).forEach(r=>h+=`<path d="M${q[0]} ${q[1]}L${r[0]} ${r[1]}" stroke="${AM}" stroke-width="2.2"/>`));
  P.forEach((q,i)=>h+=`<rect x="${q[0]-bw/2}" y="${q[1]-bh/2}" width="${bw}" height="${bh}" rx="9" fill="${PAL.pos[0]}" stroke="${PAL.pos[1]}" stroke-width="1.6"/>`+T(q[0],q[1]+5.5,p?N[i].replace('Provincial h','H').replace('Health i','I'):N[i],p?13:16,PAL.pos[2]));
  if(hub)h+=`<rect x="${cx-82}" y="${cy-31}" width="164" height="62" rx="9" fill="${PAL.iol[0]}" stroke="${PAL.iol[1]}" stroke-width="2.6"/>`+T(cx,cy-4,'Interoperability',16,PAL.iol[2])+T(cx,cy+16,'layer',16,PAL.iol[2]);
  const l=hub?n:n*(n-1)/2;$('net').innerHTML=`<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${n} systems joined by ${l} links">${h}</svg>`;
  $('netn').innerHTML=`<b>${n} systems, ${l} links.</b> ${hub?'Each new system adds one link, but only if it follows the shared standard.':`The next system would add ${n} more, each built and maintained separately.`}`;
  $('netadd').disabled=n==N.length;$('netrem').disabled=n==3;document.querySelectorAll('[data-hub]').forEach(b=>b.setAttribute('aria-pressed',(b.dataset.hub=='1')==hub))};
 $('netadd').onclick=()=>{n++;draw()};$('netrem').onclick=()=>{n--;draw()};document.querySelectorAll('[data-hub]').forEach(b=>b.onclick=()=>{hub=b.dataset.hub=='1';draw()});small.addEventListener('change',draw);draw()}

/* ---------- decision 1: invent or reuse ---------- */
{const L=[['Finding the right patient','Matching rules and messages of its own','IHE PDQm and PIXm'],['Facility and health worker lookups','A lookup service of its own','IHE mCSD'],['Finding who holds a record','A pointer format of its own','IHE MHD'],['A vaccine record','A data model of its own','WHO SMART Guidelines for immunization'],['A patient summary','A summary format of its own','International Patient Summary'],['Checking each record','Checking software of its own','The standard FHIR validator'],['The national vaccine list',0,0],['Health ID, facility and worker numbers',0,0],['Which fields are compulsory',0,0]];let re=false;
 const draw=()=>{$('reuse').innerHTML=L.map(([t,a,b])=>{const r=re&&b;return `<div class="tile ${r?'ok':''}"><b>${t}</b>${a?(re?b:a):'Only Onesa can decide this'}<span>${r?'Adapt':'Build'}</span></div>`}).join('');
  $('reusen').innerHTML=re?'<b>Three things left to build.</b> Onesa spends its effort on what is truly its own. It narrows the international guides to fit, and adds extensions only as a last resort.':'<b>Nine things to build.</b> Onesa also has to maintain them all, and no product on the market will support them.';
  document.querySelectorAll('[data-re]').forEach(b=>b.setAttribute('aria-pressed',(b.dataset.re=='1')==re))};
 document.querySelectorAll('[data-re]').forEach(b=>b.onclick=()=>{re=b.dataset.re=='1';draw()});draw()}

/* ---------- decision 2: links back into the journey ---------- */
document.querySelectorAll('[data-open]').forEach(b=>b.onclick=()=>{const [a,i,o]=b.dataset.open.split(',');window.journey.open(a,+i,o=='off')});

/* ---------- decision 3: who writes the rules ---------- */
{const D={s:[['Before go-live',"Lomaru's supplier writes the rules and builds the adapter. It must pass the national conformance test before it connects."],['An upgrade changes PENTA1 to PV1','The supplier planned the change, so it updates the rule and repeats the test first. Records keep flowing.'],['When a tenth supplier joins','It does its own work against the same published guide. The national team is not a bottleneck.'],['What can go wrong','Small suppliers may lack FHIR skills, and a mandate without support is often ignored for years.']],
  c:[['Before go-live',"The national team writes the rules for Lomaru's system. The supplier changes very little, so results come sooner."],['An upgrade changes PENTA1 to PV1','Nobody told the national team. The new code has no rule, so records are held until someone notices and adds one.'],['When a tenth supplier joins','It waits its turn. The national team now maintains ten sets of rules.'],['What can go wrong','The temporary layer becomes permanent, and one team becomes a single point of failure.']]};let w='s';
 const draw=()=>{$('who').innerHTML=D[w].map(([h,t],i)=>`<div class="step ${i==1&&w=='c'||i==3?'rd':''}"><b>${h}</b>${t}</div>`).join('');document.querySelectorAll('[data-who]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.who==w))};
 document.querySelectorAll('[data-who]').forEach(b=>b.onclick=()=>{w=b.dataset.who;draw()});draw()}

/* ---------- decision 4: adapter, facade, mediator ---------- */
{const reg=['Registries and','Terminology Service'],nat={d:[330,10,300,330],p:[6,206,388,272],t:'National DPI-H layer'};
 const pair=(x,xs,right)=>({H:{d:350,p:488},frames:[{d:[10,10,300,330],p:[6,8,388,176],t:'Lomaru',dash:1,s:xs},nat],
  boxes:{cs:{d:[24,96,122,150],p:[20,62,164,110],k:'pos',t:['Clinic','system']},x:{d:[176,96,122,150],p:[216,62,164,110],k:'trans',t:[x]},io:{d:[344,60,126,150],p:[20,244,164,120],k:'iol',t:['Interoperability','layer']},st:{d:[502,60,116,150],p:[216,244,164,120],k:right[0],t:right[1]},rg:{d:[344,262,274,58],p:[20,398,360,58],k:'reg',t:reg}},
  lines:{d:['M146 190H176','M298 190H344','M470 160H502','M407 210V262'],p:['M184 130H216','M298 172V196H102V244','M184 320H216','M102 364V398']}});
 const M={
 a:{n:'Adapter',N:5,g:()=>pair('Adapter',"supplier's responsibility",['lhr',['Lifelong','Health Record']]),
  tok:[['row',['cs','cs','cs','cs','cs']],['row',['cs','x',null,null,null]],['fhir',[null,null,'io','io','st']]],hl:{cs:[0],x:[1],io:[2],rg:[3],st:[4]},
  p:[['am',"Saved in the clinic's own format",'The clinic system works exactly as before.'],['tr','Translated at Lomaru','The adapter is part of the supplier\'s product. It applies the written rules within seconds.'],['bl','Sent as FHIR','Only FHIR leaves the building.'],['gr','Checked by code','Facility, health worker, patient and vaccine.'],['pu','Stored','This is the route in the journey above.']]},
 f:{n:'Facade',N:6,g:()=>pair('Facade','kept until its system is replaced',['reg',['Record','locator']]),
  tok:[['row',['cs','cs','cs','cs','cs','cs']],['qf',['io','st','x',null,null,null]],['qn',[null,null,null,'cs+',null,null]],['row',[null,null,null,null,'x',null]],['fhir',[null,null,null,null,null,'io']]],hl:{io:[0,5],st:[1],x:[2,4],cs:[3]},
  p:[['bl','A question arrives in FHIR','The hospital asks which vaccines Somsak has had.'],['gr','The holder is found','Permission is checked, and the record locator points to Lomaru.'],['tr','The facade receives it','It sits in front of a system that is not due to be replaced.'],['am','It asks in the old system\'s language','The clinic system never sees FHIR.'],['tr','The answer is translated','Row by row, with the same kind of rules as an adapter.'],['bl','FHIR goes back','Nothing was copied. Every question reaches the old system, so this suits low volumes only.']]},
 m:{n:'Mediator',N:6,g:()=>({H:{d:350,p:532},frames:[{d:[166,10,464,330],p:[6,124,388,400],t:'National DPI-H layer'}],
   boxes:{s0:{d:[10,18,132,96],p:[6,8,124,100],k:'pos',t:['Lomaru clinic']},s1:{d:[10,128,132,96],p:[138,8,124,100],k:'pos',t:['Laboratory']},s2:{d:[10,238,132,96],p:[270,8,124,100],k:'pos',t:['Pharmacy']},io:{d:[182,52,262,276],p:[18,162,364,228],k:'iol',t:['Interoperability layer']},x:{d:[198,92,230,132],p:[32,196,336,112],k:'trans',t:['Mediator']},rg:{d:[198,248,230,64],p:[32,324,336,54],k:'reg',t:reg},st:{d:[480,92,136,132],p:[18,406,364,106],k:'lhr',t:['Lifelong','Health Record']}},
   lines:{d:['M142 66L198 130','M142 176H198','M142 286L198 200','M428 170H480'],p:['M68 108V124','M200 108V124','M332 108V124','M200 390V406']}}),
  tok:[['row',['s0','x-','x-',null,null,null]],['hl7',['s1','x','x',null,null,null]],['csv',['s2','x+','x+',null,null,null]],['fhir',[null,null,null,'x-','st-','st-']],['fhir',[null,null,null,'x','st','st']],['bad',[null,null,null,'x+','x+',null]],['fhir',[null,null,null,null,null,'st+']]],hl:{s0:[0],s1:[0],s2:[0],x:[1,3,4],rg:[2],st:[4,5]},
  p:[['am','Three systems, three formats','A vaccine as a table row, a test result as an HL7 v2 message, and a dispensed medicine in a flat file.'],['tr','One place translates them all','It is run by the national team, with one set of rules for each format.'],['gr','Codes are checked','Each one is compared with the registries and the Terminology Service.'],['rd','One code has no rule','It is held where staff can see it, and an alert is sent. It must never be guessed.'],['pu','The others are stored','One problem does not hold up the rest.'],['bl','A person adds the missing rule','The held record then goes through. Regular samples are still compared with the source, because a wrong rule fails silently.']]}};
 let k='a',b=0,on=false,left=0,last=0;
 const off={'-':-1,'+':1};
 function build(){const o=M[k],g=o.g(),p=small.matches,v=p?'p':'d',W=p?400:640,H=g.H[v];let h=`<rect width="${W}" height="${H}" fill="#fff"/>`;
  g.frames.forEach(f=>{const [x,y,w,q]=f[v];h+=`<rect x="${x}" y="${y}" width="${w}" height="${q}" rx="12" fill="${f.dash?'#fff':'#EEF5FC'}" stroke="${f.dash?'#888780':BL}" stroke-width="1.6" ${f.dash?'stroke-dasharray="7 5"':''}/>`+T(x+w/2,y+(p?22:28),f.t,17,f.dash?'#444441':'#0C447C')+(f.s?T(x+w/2,y+(p?41:49),f.s,13.5,'#5b6470','text-anchor="middle"'):'')});
  const C={};for(const [id,q] of Object.entries(g.boxes)){const [x,y,w,z]=q[v],c=PAL[q.k];C[id]=[x+w/2,y+z-(id=='rg'?z/2:p?27:32),w];h+=`<rect x="${x}" y="${y}" width="${w}" height="${z}" rx="9" fill="${c[0]}" stroke="${c[1]}" stroke-width="1.6"/>`+(o.hl[id]?`<rect class="hl" data-h="${JSON.stringify(o.hl[id])}" x="${x}" y="${y}" width="${w}" height="${z}" rx="9" fill="none" stroke="${c[1]}" stroke-width="4.5"/>`:'')+q.t.map((t,i)=>T(x+w/2,y+24+i*19,t,15.5,c[2])).join('')}
  h+=g.lines[v].map(d=>`<path d="${d}" fill="none" stroke="#7d8791" stroke-width="2"/>`).join('');
  h+=o.tok.map(([t,ps])=>`<g class="tok" data-p='${JSON.stringify(ps.map(q=>{if(!q)return null;const s=off[q.slice(-1)]||0,c=C[s?q.slice(0,-1):q];return[c[0]+s*Math.min(56,c[2]*.31),c[1]]}))}'><g transform="scale(.92)">${K[t]||K.q}</g></g>`).join('');
  $('mig').className='stage cold';$('mig').innerHTML=`<div class="art dg"><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${o.n}: how a record moves">${h}</svg></div><div class="pan">${o.p.map((q,i)=>`<div class="box ${q[0]}" data-b="${i}"><b>${q[1]}</b>${q[2]}</div>`).join('')}</div>`;
  document.querySelectorAll('[data-mig]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.mig==k));document.querySelectorAll('[data-col]').forEach(x=>x.classList.toggle('sel',x.dataset.col==k));
  pt();$('mig').getBoundingClientRect();$('mig').classList.remove('cold')}
 function pt(){paint($('mig'),b);$('migplay').textContent=on?'Pause':b==M[k].N-1?'Replay':'Play';$('migback').disabled=b==0;$('mignext').disabled=b==M[k].N-1}
 function tick(n){if(!on)return;left-=Math.min(.1,Math.max(0,(n-last)/1000))*window.journey.rate();last=n;if(left<=0){b++;left=4.6;if(b>=M[k].N-1)on=false;pt()}if(on)requestAnimationFrame(tick)}
 function play(){if(b==M[k].N-1){b=0;pt()}on=true;left=4.6;last=performance.now();pt();requestAnimationFrame(tick)}
 function show(x,run){on=false;k=x;b=still.matches?M[k].N-1:0;build();if(run&&!still.matches)play()}
 document.querySelectorAll('[data-mig]').forEach(x=>x.onclick=()=>show(x.dataset.mig,true));
 $('migplay').onclick=()=>{if(on){on=false;pt()}else play()};$('migback').onclick=()=>{on=false;b--;pt()};$('mignext').onclick=()=>{on=false;b++;pt()};
 small.addEventListener('change',build);show('a',false);
 if(!still.matches)new IntersectionObserver((e,io)=>{if(e[0].isIntersecting){io.disconnect();if(!on&&b==0)play()}},{threshold:.5}).observe($('mig'));
 window.__mig=(x,i)=>{on=false;k=x;b=i;build()}}

/* ---------- reference architecture map ---------- */
{const S=[['Register',['poc'],"Only the clinic's own system is used. Nothing national has to be available."],['Translate',['poc','io','ts','lim'],'The adapter is an interoperability component. Its rules come from the Terminology Service and the national information models.'],['Send',['poc','io'],'The record leaves through a standard interface.'],['Check',['io','cr','hf','hw','ts','lim','ac'],'This is the busiest moment. Four shared registries and services answer, and each must be reliable.'],['Store',['io','lhr'],'The Lifelong Health Record is one store, a set of summaries, or records spread across facilities.'],['Identify',['poc','cr'],'The Client Registry tells two children with the same name apart.'],['Permission',['io','hw','ac'],'Access and consent rely on the Health Workforce Registry for the doctor\'s role.'],['Fetch',['io','lhr'],'The same component answers in all three models, by a different route.'],['Treat',['poc','cds','lhr'],'Decision support compares the record with the national vaccine schedule.']];let c=3;
 const draw=()=>{document.querySelectorAll('[data-m]').forEach(e=>e.classList.toggle('lit',S[c][1].includes(e.dataset.m)));$('mapn').innerHTML=`<b>${c+1}. ${S[c][0]}.</b> ${S[c][2]}`;[...$('mapb').children].forEach((x,i)=>x.setAttribute('aria-pressed',i==c))};
 $('mapb').innerHTML=S.map((x,i)=>`<button aria-label="${i+1} ${x[0]}">${i+1}<span> ${x[0]}</span></button>`).join('');[...$('mapb').children].forEach((x,i)=>x.onclick=()=>{c=i;draw()});draw()}
}
