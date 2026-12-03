const {chromium}=require('playwright');const fs=require('fs');
const F=process.env.HOME+'/.cache/slide-video/fonts/';const b64=p=>fs.readFileSync(p).toString('base64');
const RD='#d62828',YL='#ffd60a',INK='#161616';
const H=`<html><head><style>@font-face{font-family:N;font-weight:900;src:url(data:font/ttf;base64,${b64(F+'NotoSansKR-900.ttf')})}@font-face{font-family:D;src:url(data:font/ttf;base64,${b64(F+'DoHyeon-Regular.ttf')})}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:N;background:#f6f4ef}
body:before{content:'';position:absolute;inset:0;background-image:linear-gradient(rgba(0,0,0,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(0,0,0,.05) 1px,transparent 1px);background-size:54px 54px}
.d{font-family:D;line-height:1.04;letter-spacing:-3px;position:absolute;white-space:nowrap}
.t{display:inline-block;font-weight:900;font-size:56px;padding:12px 30px;border-radius:16px;margin-right:14px}
mark{background:linear-gradient(transparent 55%,${YL} 55%);color:inherit;padding:0 10px}
.stamp{position:absolute;background:${RD};color:#fff;font-family:D;font-size:96px;padding:20px 46px;border-radius:20px;border:8px solid #fff;box-shadow:0 16px 34px rgba(0,0,0,.35);white-space:nowrap}
</style></head><body><div style="position:absolute;left:0;right:0;top:0;height:24px;background:${RD}"></div>
<div style="position:absolute;left:60px;top:200px"><span class="t" style="background:${RD};color:#fff">12월 속보</span><span class="t" style="background:${INK};color:${YL}">항공·호텔 포함</span></div>
<div class="d" style="left:54px;top:330px;font-size:190px">일본 마운자로</div>
<div class="d" style="left:54px;top:540px;font-size:190px"><mark>지금 가도</mark></div>
<div class="d" style="left:54px;top:750px;font-size:220px;color:${RD}">될까?</div>
<div style="position:absolute;left:50px;top:1040px;width:980px;height:560px;background:#fff;border-radius:30px;overflow:hidden;box-shadow:0 16px 40px rgba(0,0,0,.15);border:3px solid #e4e0d6"><img src="data:image/jpeg;base64,${b64('src/user_pens2_raw.jpg')}" style="position:absolute;left:-40px;top:-10px;width:1060px"></div>
<div class="stamp" style="left:80px;top:1560px;transform:rotate(-5deg)">日 병원 접수 중단 ⚠</div>
</body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.setContent(H,{waitUntil:'load'});await p.screenshot({path:'shorts/shorts_thumb.jpg',type:'jpeg',quality:92});await b.close();})();
