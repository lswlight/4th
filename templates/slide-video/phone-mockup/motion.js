// 장표 모션 렌더: 움직이는 구간만 30fps 로 찍고, 멈춘 구간은 한 장을 길게 쓴다 → mg/NN.mp4
const {chromium}=require('playwright');const fs=require('fs');const {execFileSync}=require('child_process');
const cues=JSON.parse(fs.readFileSync('cues.json'));const ONLY=(process.env.ONLY||'').split(',').filter(Boolean);
const FPS=30;
const ctl=`window.setT=(t)=>{document.querySelectorAll('.phone').forEach(e=>{e.style.opacity=1});const cl=(x)=>Math.min(1,Math.max(0,x));const out=(p)=>1-Math.pow(1-p,3);
document.querySelectorAll('.a:not(.phone)').forEach(el=>{const e=out(cl((t-+el.dataset.t)/0.55));el.style.opacity=e;
 const base=el.classList.contains('big3')?'':'';el.style.transform='translateY('+((1-e)*36).toFixed(1)+'px)'+(el.classList.contains('tcard')?' rotate(5deg)':'')+(el.classList.contains('cstamp')?' rotate(-10deg)':'');});
document.querySelectorAll('[data-count]').forEach(el=>{const h=el.closest('.a');const e=out(cl((t-+h.dataset.t-0.1)/1.3));el.textContent=Math.round(+el.dataset.count*e).toLocaleString('en-US');});
document.querySelectorAll('.pop,.big3').forEach(el=>{const h=el.closest('.a');const p=cl((t-+h.dataset.t-0.12)/0.45);
 const sc=p<0.65?0.6+p/0.65*0.55:1.15-(p-0.65)/0.35*0.15;el.style.transformOrigin=el.classList.contains('big3')?'left center':'center';
 el.style.transform=(el.classList.contains('big3')?'':'')+'scale('+sc.toFixed(3)+')'+(el.classList.contains('cstamp')?' rotate(-10deg)':'');});};`;
(async()=>{fs.mkdirSync('mg',{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const n of Object.keys(cues)){ if(ONLY.length&&!ONLY.includes(n))continue;
 const {D,cue}=cues[n];let html=fs.readFileSync(`slides/${n}.html`,'utf8');
 html=html.replace(/data-kw="([^"]*)"/g,(m,k)=>`data-t="${cue[k]}"`).replace('</body>',`<script>${ctl}</script></body>`);
 await p.setContent(html,{waitUntil:'load'});
 // 움직이는 구간 모으기
 const starts=[...new Set(Object.values(cue))].sort((a,b)=>a-b);const win=[];
 for(const s of starts){const e=s+1.5;if(win.length&&s<=win[win.length-1][1])win[win.length-1][1]=Math.max(win[win.length-1][1],e);else win.push([s,e]);}
 const times=[0];for(const [s,e] of win){for(let t=Math.max(0,Math.floor(s*FPS)/FPS);t<=Math.min(e,D);t+=1/FPS)times.push(+t.toFixed(4));}
 const ts=[...new Set(times)].filter(t=>t<D).sort((a,b)=>a-b);
 const dir=`mg/${n}`;fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true});let list='';
 for(let k=0;k<ts.length;k++){await p.evaluate(t=>window.setT(t),ts[k]);const f=`${dir}/${String(k).padStart(5,'0')}.png`;
  await p.screenshot({path:f});const dur=(k+1<ts.length?ts[k+1]:D)-ts[k];list+=`file '${String(k).padStart(5,'0')}.png'\nduration ${dur.toFixed(4)}\n`;}
 list+=`file '${String(ts.length-1).padStart(5,'0')}.png'\n`;fs.writeFileSync(`${dir}/list.txt`,list);
 execFileSync('ffmpeg',['-v','error','-y','-f','concat','-safe','0','-i',`${dir}/list.txt`,'-vf',`fps=${FPS},format=yuv420p`,'-c:v','libx264','-preset','medium','-crf','18','-profile:v','high','-t',String(D),`mg/${n}.mp4`]);
 console.log(n,'frames',ts.length,'D',D);}
await b.close()})();
