// 공식 픽업 페이지 캡처 + 형광펜 표시: node shots_hl.js OUTDIR
const {chromium}=require('playwright');const fs=require('fs');
const OUT=process.argv[2];fs.mkdirSync(OUT,{recursive:true});
// [이름, 기준 문구, 최소높이, 최대높이, [형광펜 문구...], 자를 오른쪽 폭(옵션)]
const T=[
 ['hero','보관해 드립니다',250,700,[]],
 ['addr','쇼핑몰 배송지에 아래 주소를 그대로',380,900,['(픽업 장소가 아닙니다)','게이트웨이 면세점 히타카츠 본점에서만']],
 ['cal','2026년 11월',280,700,['회색 날은 신청이 마감되었습니다.']],
 ['slots','12:00 ~ 13:00',90,200,[]],
 ['ship','대마도에 오시는 날은',40,140,['배에서 내려 바로 오셔도']],
 ['flow','택배가 전달되는 과정',100,400,['그날 택배를 면세점으로 옮겨']],
 ['must','꼭 읽어 주세요',150,520,['찾아가실 수 있는 날은 신청하신 날 하루뿐입니다.','여권 이름과 같은 택배만 받으실 수 있습니다.']],
 ['cold','냉장 택배는 픽업일 아침까지 냉장 보관',60,200,['면세점에는 냉장고가 없으니','이른 시간대(10:00~12:00)']],
 ['store','대마도 택배 픽업하는 곳',300,900,['택배 1개당 2,000엔','도착한 날부터 14일']],
];
const FAQ=[['faq_hosp','병원에서 이 주소로는',['보내기 어렵다고 하면 다른 수령 장소를 확인해 주세요.']],
 ['faq_med','일본에서 처방받은 약도',['본인이 정상 처방받은 의약품은 냉장 택배로 받아 보관해 드립니다.']],
 ['faq_name','다른 회사 이름이나',['안 됩니다.']],
 ['faq_late','시간 안에 못 가면',['다른 시간대에 오셔도 됩니다.']]];
const HL=(root,phrases)=>{const norm=s=>s.replace(/\s+/g,'');
 for(const ph of phrases){const nodes=[];const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode())nodes.push(n);
  // 공백을 뺀 연결 문자열에서 위치를 찾아 Range로 변환
  let flat='',map=[];nodes.forEach(t=>{for(let i=0;i<t.textContent.length;i++){if(!/\s/.test(t.textContent[i])){flat+=t.textContent[i];map.push([t,i])}}});
  const k=flat.indexOf(norm(ph));if(k<0){console.log('miss',ph);continue}
  const [s,si]=map[k],[e,ei]=map[k+norm(ph).length-1];const r=document.createRange();r.setStart(s,si);r.setEnd(e,ei+1);
  for(const c of r.getClientRects()){const d=document.createElement('div');Object.assign(d.style,{position:'absolute',left:(c.left+scrollX-2)+'px',top:(c.top+scrollY+c.height*0.08)+'px',width:(c.width+4)+'px',height:(c.height*0.88)+'px',background:'rgba(255,214,0,.55)',mixBlendMode:'multiply',borderRadius:'3px',zIndex:2147483647,pointerEvents:'none'});document.body.appendChild(d)}}};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900},deviceScaleFactor:2});
p.on('console',m=>console.log('page:',m.text()));
await p.goto('https://trip.yeoteuk.co.kr/pickup',{waitUntil:'networkidle',timeout:60000});
await p.addStyleTag({content:'body{position:relative}'});
for(const [name,text,minH,maxH,ph] of T){
 const box=await p.evaluate(([text,minH,maxH,ph,HLs])=>{const HL=eval(HLs);const norm=s=>s.replace(/\s+/g,'');const t=norm(text);
  let cand=[...document.body.querySelectorAll('*')].filter(e=>e.offsetHeight>0&&norm(e.innerText||'').includes(t));
  if(!cand.length)return null;cand.sort((a,b)=>a.innerText.length-b.innerText.length);let el=cand[0],best=null,bestEl=el;
  for(let e=el;e&&e!==document.body;e=e.parentElement){const r=e.getBoundingClientRect();if(r.height>maxH)break;if(r.height>=minH){best=r;bestEl=e}}
  if(!best)best=el.getBoundingClientRect();
  [...document.querySelectorAll('[data-hl]')].forEach(d=>d.remove());
  const before=document.body.children.length;HL(bestEl,ph);[...document.body.children].slice(before).forEach(d=>d.setAttribute('data-hl',1));
  return {x:best.x+scrollX,y:best.y+scrollY,w:best.width,h:best.height}},[text,minH,maxH,ph,'('+HL.toString()+')']);
 if(!box){console.log(name,'NOT FOUND');continue}
 const pad=8;await p.screenshot({path:`${OUT}/${name}.png`,fullPage:true,clip:{x:Math.max(0,box.x-pad),y:Math.max(0,box.y-pad),width:box.w+pad*2,height:box.h+pad*2}});
 console.log(name,Math.round(box.w),Math.round(box.h));}
await p.evaluate(()=>[...document.querySelectorAll('[data-hl]')].forEach(d=>d.remove()));
await p.getByText('자주 묻는 질문 보기').first().click();await p.waitForTimeout(1500);
for(const [name,q,ph] of FAQ){const d=p.locator('details',{hasText:q}).first();
 await d.evaluate(e=>e.open=true);await d.scrollIntoViewIfNeeded();await p.waitForTimeout(300);
 await d.evaluate((e,[ph,HLs])=>{const HL=eval(HLs);const before=document.body.children.length;HL(e,ph);[...document.body.children].slice(before).forEach(x=>x.setAttribute('data-hl',1))},[ph,'('+HL.toString()+')']);
 await d.screenshot({path:`${OUT}/${name}.png`});console.log(name);
 await p.evaluate(()=>[...document.querySelectorAll('[data-hl]')].forEach(d=>d.remove()));await d.evaluate(e=>e.open=false);}
await b.close()})();
