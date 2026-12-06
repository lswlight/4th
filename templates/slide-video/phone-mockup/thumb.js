// 썸네일: 표지 장표(slides/01.html)를 바탕으로 글자 키우고 바닥글 숨김 → thumb/thumb.jpg (1280x720)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
let h=fs.readFileSync('slides/01.html','utf8');
h=h.replace('</head>',`<style>.foot,.recl{display:none!important}
.cv{top:-10px!important;width:1250px!important}.cv .t{font-size:50px!important}
.cv .d1{font-size:178px!important;margin-top:60px!important;white-space:nowrap}.cv .d2{font-size:178px!important;white-space:nowrap}
.cv .d3{font-size:86px!important;margin-top:36px!important}
.phone.v{transform:translateX(70px) rotate(4deg);transform-origin:center top}
.cstamp{font-size:70px!important;right:150px!important;top:760px!important}
</style></head>`);
await p.setContent(h,{waitUntil:'load'});await p.screenshot({path:'thumb/thumb_full.png'});await b.close()})();
