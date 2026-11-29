// 게이트웨이 면세점 픽업 편: 히타카츠 편 디자인으로 장표 12장 → slides/NN.png
const {chromium}=require('playwright');const fs=require('fs');
const F=process.env.HOME+'/.cache/slide-video/fonts/';
const img=p=>'data:image/'+(p.endsWith('.png')?'png':'jpeg')+';base64,'+fs.readFileSync(p).toString('base64');
const BG=img('src/ph/q11_0.jpg');
const DOH='data:font/ttf;base64,'+fs.readFileSync(F+'DoHyeon-Regular.ttf').toString('base64');
const fnt=w=>'data:font/ttf;base64,'+fs.readFileSync(F+'NotoSansKR-'+w+'.ttf').toString('base64');
const Y=s=>s.replace(/\[([^\]]+)\]/g,'<em>$1</em>');
const css=`@font-face{font-family:N;font-weight:500;src:url(${fnt('500')})}
@font-face{font-family:N;font-weight:700;src:url(${fnt('700')})}
@font-face{font-family:N;font-weight:900;src:url(${fnt('900')})}
*{box-sizing:border-box;margin:0}i{font-style:normal}body{width:1920px;height:1080px;overflow:hidden;font-family:N;color:#ecf3ff;position:relative;background:linear-gradient(#0a1128,#060a19)}
.bg{position:absolute;inset:0;background:url(${BG}) center/cover;opacity:.12}
.wrap{position:absolute;left:100px;top:70px;right:100px;bottom:0}
.badge{display:inline-block;background:#2be3ca;color:#06201c;font-weight:900;font-size:44px;padding:8px 26px;border-radius:10px}
.sub{display:inline-block;color:#ffc049;font-weight:700;font-size:44px;margin-left:22px;vertical-align:middle}
h1{font-weight:900;font-size:108px;line-height:1.15;letter-spacing:-3px;margin-top:30px}
em{font-style:normal;color:#ffc049}
.lead{font-size:56px;font-weight:700;color:#c8d0e1;margin-top:30px;line-height:1.35}
ul{list-style:none;margin-top:46px}li{font-size:60px;font-weight:700;line-height:1.3;margin-bottom:34px;padding-left:56px;position:relative}
li:before{content:'';position:absolute;left:0;top:28px;width:24px;height:24px;background:#2be3ca;border-radius:4px}
.small{font-size:30px;font-weight:500;color:#9aa6c2;margin-top:14px}
.note{position:absolute;left:0;right:0;bottom:120px;background:#18233e;border:2px solid #2a3a5e;border-radius:14px;padding:22px 34px 22px 52px;font-size:46px;font-weight:700;color:#ecf3ff}
.note:before{content:'';position:absolute;left:20px;top:22px;bottom:22px;width:10px;background:#ffc049;border-radius:5px}
.foot{position:absolute;left:100px;right:100px;bottom:34px;display:flex;justify-content:space-between;font-size:22px;color:#7d89a6;border-top:1px solid #253250;padding-top:12px}
.foot .ch{color:#2be3ca}
.card{position:absolute;right:0;top:330px;width:620px;height:560px;border-radius:22px;overflow:hidden;border:3px solid #3c4e76;box-shadow:0 14px 40px rgba(0,0,0,.55)}
.card img{width:100%;height:100%;object-fit:cover;filter:brightness(.9)}
.cols{display:flex;gap:40px;margin-top:50px}.col{flex:1;background:#121c34;border:2px solid #2a3a5e;border-top:10px solid #2be3ca;border-radius:16px;padding:36px 44px}
.col.r{border-top-color:#ff6b6b}.col h3{font-size:50px;font-weight:900;margin-bottom:26px;color:#2be3ca}.col.r h3{color:#ff8f8f}
.col li{font-size:52px;margin-bottom:20px}.col.r li:before{background:#ff6b6b}
.stats{display:flex;gap:34px;margin-top:56px}.stat{flex:1;background:#121c34;border:2px solid #2a3a5e;border-top:10px solid #ffc049;border-radius:16px;padding:34px 36px}
.stat .n{font-size:112px;font-weight:900;color:#ffc049;letter-spacing:-3px;line-height:1.05}.stat .n small{font-size:46px;margin-left:8px}.stat p{font-size:44px;font-weight:700;line-height:1.3;margin-top:14px}
.big3{font-size:330px;font-weight:900;color:#ffc049;letter-spacing:-10px;line-height:.95}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:34px;margin-top:56px}.g{display:flex;align-items:center;gap:30px;background:#121c34;border:2px solid #2a3a5e;border-radius:16px;padding:40px 40px}
.chk{flex:none;width:96px;height:96px;border-radius:14px;background:#2be3ca;color:#06201c;font-size:70px;font-weight:900;display:flex;align-items:center;justify-content:center}
.g h3{font-size:68px;font-weight:900}
.sum{margin-top:46px}.s{display:flex;align-items:center;background:#121c34;border:2px solid #2a3a5e;border-left:14px solid #ffc049;border-radius:14px;padding:18px 40px;margin-bottom:16px;font-size:56px;font-weight:900}
.s small{width:430px;color:#ffc049;font-size:50px;font-weight:700}
.disc{position:absolute;left:0;right:0;bottom:78px;text-align:center}.disc span{display:inline-block;background:rgba(0,0,0,.6);color:#ffd678;font-size:28px;padding:10px 26px;border-radius:10px}
@font-face{font-family:D;src:url(${DOH})}
body.cover .bg{opacity:1;filter:brightness(1.12) saturate(1.25)}
body.cover .shade{position:absolute;inset:0;background:linear-gradient(90deg,rgba(5,8,18,.82) 0%,rgba(5,8,18,.55) 45%,rgba(5,8,18,0) 75%)}
body.cover .wrap{top:60px}
.ctag{display:inline-block;font-weight:900;font-size:40px;color:#fff;padding:8px 24px;border-radius:12px;margin-bottom:16px}
.ctag.g{background:#16a34a}.ctag.r{background:#dc2626}
.dh{font-family:D;line-height:1.08;-webkit-text-stroke:16px #000;paint-order:stroke fill;text-shadow:6px 10px 0 rgba(0,0,0,.45)}
.dh.y{color:#ffdd00;font-size:170px;margin-top:28px}.dh.w{color:#fff;font-size:170px}
.dh.b{color:#78c8ff;font-size:84px;-webkit-text-stroke:12px #000;margin-top:22px}
.cline{font-weight:900;font-size:40px;color:#fff;margin-top:34px;-webkit-text-stroke:8px #000;paint-order:stroke fill}
.tcard{position:absolute;right:30px;top:120px;width:560px;height:700px;background:#fff;padding:16px;transform:rotate(5deg);box-shadow:14px 20px 40px rgba(0,0,0,.6)}
.tcard img{width:100%;height:100%;object-fit:cover}
`;
const EXTRA=`
.vs{display:flex;gap:40px;margin-top:46px;align-items:stretch}
.vbox{flex:1;border-radius:18px;padding:44px 46px;position:relative;min-height:470px}
.vbox.net{background:#1a2238;border:3px dashed #56658a}
.vbox.real{background:#2a1218;border:4px solid #ff4d4d;box-shadow:0 0 40px rgba(255,77,77,.35)}
.vbox .lab{font-size:44px;font-weight:900;color:#9aa6c2;margin-bottom:18px}.vbox.real .lab{color:#ff8f8f}
.vbox .q{font-size:78px;font-weight:900;line-height:1.25}
.vbox.net .q{color:#c8d0e1;text-decoration:line-through;text-decoration-color:#ff4d4d;text-decoration-thickness:8px}
.vbox .s2{font-size:48px;font-weight:700;color:#c8d0e1;margin-top:18px;line-height:1.35}
.stamp{position:absolute;right:26px;top:-34px;background:#ff3b3b;color:#fff;font-weight:900;font-size:40px;padding:8px 22px;border-radius:10px;transform:rotate(6deg);box-shadow:0 6px 16px rgba(0,0,0,.5)}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:12px;margin-top:40px;width:1060px}
.cal div{height:84px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:900}
.cal .h{height:46px;background:none;color:#7d89a6;font-size:28px}
.cal .x{background:#1a2238;color:#4a5677;position:relative}.cal .x:after{content:'';position:absolute;left:22%;right:22%;top:50%;height:4px;background:#4a5677;transform:rotate(-20deg)}
.cal .o{background:#2be3ca;color:#06201c;box-shadow:0 0 26px rgba(43,227,202,.6)}
.side{position:absolute;right:0;top:250px;width:560px}
.addr{margin-top:44px;background:#f6f2e8;color:#1b2333;border-radius:18px;padding:34px 44px;width:1180px;box-shadow:0 14px 40px rgba(0,0,0,.5)}
.addr .r{display:flex;align-items:baseline;border-bottom:2px dashed #cbbf9f;padding:14px 0}.addr .r:last-child{border:0}
.addr .k{width:220px;font-size:34px;font-weight:700;color:#8a7a55}.addr .v{font-size:52px;font-weight:900}
.addr .v.hl{background:#ffe066;padding:0 12px;border-radius:6px}
.slots{display:flex;gap:18px;margin-top:56px;align-items:flex-end}
.slot{flex:1;border-radius:16px;padding:30px 20px;text-align:center;font-size:50px;font-weight:900;background:#121c34;border:3px solid #2be3ca}
.slot small{display:block;font-size:32px;font-weight:700;color:#9aa6c2;margin-top:10px}
.slot.best{background:#2be3ca;color:#06201c;transform:translateY(-20px)}.slot.best small{color:#06201c}
.slot.off{background:repeating-linear-gradient(45deg,#141b2e,#141b2e 14px,#1b2440 14px,#1b2440 28px);border:3px dashed #4a5677;color:#6b7799;flex:1.3}
.steps{margin-top:40px}.st{display:flex;align-items:center;gap:30px;background:#121c34;border:2px solid #2a3a5e;border-radius:14px;padding:16px 30px;margin-bottom:14px;font-size:48px;font-weight:900}
.st .no{flex:none;width:70px;height:70px;border-radius:50%;background:#ffc049;color:#1b1400;font-size:42px;display:flex;align-items:center;justify-content:center}
.st.key{border:4px solid #ff4d4d;background:#2a1218}.st.key .no{background:#ff4d4d;color:#fff}
.st small{font-size:34px;font-weight:700;color:#9aa6c2;margin-left:16px}
.alert{margin-top:50px;background:#2a1218;border:4px solid #ff4d4d;border-radius:18px;padding:40px 50px;font-size:72px;font-weight:900;line-height:1.3}
.alert small{display:block;font-size:46px;font-weight:700;color:#ffb3b3;margin-top:10px}
.who{display:flex;gap:30px;margin-top:44px}.who div{flex:1;border-radius:16px;padding:36px 40px;font-size:60px;font-weight:900}
.who .ok{background:#0f2e2a;border:3px solid #2be3ca}.who .ok b{color:#2be3ca}
.who .ng{background:#1a2238;border:3px solid #56658a}.who .ng b{color:#ff8f8f}
.who small{display:block;font-size:42px;line-height:1.3;font-weight:700;color:#c8d0e1;margin-top:8px}
.tcard .stp{position:absolute;left:-40px;bottom:40px;background:#ff3b3b;color:#fff;font-family:N;font-weight:900;font-size:48px;padding:10px 26px;border-radius:12px;transform:rotate(-8deg);box-shadow:0 8px 20px rgba(0,0,0,.5)}
.s.key{border-left-color:#ff4d4d;background:#2a1218}.s.key small{color:#ff8f8f}
.shot{position:absolute;right:0;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 18px 50px rgba(0,0,0,.6);border:3px solid #dfe5ef}
.shot .bar{background:#e9edf3;color:#4a5568;font-size:22px;font-weight:700;padding:7px 16px;display:flex;align-items:center;gap:8px;white-space:nowrap}
.shot .bar i{width:13px;height:13px;border-radius:50%;background:#ff5f57;display:inline-block}.shot .bar i+i{background:#febc2e}.shot .bar i+i+i{background:#28c840;margin-right:8px}
.shot img{display:block;width:100%}
.shot.flow{position:relative;right:auto;flex:none}
.lt{width:800px}.lt h1{font-size:92px}.lt li{font-size:54px}
.official{position:absolute;right:0;top:0;background:#ffc049;color:#1b1400;font-weight:900;font-size:30px;padding:8px 20px;border-radius:10px}
.phone{position:absolute;right:40px;top:84px;width:524px;height:862px;background:#111;border-radius:64px;padding:18px;box-shadow:0 30px 70px rgba(0,0,0,.7),0 0 0 3px #3a3f4b inset,0 0 0 2px #555}
.phone .scr{width:100%;height:100%;border-radius:48px;overflow:hidden;background:#fff;position:relative}
.phone .scr img{width:100%;display:block}
.phone .notch{position:absolute;left:50%;top:24px;transform:translateX(-50%);width:120px;height:32px;background:#111;border-radius:18px;z-index:2}
.phone .src{display:none;text-align:center;font-size:24px;color:#9aa6c2;font-weight:700}
.callout{position:absolute;background:#ffc049;color:#1b1400;font-weight:900;font-size:36px;padding:10px 22px;border-radius:12px;box-shadow:0 8px 20px rgba(0,0,0,.45);white-space:nowrap}
.callout:after{content:'';position:absolute;right:-22px;top:50%;transform:translateY(-50%);border:12px solid transparent;border-left-color:#ffc049}
.phone.v{width:476px;height:902px;top:48px;right:30px;border-radius:60px}
.phone.v .scr{border-radius:46px;background:#000}
.sticker{position:absolute;left:276px;top:770px;background:#16a34a;color:#fff;font-weight:900;font-size:28px;padding:26px 26px;border-radius:44px;box-shadow:0 6px 16px rgba(0,0,0,.45);white-space:nowrap;z-index:3}
.hb{position:absolute;left:0;top:110px;width:1120px}
.hb .k{font-weight:900;font-size:136px;line-height:1.12;letter-spacing:-4px}
.hb .k em{color:#ffc049}
.hb .tag{display:inline-block;margin-top:44px;font-size:54px;font-weight:900;padding:14px 34px;border-radius:16px;background:#18233e;border:3px solid #2be3ca;color:#2be3ca}
.hb .tag.r{border-color:#ff4d4d;color:#ff8f8f;background:#2a1218}
.phone.v .scr img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}
.recl{position:absolute;right:0;top:0;background:#16a34a;color:#fff;font-weight:900;font-size:30px;padding:8px 20px;border-radius:10px}
.vs2{display:flex;gap:50px;margin-top:150px}
.vs2 div{flex:1;border-radius:24px;padding:100px 50px;text-align:center}
.vs2 .n{background:#1a2238;border:4px dashed #56658a}.vs2 .n b{color:#8b95ad;text-decoration:line-through;text-decoration-color:#ff4d4d;text-decoration-thickness:10px}
.vs2 .y{background:#2a1218;border:5px solid #ff4d4d;box-shadow:0 0 50px rgba(255,77,77,.4)}
.vs2 small{display:block;font-size:46px;font-weight:700;color:#9aa6c2;margin-bottom:24px}.vs2 .y small{color:#ff8f8f}
.vs2 b{font-size:120px;font-weight:900;line-height:1.15}
.big2{display:flex;gap:60px;margin-top:90px}.big2 div{flex:1;background:#121c34;border:2px solid #2a3a5e;border-top:14px solid #ffc049;border-radius:22px;padding:50px;text-align:center}
.big2 .n{font-size:200px;font-weight:900;color:#ffc049;letter-spacing:-6px;line-height:1}.big2 .n small{font-size:80px}
.big2 p{font-size:60px;font-weight:900;margin-top:20px}
.flow5{display:flex;align-items:center;gap:14px;margin-top:190px}
.flow5 div{flex:1;background:#121c34;border:3px solid #2a3a5e;border-radius:22px;padding:70px 10px;text-align:center;font-size:72px;font-weight:900;line-height:1.2}
.flow5 div i{display:block;font-size:56px;color:#ffc049;margin-bottom:14px}
.flow5 div.key{border-color:#ff4d4d;background:#2a1218}.flow5 div.key i{color:#ff8f8f}
.flow5 span{font-size:50px;color:#56658a;font-weight:900}
.sum2 div{font-size:104px;font-weight:900;margin-top:50px;padding-left:40px;border-left:16px solid #ffc049;line-height:1.15}
.sum2 div.key{border-left-color:#ff4d4d}.sum2 em{color:#ffc049}.sum2 div.key em{color:#ff8f8f}
body:not(.cover){background:#f4efe6;background-image:radial-gradient(#e0d5c1 1.6px,transparent 1.6px);background-size:30px 30px;color:#15202b}
body:not(.cover) .bg{display:none}
body:not(.cover):before{content:'';position:absolute;left:0;top:0;bottom:0;width:18px;background:#e4572e}
body:not(.cover) .badge{background:#15202b;color:#ffd23f}
body:not(.cover) em{color:#e4572e}
body:not(.cover) .foot{color:#8a7f6e;border-top-color:#d9cfbd}body:not(.cover) .foot .ch{color:#0f9d74}
.hb .tag{background:#fff;border:3px solid #15202b;color:#15202b}
.hb .tag.r{background:#e4572e;border-color:#e4572e;color:#fff}
.recl{box-shadow:0 4px 10px rgba(0,0,0,.15)}
.pic{position:absolute;border-radius:26px;overflow:hidden;box-shadow:0 16px 36px rgba(60,40,10,.25);border:6px solid #fff;background:#fff}
.pic img{width:100%;height:100%;object-fit:cover;display:block}
.pic .pc{position:absolute;left:14px;bottom:12px;background:rgba(0,0,0,.55);color:#fff;font-size:22px;font-weight:700;padding:4px 12px;border-radius:8px}
.vs2 .n{background:#fff;border:4px dashed #b9ae9a}.vs2 .n b{color:#a39884}
.vs2 .y{background:#fff;border:6px solid #e4572e;box-shadow:0 14px 36px rgba(228,87,46,.25)}.vs2 .y small{color:#e4572e}.vs2 .n small{color:#8a7f6e}
.vs2 .y b{color:#15202b}
.big2 div{background:#fff;border:none;border-top:14px solid #e4572e;box-shadow:0 12px 30px rgba(60,40,10,.15)}.big2 .n{color:#e4572e}.big2 p{color:#15202b}
.flow5 div{background:#fff;border:3px solid #d9cfbd;color:#15202b}.flow5 div i{color:#e4572e}.flow5 div.key{background:#e4572e;border-color:#e4572e;color:#fff}.flow5 div.key i{color:#ffd23f}.flow5 span{color:#b9ae9a}
.sum2 div{border-left-color:#15202b;color:#15202b}.sum2 div.key{border-left-color:#e4572e}.sum2 em{color:#e4572e}.sum2 div.key em{color:#e4572e}
.hb .k em,body:not(.cover) .hb .k em{color:#e4572e}
.big2 .n,.big2 .n *{background:none!important;border:none!important;box-shadow:none!important;padding:0!important}.big2 .n{font-size:170px!important}
body:not(.cover) .disc span{background:#15202b;color:#ffd23f}
.phone{box-shadow:0 30px 60px rgba(40,30,10,.35),0 0 0 3px #3a3f4b inset}
.cv{position:absolute;left:0;top:30px;width:1160px}
.cv .t{display:inline-block;font-weight:900;font-size:42px;padding:10px 26px;border-radius:12px;margin-right:14px}
.cv .t.k{background:#15202b;color:#ffd23f}.cv .t.o{background:#e4572e;color:#fff}
.cv .d1,.cv .d2{font-family:D;line-height:1.05;letter-spacing:-2px}
.cv .d1{font-size:176px;color:#15202b;margin-top:60px}
.cv .d2{font-size:176px;color:#e4572e}
.cv .d3{display:inline-block;margin-top:40px;font-weight:900;font-size:70px;color:#15202b;background:linear-gradient(transparent 55%,#ffd23f 55%);padding:0 8px}
.cstamp{position:absolute;right:330px;top:600px;background:#e4572e;color:#fff;font-weight:900;font-size:58px;padding:16px 34px;border-radius:16px;transform:rotate(-10deg);box-shadow:0 12px 28px rgba(0,0,0,.35);border:5px solid #fff;z-index:5}
.cal2{position:absolute;left:0;top:230px;width:1000px;background:#fff;border-radius:26px;box-shadow:0 16px 36px rgba(60,40,10,.2);padding:26px 34px 30px}
.cal2 .hd{display:flex;justify-content:space-between;align-items:center;font-size:44px;font-weight:900;margin-bottom:12px}
.cal2 .hd span{font-size:30px;color:#8a7f6e;font-weight:700}
.cal2 .cg{display:grid;grid-template-columns:repeat(7,1fr);gap:8px}
.cal2 .cg div{height:66px;display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:900;border-radius:12px;position:relative}
.cal2 .cg .w{height:44px;font-size:26px;color:#8a7f6e}.cal2 .cg .w.su{color:#e4572e}.cal2 .cg .w.sa{color:#2b6cb0}
.cal2 .cg .x{background:#efe9df;color:#c3b9a8}
.cal2 .cg .x:after{content:'';position:absolute;bottom:4px;font-size:15px;font-weight:700;color:#b5aa96}
.cal2 .cg .o{background:#e4572e;color:#fff;box-shadow:0 0 0 6px #ffd23f,0 10px 24px rgba(228,87,46,.45);transform:scale(1.08)}
.cal2 .cn{margin-top:18px;font-size:30px;font-weight:700;color:#8a7f6e}
.cal2 .cn b{color:#e4572e}
.route{position:absolute;right:0;top:300px;width:640px;display:flex;flex-direction:column;align-items:center;gap:22px}
.route .pt{width:100%;text-align:center;background:#121c34;border:3px solid #56658a;border-radius:18px;padding:30px;font-size:50px;font-weight:900;line-height:1.25}
.route .pt.g{border-color:#2be3ca;color:#2be3ca;box-shadow:0 0 30px rgba(43,227,202,.35)}.route .ar{font-size:46px;font-weight:900;color:#ffc049}
`;const card=(p,kw,pos='')=>`<div class="card a" data-kw="${kw}" style="${pos}"><img src="${img(p)}"></div>`;
const SRC='게이트웨이 면세점 공식 페이지(픽업·FAQ) · 2026.11.28 확인';
const cal=()=>{let h='<div class="cal a" data-kw="달력">'+['월','화','수','목','금','토','일'].map(d=>`<div class="h">${d}</div>`).join('');
 /* 2026-11-01은 일요일 */ h+='<div class="h"></div>'.repeat(6);
 for(let d=1;d<=30;d++) h+=`<div class="${d>=29?'o pop':'x'}">${d}</div>`; return h+'</div>';};
