// 장표 모션 렌더: node render.js in.html D out.mp4  (요소 .a 의 data-t 초에 아래에서 떠오름, .pop 은 톡 튀어나옴)
const {chromium}=require('playwright');const fs=require('fs');const {execFileSync}=require('child_process');
const [,,inp,Ds,out,Ws,Hs]=process.argv;const D=+Ds;const VW=+(Ws||1920),VH=+(Hs||1080);const FPS=30;
const ctl=`<script>window.setT=(t)=>{const cl=x=>Math.min(1,Math.max(0,x)),o=p=>1-Math.pow(1-p,3);
document.querySelectorAll('.a').forEach(el=>{const e=o(cl((t-+el.dataset.t)/0.5));el.style.opacity=e;el.style.transform='translateY('+((1-e)*40).toFixed(1)+'px)';});
document.querySelectorAll('.pop').forEach(el=>{const h=el.closest('.a')||el;const p=cl((t-+h.dataset.t-0.1)/0.45);const s=p<0.65?0.6+p/0.65*0.55:1.15-(p-0.65)/0.35*0.15;el.style.transform='scale('+s.toFixed(3)+')';});};</script>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:VW,height:VH}});
const html=fs.readFileSync(inp,'utf8').replace('</body>',ctl+'</body>');await p.setContent(html,{waitUntil:'load'});
const ts=await p.evaluate(()=>[...document.querySelectorAll('.a')].map(e=>+e.dataset.t));
const set=new Set([0]);for(const s of ts)for(let t=Math.floor(s*FPS)/FPS;t<=s+0.75;t+=1/FPS)if(t<D)set.add(+t.toFixed(4));
const T=[...set].sort((a,b)=>a-b);const dir=out+'_f';fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);let l='';
for(let k=0;k<T.length;k++){await p.evaluate(t=>window.setT(t),T[k]);const f=String(k).padStart(5,'0')+'.png';await p.screenshot({path:dir+'/'+f});l+=`file '${f}'\nduration ${((k+1<T.length?T[k+1]:D)-T[k]).toFixed(4)}\n`;}
l+=`file '${String(T.length-1).padStart(5,'0')}.png'\n`;fs.writeFileSync(dir+'/list.txt',l);await b.close();
execFileSync('ffmpeg',['-v','error','-y','-f','concat','-safe','0','-i',dir+'/list.txt','-vf',`fps=${FPS},format=yuv420p`,'-c:v','libx264','-crf','18','-profile:v','high','-t',String(D),out]);console.log(out,T.length,'frames');})();
