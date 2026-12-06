// 이어지는 발표 원고 형태의 확인용 PDF: 원고는 한 흐름, 화면 바뀌는 곳에 작은 표시
const {chromium}=require('playwright');const fs=require('fs');
const F=process.env.HOME+'/.cache/slide-video/fonts/';
const fnt=w=>'data:font/ttf;base64,'+fs.readFileSync(F+'NotoSansKR-'+w+'.ttf').toString('base64');
const d=JSON.parse(fs.readFileSync('narration.json'));
const th=n=>'data:image/png;base64,'+fs.readFileSync('slides/'+n+'.png').toString('base64');
const script=d.map((s,i)=>{const n=String(i+1).padStart(2,'0');return `<span class="cue">▶ 화면 ${i+1}</span> ${s.text} `}).join('');
const grid=d.map((s,i)=>{const n=String(i+1).padStart(2,'0');return `<figure><img src="${th(n)}"><figcaption>화면 ${i+1}</figcaption></figure>`}).join('');
const html=`<html><head><style>@font-face{font-family:N;font-weight:500;src:url(${fnt('500')})}@font-face{font-family:N;font-weight:900;src:url(${fnt('900')})}
body{font-family:N;color:#1b2333;margin:0}h1{font-size:22px;font-weight:900;margin:0 0 6px}.sub{font-size:12px;color:#666;margin-bottom:14px}
.sc{font-size:15px;line-height:2.0;text-align:justify}.cue{display:inline-block;font-size:11px;font-weight:900;color:#0e7c68;background:#dff7f2;border-radius:4px;padding:0 6px;margin-right:2px;line-height:1.7}
.grid{page-break-before:always;display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}figure{margin:0}img{width:100%;border-radius:3px}figcaption{font-size:11px;color:#555;margin-top:2px}</style></head><body>
<h1>게이트웨이 면세점 마운자로 픽업 · 나레이션 원고 (발표형)</h1>
<div class="sub">처음부터 끝까지 한 사람이 이어서 말하는 발표 원고입니다. 초록 표시(▶ 화면 N)는 그 지점에서 화면이 바뀐다는 뜻이며 읽지 않습니다. 음성은 미니맥스 · keechang-standard 로 한 번에 읽혀 말투가 끊기지 않게 하고, 화면 바뀌는 지점에서 나눠 붙입니다.</div>
<div class="sub"><b>강조점</b>: 인터넷에서는 게이트웨이로 받으면 된다고 하지만, 병원(메가미 클리닉)에 확인한 결과 제휴 여행사·신청 사이트를 통한 단체 접수 건만 발송 → 표지·화면 2·화면 10·정리에서 반복합니다. 우편번호·전화번호는 읽지 않고 "화면 아래"로 가리킵니다.</div><div class="sc">${script}</div><div class="grid">${grid}</div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.setContent(html,{waitUntil:'load'});
await p.pdf({path:'gateway_check.pdf',format:'A4',margin:{top:'14mm',bottom:'14mm',left:'16mm',right:'16mm'}});await b.close()})();
