const {chromium}=require('playwright');const fs=require('fs');
const F=process.env.HOME+'/.cache/slide-video/fonts/';const b64=p=>fs.readFileSync(p).toString('base64');
const font=`@font-face{font-family:D;src:url(data:font/ttf;base64,${b64(F+'DoHyeon-Regular.ttf')})}@font-face{font-family:N;font-weight:900;src:url(data:font/ttf;base64,${b64(F+'NotoSansKR-900.ttf')})}`;
const RD='#e02424',YL='#ffd60a',GR='#1a9a5a';
const H=`<html><head><style>${font}*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;position:relative;font-family:N;background:#f6f4ef}
body:before{content:'';position:absolute;inset:0;background-image:linear-gradient(rgba(0,0,0,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(0,0,0,.05) 1px,transparent 1px);background-size:40px 40px}
.d{font-family:D;line-height:1.02;letter-spacing:-2px;position:absolute;white-space:nowrap}.tag{position:absolute;font-weight:900;font-size:38px;padding:6px 20px;border-radius:10px}
mark{background:linear-gradient(transparent 55%,${YL} 55%);color:inherit;padding:0 6px}
.bd{position:absolute;font-family:D;font-size:40px;color:#fff;padding:4px 16px;border-radius:12px;border:4px solid #fff;box-shadow:0 8px 20px rgba(0,0,0,.3);white-space:nowrap}
</style></head><body><div style="position:absolute;left:0;right:0;top:0;height:16px;background:${RD}"></div>
<div class="tag" style="left:40px;top:44px;background:${RD};color:#fff">日 공급 중단 속보</div>
<div class="d" style="left:36px;top:126px;font-size:112px;color:#111">일본 마운자로</div>
<div class="d" style="left:36px;top:250px;font-size:112px;color:#111"><mark>3개월</mark>이면</div>
<div class="d" style="left:36px;top:374px;font-size:112px;color:${GR}">최대 33만 이득</div>
<div style="position:absolute;left:40px;top:508px;font-size:24px;font-weight:900;color:#777">※ 7.5mg · 3개월 · 항공·호텔 포함 추정</div>
<div class="d" style="left:40px;top:560px;font-size:80px;color:#fff;background:${RD};padding:12px 28px;border-radius:14px">고용량은 오히려 손해</div>
<div style="position:absolute;left:680px;top:190px;width:580px;height:330px;border-radius:22px;overflow:hidden;border:8px solid #fff;box-shadow:0 16px 40px rgba(0,0,0,.22);transform:rotate(2deg);background:#fff"><img src="data:image/jpeg;base64,${b64('src/user_pens2_raw.jpg')}" style="position:absolute;left:-125px;top:-50px;width:716px"></div>
<div class="bd" style="left:840px;top:150px;background:${GR};transform:rotate(-3deg)">7.5mg 이득</div>
<div class="bd" style="left:1060px;top:150px;background:${RD};transform:rotate(4deg)">15mg 손해</div>
</body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});await p.setContent(H,{waitUntil:'load'});await p.screenshot({path:'upload/thumb_B2.jpg',type:'jpeg',quality:92});await b.close();})();