const shot=(f,kw,st,cap='게이트웨이 면세점 공식 픽업 페이지')=>`<div class="shot a${st.includes('relative')?' flow':''}" data-kw="${kw}" style="${st}"><div class="bar"><i></i><i></i><i></i>🔒 trip.yeoteuk.co.kr/pickup · ${cap}</div><img src="${img('src/shots_hl/'+f+'.png')}"></div>`;
const OFF='<div class="official a" data-kw="^">공식 페이지 캡처</div>';

const phone=(f,kw,st='')=>`<div class="phone a" data-kw="${kw}" style="${st}"><div class="notch"></div><div class="scr"><img src="${img('src/mobile/'+f+'.png')}"></div><div class="src">trip.yeoteuk.co.kr/pickup</div></div>`;

const phoneV=(kw)=>`<div class="phone v a" data-kw="${kw}"><div class="notch"></div><div class="scr"></div></div>`;
const SAMPLE=[
{n:'v06',b:'배송지',src:SRC,h:`<div class="official a" data-kw="^" style="background:#16a34a;color:#fff">📱 직접 녹화한 실제 화면</div><div class="lt"><h1 class="a" data-kw="^">배송지는<br>[면세점이 아님]</h1><ul><li class="a" data-kw="스시도코로">すし処慎一 건물</li><li class="a" data-kw="그대로">주소·전화 그대로</li><li class="a" data-kw="수령인은">수령인 = 여권 영문</li><li class="a" data-kw="착불과">[선결제] · 착불 ✕</li></ul></div>`+phoneV('픽업 장소가')+`<div class="callout a" data-kw="픽업 장소가" style="right:560px;top:195px">픽업 장소 아님</div><div class="callout a" data-kw="찾을 수 없고" style="right:560px;top:770px">본점에서만 수령</div>`},
{n:'06',b:'배송지',src:SRC,h:OFF+`<div class="lt"><h1 class="a" data-kw="^">배송지는<br>[면세점이 아님]</h1><ul><li class="a" data-kw="스시도코로">すし処慎一 건물</li><li class="a" data-kw="그대로">주소·전화 그대로</li><li class="a" data-kw="수령인은">수령인 = 여권 영문</li><li class="a" data-kw="착불과">[선결제] · 착불 ✕</li></ul></div>`+phone('m_addr','픽업 장소가')+`<div class="callout a" data-kw="픽업 장소가" style="right:600px;top:205px">픽업 장소 아님</div><div class="callout a" data-kw="찾을 수 없고" style="right:600px;top:765px">본점에서만 수령</div>`},
{n:'10',b:'꼭 확인',src:SRC,h:OFF+`<div class="lt"><h1 class="a" data-kw="^">찾는 날은<br>[신청한 하루]</h1><ul><li class="a" data-kw="14일이지만">보관 14일 ≠ 아무 날</li><li class="a" data-kw="날짜 바꾸기">변경은 하루 전까지</li><li class="a" data-kw="여권 이름과">[여권 이름] 일치</li></ul></div>`+phone('m_must','14일이지만')+`<div class="callout a" data-kw="14일이지만" style="right:600px;top:340px">신청한 날 하루뿐</div><div class="callout a" data-kw="여권 이름과" style="right:600px;top:515px">여권 이름 = 택배 이름</div>`},
];
const PV=(f,kw)=>`<div class="phone v a" data-kw="^"><div class="notch"></div><div class="scr"><img src="${img(f)}"></div></div>`;
const REC='<div class="recl a" data-kw="^">📱 직접 녹화한 실제 화면</div>';
const CAP='<div class="recl a" data-kw="^" style="background:#ffc049;color:#1b1400">공식 페이지 화면</div>';
const H=(k,tag,r)=>`<div class="hb"><div class="k a" data-kw="^">${k}</div>${tag?`<div class="tag${r?' r':''} a" data-kw="${tag[1]}">${tag[0]}</div>`:''}</div>`;
const P=(f,st,cap='참고 이미지')=>`<div class="pic a" data-kw="^" style="${st}"><img src="${img('src/ph/'+f+'.jpg')}">${cap?`<div class="pc">${cap}</div>`:''}</div>`;
const PB='left:0;top:600px;width:760px;height:300px';
const S=process.env.SAMPLE?SAMPLE:[
{src:SRC+' · 메가미 클리닉 확인',h:`<div class="cv"><div class="a" data-kw="^"><span class="t k">대마도 마운자로 | 팩트체크</span><span class="t o">게이트웨이 면세점 픽업</span></div><div class="d1 a" data-kw="^">게이트웨이 수령?</div><div class="d2 a" data-kw="히타카츠">개인은 안 됩니다</div><div class="d3 a" data-kw="재개">제휴·단체 접수만 발송</div></div>`+REC+PV('rec/still/t4.0.png','^')+`<div class="cstamp pop a" data-kw="수령을">개인 신청 ✕</div>`},
{b:'팩트체크',src:'메가미 클리닉 문의 결과 · 2026.11.28',h:P('q00_0','left:0;top:80px;width:620px;height:800px','')+`<div class="vs2" style="position:absolute;left:680px;right:0;top:80px;margin:0;flex-direction:column;gap:40px"><div class="n a" data-kw="퍼졌습니다" style="padding:60px 40px"><small>인터넷에선</small><b>"누구나 OK"</b></div><div class="y a" data-kw="조건이" style="padding:60px 40px"><small>병원에 확인해 보니</small><b>단체 접수만</b></div></div>`},
{b:'지금 상황',src:SRC,h:REC+`<div class="hb" style="top:70px"><div class="k a" data-kw="^" style="font-size:120px">11월은 [29·30일]만</div></div>`+(()=>{let g=['일','월','화','수','목','금','토'].map((d,i)=>`<div class="w${i==0?' su':i==6?' sa':''}">${d}</div>`).join('');for(let d=1;d<=30;d++)g+=`<div class="${d>=29?'o pop a':'x'}"${d>=29?' data-kw="29일과"':''}>${d}</div>`;return `<div class="cal2 a" data-kw="달력"><div class="hd">2026년 11월 <span>픽업 신청 달력</span></div><div class="cg">${g}</div><div class="cn">1~28일 <b>마감</b> · 취소가 나오면 다시 열림</div></div>`})()+PV('rec/still/t28.5.png','달력')},
{b:'공식 서비스',src:SRC,h:REC+H('맡아 뒀다가<br>[본점에서 전달]',['여권만 보여 주면','여권을'])+P('q09_0',PB,'')+PV('rec/still/t0.5.png','서비스')},
{b:'의약품',src:'게이트웨이 면세점 공식 FAQ · 2026.11.28 확인',h:CAP+H('처방약<br>[냉장 보관] OK',["보냉백 챙기기","챙기시고"],1)+P('q03_1',PB,'')+PV('src/mobile/m_faq_med.png','자주 묻는')},
{b:'배송지',src:SRC,h:REC+H('배송지는<br>[면세점이 아님]',['すし処慎一','스시도코로'])+P('q04_0',PB)+PV('rec/still/t4.0.png','픽업 장소가')},
{b:'받는 곳',src:SRC,h:REC+H('히타카츠 본점<br>[도보 3~5분]',['매일 10~16시','오전'])+P('q05_2',PB)+PV('rec/still/t10.5.png','국제여객터미널')},
{b:'비용·기간',src:SRC,h:P('q06_0','left:0;top:80px;width:640px;height:800px','')+`<div class="big2" style="position:absolute;left:700px;right:0;top:80px;margin:0;flex-direction:column;gap:40px"><div class="a" data-kw="1개당" style="padding:40px"><div class="n">2,000<small>엔</small></div><p>1개당 · 현금</p></div><div class="a" data-kw="14일" style="padding:40px"><div class="n">14<small>일</small></div><p>보관 기간</p></div></div>`},
{b:'픽업 시간',src:SRC,h:REC+H('시간대는<br>[세 칸]',['냉장은 10~11시','냉장 택배라면'])+P('q05_1',PB)+PV('rec/still/t31.5.png','픽업 시간대는')},
{b:'꼭 확인',src:SRC,h:REC+H('찾는 날은<br>[신청한 하루]',['여권 이름 일치','여권 이름과'],1)+P('q07_2',PB,'')+PV('rec/still/t37.5.png','14일이지만')},
{b:'가장 중요',src:'메가미 클리닉 문의 결과 · 게이트웨이 공식 FAQ · 2026.11.28',h:CAP+H('개인 신청 ✕<br>[단체 접수만]',['주문 전 병원 확인','주문하시기'],1)+P('q00_2',PB,'')+PV('src/mobile/m_faq_hosp.png','공식 자주')},
{b:'신청 순서',src:SRC,h:P('q10_0','left:0;right:0;top:80px;height:300px','')+`<div class="flow5" style="margin-top:400px"><div class="a" data-kw="첫째"><i>1</i>픽업<br>신청</div><span>›</span><div class="key a" data-kw="둘째"><i>2</i>병원<br>확인</div><span>›</span><div class="a" data-kw="셋째"><i>3</i>주소<br>입력</div><span>›</span><div class="a" data-kw="넷째"><i>4</i>배송일<br>지정</div><span>›</span><div class="a" data-kw="다섯째"><i>5</i>본점<br>수령</div></div>`},
{b:'정리',src:SRC+' · 메가미 클리닉 확인',h:P('q11_0','right:0;top:80px;width:620px;height:780px','')+`<div class="sum2" style="margin-top:40px"><div class="a" data-kw="멈췄고">히타카츠 영업소 <em>중단</em></div><div class="a" data-kw="대신">게이트웨이 <em>2,000엔</em></div><div class="a" data-kw="하루">찾는 날 <em>하루</em></div><div class="key a" data-kw="가장 중요한">개인 ✕ <em>단체만</em></div></div><div class="disc a" data-kw="고정 댓글"><span>Note 공식 페이지·병원 문의 기준(11/28) · 의학적 조언 아님 · 처방·용량은 의사와 상의</span></div>`},
];
(async()=>{fs.mkdirSync('slides',{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const [i,s] of S.entries()){const n=s.n?'mock_'+s.n:String(i+1).padStart(2,'0');
 const html=`<html><head><style>${css}${EXTRA}</style></head><body class="${s.cover?'cover':''}"><div class="bg"></div>${s.cover?'<div class="shade"></div>':''}<div class="wrap">${s.b?`<span class="badge">${s.b}</span>`:''}${Y(s.h)}</div><div class="foot"><span>${s.src}</span><span><span class="ch">이라도시 | 재테크 일상</span>&nbsp;&nbsp; ${s.n||n} / 13</span></div></body></html>`;
 fs.writeFileSync(`slides/${n}.html`,html);await p.setContent(html,{waitUntil:'load'});await p.screenshot({path:`slides/${n}.png`});}
await b.close()})();
