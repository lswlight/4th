// 유입용 쇼츠 장면 (1080x1920). 결론(어느 용량·도시가 이득인지)은 넣지 않는다.
const {chromium}=require('playwright');const fs=require('fs');
const F=process.env.HOME+'/.cache/slide-video/fonts/';const b64=p=>fs.readFileSync(p).toString('base64');
const img=p=>'data:image/'+(p.endsWith('.png')?'png':'jpeg')+';base64,'+b64(p);
const fnt=w=>'data:font/ttf;base64,'+b64(F+'NotoSansKR-'+w+'.ttf');
const INK='#161616',RD='#d62828',GR='#1a9a5a',YL='#ffd60a';
const css=`@font-face{font-family:N;font-weight:700;src:url(${fnt('700')})}@font-face{font-family:N;font-weight:900;src:url(${fnt('900')})}@font-face{font-family:D;src:url(data:font/ttf;base64,${b64(F+'DoHyeon-Regular.ttf')})}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;overflow:hidden;font-family:N;color:${INK};position:relative;background:#f6f4ef}
body:before{content:'';position:absolute;inset:0;background-image:linear-gradient(rgba(0,0,0,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(0,0,0,.05) 1px,transparent 1px);background-size:54px 54px}
.band{position:absolute;left:0;right:0;top:0;height:20px;background:${RD}}
.a{position:absolute;z-index:2}.d{font-family:D;line-height:1.05;letter-spacing:-2px;white-space:nowrap}
.t{display:inline-block;font-weight:900;font-size:44px;padding:10px 26px;border-radius:14px;margin-right:12px}
.k{background:${INK};color:${YL}}.r{background:${RD};color:#fff}
mark{background:linear-gradient(transparent 55%,${YL} 55%);color:inherit;padding:0 8px}
.stamp{background:${RD};color:#fff;font-family:D;font-size:84px;padding:18px 40px;border-radius:18px;border:7px solid #fff;box-shadow:0 14px 30px rgba(0,0,0,.35);white-space:nowrap}
.card{background:#fff;border-radius:28px;box-shadow:0 14px 34px rgba(0,0,0,.12);border:3px solid #e4e0d6}
.q{color:${RD};font-family:D;font-size:110px}`;
const page=b=>`<html><head><style>${css}</style></head><body><div class="band"></div>${b}</body></html>`;
const TAG=`<div class="a" data-t="0" style="left:60px;top:150px"><span class="t r">12월 속보</span><span class="t k">일본 마운자로</span></div>`;
const S=[];
// 0) 훅
S.push(page(TAG+`<div class="a d" data-t="0" style="left:56px;top:260px;font-size:150px">지금 일본 가도</div>
<div class="a d" data-t="0" style="left:56px;top:420px;font-size:150px;color:${RD}">될까?</div>
<div class="a card" data-t="0.2" style="left:60px;top:640px;width:960px;height:560px;overflow:hidden;padding:0"><img src="${img('src/user_pens2_raw.jpg')}" style="position:absolute;left:-40px;top:20px;width:1020px"></div>
<div class="a" data-t="7.6" style="left:90px;top:1110px;transform:rotate(-6deg)"><div class="stamp">日 병원 접수 중단 ⚠</div></div>`));
// 1) 항공·호텔까지 넣은 계산
const C=[['대마도','배'],['후쿠오카','비행기'],['오사카','비행기'],['도쿄','비행기']];
S.push(page(TAG+`<div class="a d" data-t="0" style="left:56px;top:260px;font-size:120px">항공·호텔까지</div>
<div class="a d" data-t="0" style="left:56px;top:400px;font-size:120px"><mark>전부 넣어서</mark> 계산</div>`+
C.map((c,i)=>`<div class="a card" data-t="${1.2+i*0.6}" style="left:60px;top:${590+i*190}px;width:960px;height:165px;display:flex;align-items:center;justify-content:space-between;padding:0 50px"><div style="font-size:64px;font-weight:900">${c[0]} <span style="font-size:38px;color:#888">${c[1]} · 1박 2일</span></div><div class="q">?</div></div>`).join('')));
// 2) 용량별 (답 없이)
S.push(page(TAG+`<div class="a d" data-t="0" style="left:56px;top:260px;font-size:120px">용량마다</div>
<div class="a d" data-t="0" style="left:56px;top:400px;font-size:120px;color:${RD}">결과가 다르다?</div>
<div class="a card" data-t="0.2" style="left:40px;top:600px;width:1000px;height:640px;overflow:hidden;padding:0"><img src="${img('src/user_pens.jpg')}" style="position:absolute;left:-20px;top:20px;width:1040px"></div>`+
[0,1,2,3,4,5].map(i=>`<div class="a q" data-t="${0.8+i*0.25}" style="left:${95+i*163}px;top:1110px;font-size:96px;text-shadow:0 0 12px #fff,0 0 12px #fff">?</div>`).join('')));
// 3) 본편 안내
const CH='../pickle/brand/ch/';
S.push(page(`<div class="a d" data-t="0" style="left:0;right:0;top:250px;text-align:center;font-size:110px">내 용량이면</div>
<div class="a d" data-t="0" style="left:0;right:0;top:390px;text-align:center;font-size:110px"><mark>이득일까 손해일까?</mark></div>
<div class="a card" data-t="0.3" style="left:90px;top:620px;width:900px;overflow:hidden;padding:0"><img src="${img(CH+'banner.png')}" style="display:block;width:100%;height:320px;object-fit:cover"><div style="display:flex;align-items:center;gap:26px;padding:26px 34px"><img src="${img(CH+'avatar_iv.png')}" style="width:120px;height:120px;border-radius:50%"><span style="font-size:52px;font-weight:900">이라도시 | 재테크 일상</span></div></div>
<div class="a" data-t="0.6" style="left:0;right:0;top:1170px;text-align:center"><span style="display:inline-block;background:${RD};color:#fff;font-weight:900;font-size:64px;padding:22px 60px;border-radius:80px">▶ 본편 보러 가기</span></div>`));
(async()=>{fs.mkdirSync('shorts/st',{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});const meta=[];
for(let i=0;i<S.length;i++){await p.setContent(S[i],{waitUntil:'load'});const ts=[...new Set(await p.$$eval('.a',e=>e.map(x=>+x.dataset.t)))].sort((a,b)=>a-b);
 for(let k=0;k<ts.length;k++){await p.$$eval('.a',(es,t)=>es.forEach(e=>e.style.opacity=(+e.dataset.t<=t)?1:0),ts[k]);await p.screenshot({path:`shorts/st/${i}_${k}.png`});}
 meta.push(ts);}
fs.writeFileSync('shorts/st/meta.json',JSON.stringify(meta));await b.close();console.log(JSON.stringify(meta));})();
