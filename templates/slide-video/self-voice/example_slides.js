// 일본 마운자로 공급 중단 속보 · 지금 가도 이득일까? — 장표 19장 → slides/NN.png + slides.pdf
// 디자인(이번 편): 따뜻한 회백색 바탕 + 가는 모눈 + 위쪽 빨강 속보 띠 + 왼쪽 검정 세로줄, 강조 빨강(손해)·초록(이득)·노랑(형광펜)
const {chromium}=require('playwright');const fs=require('fs');
const F=process.env.HOME+'/.cache/slide-video/fonts/';
const b64=p=>fs.readFileSync(p).toString('base64');
const img=p=>'data:image/'+(p.endsWith('.png')?'png':'jpeg')+';base64,'+b64(p);
const fnt=w=>'data:font/ttf;base64,'+b64(F+'NotoSansKR-'+w+'.ttf');
const DOH='data:font/ttf;base64,'+b64(F+'DoHyeon-Regular.ttf');
const INK='#161616',RD='#d62828',GR='#1a9a5a',YL='#ffd60a',BG='#f6f4ef';
const C=JSON.parse(fs.readFileSync('calc2.json'));
const css=`@font-face{font-family:N;font-weight:500;src:url(${fnt('500')})}@font-face{font-family:N;font-weight:700;src:url(${fnt('700')})}@font-face{font-family:N;font-weight:900;src:url(${fnt('900')})}@font-face{font-family:D;src:url(${DOH})}
*{box-sizing:border-box;margin:0}body{width:1920px;height:1080px;overflow:hidden;font-family:N;color:${INK};position:relative;background:${BG}}
body:before{content:'';position:absolute;inset:0;background-image:linear-gradient(rgba(0,0,0,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(0,0,0,.035) 1px,transparent 1px);background-size:48px 48px}
body:after{content:'';position:absolute;left:0;top:0;bottom:0;width:22px;background:${INK}}
.band{position:absolute;left:22px;right:0;top:0;height:14px;background:${RD}}
.a{position:absolute;z-index:2}
.tag{display:inline-block;font-weight:900;font-size:38px;padding:8px 22px;border-radius:10px;margin-right:12px;background:${INK};color:${YL}}
.tag.r{background:${RD};color:#fff}
.d{font-family:D;line-height:1.08;letter-spacing:-2px}
.k{font-size:46px;font-weight:900;margin-top:20px;color:${RD}}
mark{background:linear-gradient(transparent 55%,${YL} 55%);color:inherit;padding:0 6px}
.pic{position:absolute;border-radius:22px;overflow:hidden;border:8px solid #fff;box-shadow:0 18px 40px rgba(0,0,0,.18)}.pic img{width:100%;height:100%;object-fit:cover;display:block}
.pic .pc{position:absolute;right:10px;bottom:10px;background:rgba(0,0,0,.55);color:#fff;font-size:20px;padding:4px 12px;border-radius:8px}
.card{position:absolute;background:#fff;border-radius:24px;box-shadow:0 14px 34px rgba(0,0,0,.10);border:2px solid #e4e0d6}
.stamp{position:absolute;background:${RD};color:#fff;font-weight:900;font-size:56px;padding:14px 34px;border-radius:14px;border:6px solid #fff;box-shadow:0 14px 30px rgba(0,0,0,.3)}
.foot{position:absolute;left:70px;bottom:28px;font-size:22px;color:#77736a;font-weight:700;z-index:2}
.num{position:absolute;right:56px;top:40px;font-size:26px;font-weight:900;color:#a29d92}
table{border-collapse:separate;border-spacing:0 8px;font-size:40px;font-weight:900}
td,th{padding:10px 22px;text-align:right;background:#fff}th{font-size:28px;color:#666;background:transparent;font-weight:900}
td:first-child{text-align:left;border-radius:14px 0 0 14px}td:last-child{border-radius:0 14px 14px 0}
.p{color:${GR}}.m{color:${RD}}.dim{color:#999}`;
const page=(n,body,foot='')=>`<html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="band"></div>${body}${foot?`<div class="foot">${foot}</div>`:''}<div class="num">__N__/22</div></body></html>`;
const P=(f,s,cap='참고 이미지')=>`<div class="pic a" style="${s}"><img src="${img('src/'+f+'.jpg')}">${cap?`<div class="pc">${cap}</div>`:''}</div>`;
const H=(tags,l1,l2,k,top=110)=>`<div class="a" style="left:80px;top:${top}px">${tags}</div><div class="a d" style="left:80px;top:${top+80}px;font-size:124px">${l1}<br>${l2}</div>${k?`<div class="a k" style="left:84px;top:${top+372}px">${k}</div>`:''}`;
const SRC='기준 2026.12.2 · 일본 약값은 후기·병원 공식가 중간값, 항공·호텔은 공개 시세로 계산한 추정치';
const fmt=x=>(x>=0?'+':'−')+Math.abs(x/1e4).toFixed(0);
const S=[];
const LIST=(items,mark='☐',col=INK)=>`<div class="a" style="left:80px;top:600px;width:940px">${items.map(t=>`<div class="card" style="position:relative;margin-bottom:16px;padding:20px 30px;font-size:38px;font-weight:900;display:flex;gap:18px;align-items:center"><span style="color:${col};font-size:44px">${mark}</span><span>${t}</span></div>`).join('')}</div>`;
// 1 표지
const PC=(flag,who,amt,col,x,y,w)=>`<div class="card a" style="left:${x}px;top:${y}px;width:${w}px;padding:26px 36px;border:6px solid ${col}"><div style="font-size:40px;font-weight:900;color:#555">${flag} ${who} <span style="font-size:30px">2.5mg 한 달</span></div><div class="d" style="font-size:170px;line-height:1;color:${col};margin-top:10px">${amt}<span style="font-size:70px">만 원</span></div></div>`;
S.push(page(1,`<div class="a" style="left:80px;top:70px"><span class="tag r">12월 속보</span><span class="tag">지금 가도 이득일까?</span></div>
<div class="a d" style="left:80px;top:150px;font-size:128px">日 병원 <span style="color:${RD}">공급 중단</span> 속보</div>`+
PC('🇰🇷','한국','27.2',INK,80,330,560)+`<div class="a d" style="left:660px;top:430px;font-size:90px;color:#999">VS</div>`+PC('🇯🇵','일본','8.9',RD,800,330,560)+
`<div class="a d" style="left:80px;top:690px;font-size:124px">항공·호텔 포함 <mark>비용 총정리</mark></div>`+
P('osaka','left:1420px;top:140px;width:440px;height:520px;transform:rotate(3deg)','')+
`<div class="stamp" style="left:1400px;top:430px;transform:rotate(-8deg);z-index:5;font-size:60px">약값 3배 차이</div>
<div class="stamp" style="left:1460px;top:760px;transform:rotate(5deg);z-index:5;background:${INK};color:${YL}">15mg은 손해?</div>
<div class="a" style="left:84px;top:900px;font-size:30px;font-weight:900;color:#777">한국: 비대면 진료 최저가 · 일본: 후기·병원 공식가 중간값 (¥10,700) · 2026.12.2</div>
<div class="a" style="left:1500px;top:960px;font-size:34px;font-weight:900;color:#555">이라도시 | 재테크 일상</div>`));
// 2 질문
const bub=(t,x,y,w,rot,big)=>`<div class="a" style="left:${x}px;top:${y}px;width:${w}px;transform:rotate(${rot}deg)"><div style="background:#fff;border:4px solid ${INK};border-radius:34px;padding:${big?'34px 44px':'22px 32px'};font-weight:900;font-size:${big?64:38}px;box-shadow:10px 10px 0 ${big?YL:'#e4e0d6'}">${t}</div><div style="width:0;height:0;border-left:26px solid transparent;border-right:26px solid transparent;border-top:34px solid ${INK};margin-left:60px"></div></div>`;
S.push(page(2,`<div class="a" style="left:80px;top:80px"><span class="tag">7.4만 뷰 이후</span><span class="tag r">댓글·DM</span></div>
<div class="a d" style="left:80px;top:160px;font-size:124px">가장 많이 받은 질문</div>`+
bub('“지금 비행기 표 끊어도 되나요?”',80,340,1000,-1.5,true)+
bub('어느 도시가 제일 싸요?',80,580,470,2,false)+
bub('석 달 치 다 받을 수 있어요?',590,580,510,-2,false)+
bub('한국보다 진짜 싸요?',300,780,450,1.5,false)+
P('plane','left:1160px;top:150px;width:680px;height:520px;transform:rotate(2deg)','')+
`<div class="a" style="left:1120px;top:720px;width:740px;background:${RD};color:#fff;border-radius:22px;padding:28px 36px;box-shadow:0 14px 30px rgba(0,0,0,.2)"><div class="d" style="font-size:70px">12월 1~2일, 상황 급변</div><div style="display:flex;gap:12px;margin-top:16px;font-size:30px;font-weight:900"><span style="background:#fff;color:${RD};padding:6px 16px;border-radius:10px">제약사 공급 재검토</span><span style="background:#fff;color:${RD};padding:6px 16px;border-radius:10px">병원 접수 중단</span><span style="background:#fff;color:${RD};padding:6px 16px;border-radius:10px">주문 취소</span></div></div>`,'작은 말풍선은 예시 문구'));
// 3 결론
const chip=(t,r,c,sub,x)=>`<div class="card a" style="left:${x}px;top:330px;width:560px;height:470px;padding:40px 30px;text-align:center;border-top:14px solid ${c}"><div style="font-size:54px;font-weight:900">${t}</div><div class="d" style="font-size:200px;color:${c};margin-top:20px;line-height:1">${r}</div><div style="font-size:36px;font-weight:900;color:#555;margin-top:34px">${sub}</div></div>`;
S.push(page(3,`<div class="a" style="left:80px;top:80px"><span class="tag r">결론 먼저</span></div><div class="a d" style="left:80px;top:160px;font-size:124px">선택은 <mark>용량·기간</mark>에 따라 해야 한다</div>`+
chip('1개월만','손해',RD,'대마도 포함 모두',80)+chip('3개월 · 7.5mg','이득',GR,'대마도 33만 · 오사카 30만',680)+chip('고용량','손해',RD,'15mg은 어디로 가도 손해',1280)+
`<div class="a" style="left:80px;top:860px;width:1760px;height:110px;background:${INK};border-radius:20px;font-size:46px;font-weight:900;color:#fff">${[['① 지금 벌어지는 일',280],['② 손익계산서',880],['③ 체크리스트',1480]].map(([t,c])=>`<span style="position:absolute;left:${c}px;top:50%;transform:translate(-50%,-50%);white-space:nowrap">${t}</span>`).join('')}${[580,1180].map(c=>`<span style="position:absolute;left:${c}px;top:50%;transform:translate(-50%,-50%);color:${YL}">→</span>`).join('')}</div>`));
// 4 한국 반입
const PEN=img('src/pen1.png');
let pens='';for(let i=0;i<12;i++)pens+=`<div style="position:relative;width:108px;height:250px;display:flex;justify-content:center"><img src="${PEN}" style="height:250px"><div style="position:absolute;left:50%;bottom:-18px;transform:translateX(-50%);width:44px;height:44px;border-radius:50%;background:${GR};color:#fff;font-weight:900;font-size:24px;display:flex;align-items:center;justify-content:center;border:3px solid #fff">${i+1}</div></div>`;
S.push(page(4,H('<span class="tag">한국 · 11월 12일부터</span>','직접 들고 오면','3개월분까지 OK','주 1회 펜 = 최대 12개')+
LIST(['기본 6개 → 용법상 3개월분까지','해외 정식 처방 · 본인이 직접 휴대','처방전·영수증 챙기기 (서류 의무는 없음)'],'✔',GR)+
`<div class="card a" style="left:1010px;top:110px;width:850px;height:720px;padding:30px 26px 0;background:#141414;border-color:#141414"><div style="display:flex;justify-content:space-between;align-items:baseline;padding:0 10px"><div style="font-size:34px;font-weight:900;color:#fff">실제 Mounjaro 펜</div><div class="d" style="font-size:96px;color:${YL}">12<span style="font-size:44px;color:#fff">개 = 3개월</span></div></div><div style="display:grid;grid-template-columns:repeat(6,108px);gap:34px 22px;justify-content:center;margin-top:14px">${pens}</div></div>
<div class="card a" style="left:1010px;top:860px;width:850px;padding:20px 30px;font-size:36px;font-weight:900;border:4px solid ${RD}"><span class="m">✕</span> 직구·국제택배 &nbsp; <span class="m">✕</span> 대리 반입 &nbsp; <span class="m">✕</span> 판매·나눔</div>`,'출처: 식약처·관세청 11/11 발표 보도'));
// 5 일본 타임라인
const tl=[['6/16','후생노동성','적정 사용 통지'],['11/9','릴리·다나베','공급 재검토'],['11/27','후생노동상','과잉 처방 부적절'],['12/1','관방장관·다나베','공급 제한 절차']];
S.push(page(5,H('<span class="tag r">일본</span>','정부·제약사가','움직였다','')+
`<div class="a" style="left:80px;top:620px;width:1760px;height:8px;background:${INK}"></div>`+tl.map((t,i)=>`<div class="a" style="left:${80+i*450}px;top:560px;width:420px"><div style="width:44px;height:44px;border-radius:50%;background:${i==3?RD:INK};border:8px solid #fff;margin-left:0;box-shadow:0 0 0 3px ${INK}"></div><div class="d" style="font-size:80px;margin-top:24px;color:${i==3?RD:INK}">${t[0]}</div><div style="font-size:34px;font-weight:900;margin-top:8px">${t[1]}</div><div style="font-size:34px;font-weight:700;color:#555">${t[2]}</div></div>`).join('')+P('news','left:1180px;top:110px;width:640px;height:380px'),'출처: 時事通信·日本経済新聞·長崎新聞·共同通信 보도'));
// 6 금지 아님
S.push(page(6,H('<span class="tag">오해 금지</span>','법으로 금지는','<mark>아닙니다</mark>','문제는 “필요한 양”')+
`<div class="card a" style="left:1080px;top:200px;width:760px;padding:40px"><div style="font-size:34px;font-weight:900;color:#666">관방장관 · 12월 1일</div><div class="d" style="font-size:72px;margin-top:16px">“체류 중 필요한 양이면<br>처방은 적절”</div></div>
${P('money','left:80px;top:640px;width:900px;height:330px')}<div class="card a" style="left:1080px;top:600px;width:760px;padding:34px 40px"><div style="font-size:40px;font-weight:900">3개월분 한 번에 <span class="m">→ 콕 집어 지적</span></div></div>`,'출처: 라이브도어·長崎新聞 보도'));
// 7 클리닉
const cl=[['CKK 온라인','입고 중단·주문 취소','11/30'],['코요미','신규 접수 정지','11/30'],['라이트','신규 처방 중단','11/30'],['미미포','신규 처방 중단','11/30'],['아우렐리아','외국인 신규 중단','12/1'],['코코클리','기존 예약도 취소','12/2'],['오리가미','판매 일시 중지','12/2'],['도쿄 실크','온라인 진료 마감','11/24']];
S.push(page(7,`<div class="a" style="left:80px;top:90px"><span class="tag r">11/24~12/2</span></div><div class="a d" style="left:80px;top:170px;font-size:110px">한국인 많이 쓰던 곳이 <mark>멈췄다</mark></div>`+
cl.map((c,i)=>`<div class="card a" style="left:${80+(i%4)*445}px;top:${400+Math.floor(i/4)*270}px;width:420px;height:240px;padding:26px 28px"><div style="font-size:42px;font-weight:900">${c[0]}</div><div style="font-size:32px;font-weight:900;color:${RD};margin-top:14px">${c[1]}</div><div style="font-size:28px;font-weight:700;color:#888;margin-top:10px">${c[2]}</div><div style="position:absolute;right:20px;top:20px;background:${RD};color:#fff;font-weight:900;font-size:26px;padding:4px 14px;border-radius:8px;transform:rotate(6deg)">STOP</div></div>`).join(''),'병원 공지를 옮긴 블로그·후기 기준 · 출발 전 병원 공지 직접 확인'));
// 8 도시 비용
const city=[['대마도 (배·1박)','ferry','배 15','세금 5','호텔 8 · 렌트 12 · 식비 5','45'],['후쿠오카','fukuoka','항공 25','호텔 13','교통·식비 6','44'],['오사카','osaka','항공 28','호텔 16','교통·식비 7','51'],['도쿄','tokyo','항공 32','호텔 24','교통·식비 8','64']];
S.push(page(8,`<div class="a" style="left:80px;top:90px"><span class="tag">1박 2일 · 1인 · 12월 시세</span></div><div class="a d" style="left:80px;top:170px;font-size:110px">일본 1박 2일 <mark>방문 비용</mark> <span style="font-size:70px;color:#777">(예상)</span></div>`+
city.map((c,i)=>`<div class="card a" style="left:${80+i*445}px;top:370px;width:420px;height:620px;overflow:hidden"><div style="height:330px;background:url(${img('src/'+c[1]+'.jpg')}) center/cover"></div><div style="padding:24px 26px"><div style="font-size:40px;font-weight:900">${c[0]}</div><div style="font-size:27px;font-weight:700;color:#666;margin-top:8px;line-height:1.6">${c[2]} · ${c[3]}<br>${c[4]}</div><div class="d" style="font-size:92px;color:${RD};margin-top:10px">약 ${c[5]}만 원</div></div></div>`).join(''),'대마도: 배 왕복·세금(일본 출국세 등 3,500엔)·호텔 1박·렌터카 2일 · 비행기: 12월 평일 LCC(세금·할증료 포함)+호텔 1박(STR 평균)'));
// 9 약값 비교 막대
const KR=[27.2,36,51,51,59,59],JP=[8.9,15.3,23.5,35.4,47.7,60.6],DS=['2.5','5','7.5','10','12.5','15'];
const bars=DS.map((d,i)=>`<div style="display:flex;flex-direction:column;align-items:center;width:200px"><div style="height:560px;display:flex;align-items:flex-end;gap:14px"><div style="width:70px;height:${KR[i]*8.5}px;background:${INK};border-radius:10px 10px 0 0;position:relative"><div style="position:absolute;top:-46px;left:50%;transform:translateX(-50%);font-size:28px;font-weight:900">${KR[i]}</div></div><div style="width:70px;height:${JP[i]*8.5}px;background:${RD};border-radius:10px 10px 0 0;position:relative"><div style="position:absolute;top:-46px;left:50%;transform:translateX(-50%);font-size:28px;font-weight:900;color:${RD}">${JP[i]}</div></div></div><div style="font-size:36px;font-weight:900;margin-top:12px">${d}mg</div></div>`).join('');
S.push(page(9,`<div class="a" style="left:80px;top:90px"><span class="tag">4펜 · 만 원</span></div><div class="a d" style="left:80px;top:170px;font-size:110px"><mark>마운자로 가격</mark> <span style="font-size:64px;color:#777">한국 vs 일본 · 한 달 치</span></div>
<div class="a" style="left:120px;top:360px;display:flex;gap:70px">${bars}</div>
<div class="a" style="left:1560px;top:100px;font-size:30px;font-weight:900;line-height:1.8"><span style="display:inline-block;width:30px;height:30px;background:${INK};vertical-align:middle"></span> 한국 최저가<br><span style="display:inline-block;width:30px;height:30px;background:${RD};vertical-align:middle"></span> 일본 중간값</div>`,'한국: 닥터나우 11/30 최저가 · 일본: 스시자로 12/2 후기·공식가 중간값, ¥100=830원'));
// 9-3 총비용
const TT=JSON.parse(fs.readFileSync('totals.json'));
S.push(page(0,`<div class="a" style="left:80px;top:90px"><span class="tag">3개월 · 12펜 · 만 원</span></div><div class="a d" style="left:80px;top:170px;font-size:110px"><mark>총비용</mark> <span style="font-size:64px;color:#777">마운자로 가격 + 방문 비용</span></div>
<div class="a" style="left:120px;top:330px"><table style="width:1680px"><tr><th style="text-align:left">용량</th><th style="color:${INK}">🇰🇷 한국</th><th>대마도(배)</th><th>후쿠오카</th><th>오사카</th><th>도쿄</th></tr>${TT['3'].map(r=>`<tr><td>${r[0]}</td><td style="color:${INK}">${Math.round(r[1]/1e4)}</td>${r.slice(2).map(v=>`<td class="${v<r[1]?'p':'m'}">${Math.round(v/1e4)}</td>`).join('')}</tr>`).join('')}</table></div>`,'일본 = 약값(중간값)+진료·배송비+이동·숙박비 · 초록: 한국보다 쌈 / 빨강: 한국보다 비쌈 · '+SRC.slice(0,13)));
// 10/11 표
const T=(m)=>`<table style="width:1600px"><tr><th style="text-align:left">용량</th><th>대마도(배)</th><th>후쿠오카</th><th>오사카</th><th>도쿄</th></tr>`+C[m].map(r=>`<tr><td>${r[0]}</td>${[6,2,3,4].map(j=>`<td class="${r[j]>=0?'p':'m'}">${fmt(r[j])}</td>`).join('')}</tr>`).join('')+`</table>`;
S.push(page(10,`<div class="a" style="left:80px;top:90px"><span class="tag r">1개월 · 4펜</span><span class="tag">절약(+) / 손해(−) · 만 원</span></div><div class="a d" style="left:80px;top:170px;font-size:104px">한 달 치만 받으면 <span style="color:${RD}">네 곳 모두 손해</span></div><div class="a" style="left:160px;top:340px">${T('1')}</div>`,SRC));
S.push(page(11,`<div class="a" style="left:80px;top:90px"><span class="tag" style="background:${GR};color:#fff">3개월 · 12펜</span><span class="tag">절약(+) / 손해(−) · 만 원</span></div><div class="a d" style="left:80px;top:170px;font-size:104px">확실히 남는 건 <mark>7.5mg</mark> · 최대 약 33만</div><div class="a" style="left:160px;top:340px">${T('3')}</div>`,SRC));
// 12 반전 막대(오사카 3개월)
const os=C['3'].map(r=>r[3]/1e4);
const b2=os.map((v,i)=>`<div style="width:160px;position:relative;height:820px"><div style="position:absolute;left:30px;width:100px;${v>=0?`bottom:420px;height:${v*5}px;border-radius:10px 10px 0 0`:`top:400px;height:${-v*5}px;border-radius:0 0 10px 10px`};background:${v>=0?GR:RD}"></div><div style="position:absolute;left:0;right:0;text-align:center;font-size:34px;font-weight:900;color:${v>=0?GR:RD};${v>=0?`bottom:${430+v*5}px`:`top:${410-v*5}px`}">${(v>=0?'+':'−')+Math.abs(v).toFixed(0)}</div><div style="position:absolute;left:0;right:0;bottom:-10px;text-align:center;font-size:34px;font-weight:900">${DS[i]}mg</div></div>`).join('');
S.push(page(12,H('<span class="tag r">반전</span>','고용량은','<span style="color:'+RD+'">오히려 손해</span>','10mg부터 네 곳 모두 손해',100)+`<div class="card a" style="left:84px;top:620px;width:720px;padding:26px 32px;font-size:36px;font-weight:900;line-height:1.5">15mg은 항공·호텔 빼고<br><span class="m">약값만으로도 일본이 더 비쌈</span></div>`+
`<div class="a" style="left:900px;top:150px;font-size:30px;font-weight:900;color:#666">오사카 · 3개월 기준 · 만 원</div><div class="a" style="left:900px;top:190px;display:flex;gap:0;border-top:0"><div style="position:absolute;left:0;right:0;top:398px;height:4px;background:${INK}"></div>${b2}</div>`,SRC));
// 9-2 한국 공급가
S.push(page(0,H('<span class="tag">왜 고용량은 손해일까</span>','공급가가','<mark>구간별로 같다</mark>','최저가 ≈ 공급가 근처')+
[['2.5mg','27.8'],['5mg','36.9'],['7.5mg','52.1'],['10mg','52.1']].map((r,i)=>`<div class="card a" style="left:${1000+(i%2)*430}px;top:${170+Math.floor(i/2)*300}px;width:400px;height:270px;padding:30px 34px;${i>=2?'border:5px solid '+RD:''}"><div style="font-size:44px;font-weight:900">${r[0]}</div><div class="d" style="font-size:110px;margin-top:10px;color:${i>=2?RD:INK}">${r[1]}<span style="font-size:44px">만 원</span></div></div>`).join('')+
`<div class="a" style="left:1000px;top:790px;width:830px;font-size:36px;font-weight:900;color:${RD}">7.5mg = 10mg 같은 값 → 일본은 용량마다 오름</div>`+P('won','left:80px;top:680px;width:820px;height:300px'),'출처: 제약사 공급가 보도(4주분) · 비만 목적 건강보험 적용 계획 없음(2026년 기준 보도)'));
// 13 원래 가는 여행
S.push(page(0,H('<span class="tag">원래 일본 일정이 있다면</span>','항공·호텔을 빼면','<mark>계산이 달라진다</mark>','오사카 기준 비교')+`<div class="card a" style="left:80px;top:590px;width:840px;padding:22px 30px;font-size:34px;font-weight:900;line-height:1.7"><span style="background:${INK};color:#fff;padding:2px 12px;border-radius:8px">항공·호텔 포함</span> 약 받으러 따로 다녀올 때 <span class="m">51만 원</span><br><span style="background:${GR};color:#fff;padding:2px 12px;border-radius:8px">항공·호텔 제외</span> 여행·출장 일정이 원래 있을 때 <span class="p">0원</span></div>`+
`<div class="a" style="left:1000px;top:150px"><table style="width:860px;font-size:36px"><tr><th style="text-align:left">용량</th><th>항공·호텔 포함<br>3개월</th><th>항공·호텔 제외<br>1개월</th><th>항공·호텔 제외<br>3개월</th></tr>${C['3'].map((r,i)=>`<tr><td>${r[0]}</td><td class="${r[3]>=0?'p':'m'}">${fmt(r[3])}</td><td class="${C['1'][i][5]>=0?'p':'m'}">${fmt(C['1'][i][5])}</td><td class="${r[5]>=0?'p':'m'}">${fmt(r[5])}</td></tr>`).join('')}</table></div>`+P('hotel','left:80px;top:800px;width:840px;height:210px'),SRC));
// 14~17 체크리스트
const CK=(n,i,t1,t2,k,ph,items,mark,col,cap='참고 이미지')=>page(n,H(`<span class="tag r">체크 ${i}/4</span>`,t1,t2,k)+LIST(items,mark,col)+P(ph,'left:1080px;top:170px;width:760px;height:760px',cap));
S.push(CK(14,1,'출발 2~3일 전','<mark>재고·발송 확인</mark>','호텔 냉장 보관 가능한지도','clinic',['병원 공지 · 예약 확정','약이 실제로 발송됐는지','수령일 7일 전까지 예약','호텔 냉장 보관 가능 여부'],'✔',GR));
S.push(CK(15,2,'3개월치','<mark>한 번에 나올까?</mark>','처방 수량은 병원 판단 · 예약 때 먼저 묻기','pharmacy',['예약할 때 처방 수량 먼저 묻기','장관 발언 후 → 줄여서 처방할 수도','1개월만 나오면 → 25~67만 원 손해'],'✔',GR));
S.push(CK(16,3,'얼면 끝','<mark>보냉빽 · 기내 휴대</mark>','아이스팩이 펜에 닿지 않게','cooler',['냉장 2~8℃ · 얼면 사용 불가','위탁 수하물 대신 기내 휴대','아이스젤팩 액체류 규정 확인'],'✔',GR));
S.push(CK(17,4,'대리·판매는','<span style="color:'+RD+'">약사법 위반</span>','허가 없는 판매는 처벌 대상','airport',['지인 몫 대신 받아 오기','중고거래 · 나눔','5년 이하 징역 · 5천만 원 이하 벌금 (보도)'],'✕',RD));
S.push(page(0,H('<span class="tag r">하나 더</span>','부작용이 생겨도','<mark>보상은 어렵다</mark>','한국·일본 피해구제 모두 대상 아님')+LIST(['해외 처방약 → 국내 구제 대상 아님','일본 자유진료 → 승인 범위 밖','결정 전에 꼭 한번 생각하기'],'!',RD)+P('pen','left:1080px;top:170px;width:760px;height:500px')+
`<div class="card a" style="left:1080px;top:720px;width:760px;padding:26px 34px;font-size:34px;font-weight:900;line-height:1.6">🇰🇷 해외 처방약 → 국내 피해구제 <span class="m">✕</span><br>🇯🇵 다이어트 자유진료 → 일본 피해구제 <span class="m">✕</span></div>`,'출처: 스시자로 안내문·일본 온라인 클리닉 공식 고지문'));
// 18 정리
const L=[['1개월만','어디로 가도 손해',RD],['3개월 · 7.5mg','이득 (대마도 33만 · 오사카 30만)',GR],['15mg','어디로 가도 손해',RD],['가장 큰 변수','받을 수 있느냐',INK]];
S.push(page(18,`<div class="a" style="left:80px;top:90px"><span class="tag">정리</span></div><div class="a d" style="left:80px;top:170px;font-size:110px">약만 받으러 가는 원정은 <mark>끝물</mark></div>`+L.map((l,i)=>`<div class="card a" style="left:80px;top:${360+i*165}px;width:1760px;height:140px;padding:0 44px;display:flex;align-items:center;justify-content:space-between"><div style="font-size:50px;font-weight:900">${l[0]}</div><div class="d" style="font-size:72px;color:${l[2]}">${l[1]}</div></div>`).join('')));
// 19 엔딩
const CH='../pickle/brand/ch/';
S.push(page(19,`<div class="a d" style="left:0;right:0;top:110px;text-align:center;font-size:100px">일본이 막히면 <mark>중국?</mark></div>
<div class="card a" style="left:460px;top:300px;width:1000px;overflow:hidden"><img src="${img(CH+'banner.png')}" style="display:block;width:100%;height:330px;object-fit:cover"><div style="display:flex;align-items:center;gap:26px;padding:26px 34px"><img src="${img(CH+'avatar_iv.png')}" style="width:120px;height:120px;border-radius:50%"><span style="font-size:54px;font-weight:900">이라도시 | 재테크 일상</span></div></div>
<div class="a" style="left:0;right:0;top:860px;text-align:center;display:flex;justify-content:center;gap:30px"><span style="display:inline-block;background:${RD};color:#fff;font-weight:900;font-size:48px;padding:18px 48px;border-radius:70px">▶ 중국 편 · 조사 후 공개</span><span style="display:inline-block;background:${INK};color:${YL};font-weight:900;font-size:48px;padding:18px 48px;border-radius:70px">👍 좋아요 · 구독</span></div><div class="a" style="left:0;right:0;top:985px;text-align:center;font-size:24px;font-weight:700;color:#777">여러 후기·보도·병원 공지를 조사해 정리한 내용이며 의학적 조언이나 투자 권유가 아닙니다 · 가격·규정은 수시로 바뀌니 출발 전 병원 공지와 관세청 안내를 확인하세요</div>`));
(async()=>{fs.mkdirSync('slides',{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(let i=0;i<S.length;i++){const n=String(i+1).padStart(2,'0');S[i]=S[i].replace('__N__',i+1);fs.writeFileSync(`slides/${n}.html`,S[i]);await p.setContent(S[i],{waitUntil:'load'});await p.screenshot({path:`slides/${n}.png`});}
await b.close();console.log(S.length);})();
