// 장면 HTML → 30fps 영상 (단계마다 15프레임 애니메이션, 나머지는 정지 프레임 반복)
const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
const FPS=30, AN=15;
(async()=>{
 const TL=JSON.parse(fs.readFileSync('timeline.json'));
 const only=process.argv[2]?process.argv[2].split(','):null;
 const outf=process.argv[3]||'../out/video.mp4';
 const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate',String(FPS),'-i','-',
   '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-profile:v','high','-r',String(FPS),outf],{stdio:['pipe','inherit','inherit']});
 const W=buf=>new Promise(r=>{ if(ff.stdin.write(buf)) r(); else ff.stdin.once('drain',r); });
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
 let total=0;
 for(const sc of TL){ if(only&&!only.includes(sc.id))continue;
  await p.goto('file://'+__dirname+'/s/'+sc.id+'.html');await p.evaluate(()=>document.fonts.ready);
  await p.waitForTimeout(150);
  const st=sc.steps.map(x=>Math.round(x*FPS)); let made=0;
  for(let k=0;k<st.length;k++){
   const end=k+1<st.length?st[k+1]:sc.frames; let n=end-made; if(n<=0)continue;
   const na=Math.min(AN,n); let last;
   for(let f=0;f<na;f++){ await p.evaluate(([k,q])=>setState(k,q),[k,(f+1)/na]);
     last=await p.screenshot({type:'jpeg',quality:92}); await W(last); }
   for(let f=na;f<n;f++) await W(last);
   made+=n;
  }
  total+=made; process.stdout.write(`${sc.id} ${made}f  (${(total/FPS).toFixed(0)}s)\n`);
 }
 await b.close(); ff.stdin.end(); ff.on('close',c=>console.log('done',c));
})();
