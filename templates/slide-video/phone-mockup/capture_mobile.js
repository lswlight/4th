// 휴대폰 화면(390x844) 캡처 + 형광펜: node mobile.js OUTDIR
const {chromium,devices}=require('playwright');const fs=require('fs');
const OUT=process.argv[2];fs.mkdirSync(OUT,{recursive:true});
// [이름, 화면 맨 위에 올 문구, 위 여백(px), 형광펜 문구들, faq 여부]
const T=[
 ['m_addr','쇼핑몰 배송지에 아래 주소를 그대로',70,['(픽업 장소가 아닙니다)','게이트웨이 면세점 히타카츠 본점에서만','미리 결제']],
 ['m_must','꼭 읽어 주세요',90,['찾아가실 수 있는 날은 신청하신 날 하루뿐입니다.','여권 이름과 같은 택배만 받으실 수 있습니다.']],
 ['m_cal','2026년 11월',110,['회색 날은 신청이 마감되었습니다.']],
 ['m_slots','픽업 시간대',90,['대마도에 오시는 날은','배에서 내려 바로 오셔도']],
 ['m_cold','냉장 택배는 픽업일 아침까지 냉장 보관',160,['면세점에는 냉장고가 없으니','이른 시간대(10:00~12:00)','냉동 택배는 받지 않습니다.']],
 ['m_flow','택배가 전달되는 과정',120,['그날 택배를 면세점으로 옮겨']],
 ['m_top','보관해 드립니다',400,[]],
];
const FAQ=[['m_faq_hosp','병원에서 이 주소로는',['보내기 어렵다고 하면 다른 수령 장소를 확인해 주세요.']],
 ['m_faq_med','일본에서 처방받은 약도',['본인이 정상 처방받은 의약품은 냉장 택배로 받아 보관해 드립니다.']]];
const HL=(root,phrases)=>{const norm=s=>s.replace(/\s+/g,'');
 for(const ph of phrases){const nodes=[];const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode())nodes.push(n);
  let flat='',map=[];nodes.forEach(t=>{for(let i=0;i<t.textContent.length;i++){if(!/\s/.test(t.textContent[i])){flat+=t.textContent[i];map.push([t,i])}}});
  const k=flat.indexOf(norm(ph));if(k<0){console.log('miss',ph);continue}
  const [s,si]=map[k],[e,ei]=map[k+norm(ph).length-1];const r=document.createRange();r.setStart(s,si);r.setEnd(e,ei+1);
  for(const c of r.getClientRects()){const d=document.createElement('div');d.setAttribute('data-hl',1);Object.assign(d.style,{position:'fixed',left:(c.left-2)+'px',top:(c.top+c.height*0.08)+'px',width:(c.width+4)+'px',height:(c.height*0.88)+'px',background:'rgba(255,214,0,.55)',mixBlendMode:'multiply',borderRadius:'3px',zIndex:2147483647,pointerEvents:'none'});document.body.appendChild(d)}}};
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({...devices['iPhone 13']});const p=await ctx.newPage();
await p.goto('https://trip.yeoteuk.co.kr/pickup',{waitUntil:'networkidle',timeout:60000});
const hidden=await p.evaluate(()=>{let n=0;for(const e of document.querySelectorAll('body *')){const cs=getComputedStyle(e);if(cs.position==='fixed'&&/배편/.test(e.innerText||'')&&e.offsetHeight<200){e.style.display='none';n++}}return n});console.log('hidden',hidden);
for(const [name,text,off,ph] of T){
 const ok=await p.evaluate(([text,off,ph,HLs])=>{const HL=eval(HLs);const norm=s=>s.replace(/\s+/g,'');const t=norm(text);
  document.querySelectorAll('[data-hl]').forEach(d=>d.remove());
  let c=[...document.body.querySelectorAll('*')].filter(e=>e.offsetHeight>0&&norm(e.innerText||'').includes(t));if(!c.length)return false;
  c.sort((a,b)=>a.innerText.length-b.innerText.length);const el=c[0];
  window.scrollTo(0,el.getBoundingClientRect().top+scrollY-off);
  return true},[text,off,ph,'('+HL.toString()+')']);
 if(!ok){console.log(name,'NOT FOUND');continue}
 await p.waitForTimeout(400);
 await p.evaluate(([ph,HLs])=>{const HL=eval(HLs);HL(document.body,ph)},[ph,'('+HL.toString()+')']);
 await p.screenshot({path:`${OUT}/${name}.png`});console.log(name);}
await p.evaluate(()=>{document.querySelectorAll('[data-hl]').forEach(d=>d.remove());window.scrollTo(0,document.body.scrollHeight)});
await p.getByText('자주 묻는 질문 보기').first().click();await p.waitForTimeout(1500);
for(const [name,q,ph] of FAQ){const d=p.locator('details',{hasText:q}).first();
 await d.evaluate(e=>e.open=true);await d.evaluate(e=>e.scrollIntoView({block:'center'}));await p.waitForTimeout(400);
 await d.evaluate((e,[ph,HLs])=>{const HL=eval(HLs);HL(e,ph)},[ph,'('+HL.toString()+')']);
 await p.screenshot({path:`${OUT}/${name}.png`});console.log(name);
 await p.evaluate(()=>document.querySelectorAll('[data-hl]').forEach(d=>d.remove()));await d.evaluate(e=>e.open=false);}
await b.close()})();
