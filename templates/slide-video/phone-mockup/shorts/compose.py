# 쇼츠 합치기: 장면 영상 이어 붙이기 + 자막 PNG 얹기 + 본편 음성 구간 → shorts/gateway_shorts_v3.mp4
import json,subprocess,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
P=json.load(open('shorts/out3/plan.json'));A,D,CAP=P['A'],P['D'],P['CAP']
F=os.path.expanduser('~/.cache/slide-video/fonts/NotoSansKR-900.ttf')
# 자막 PNG
js="""const {chromium}=require('playwright');const fs=require('fs');const caps=JSON.parse(process.argv[2]);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:260}});
for(const [i,t] of caps.entries()){await p.setContent(`<html><head><style>@font-face{font-family:N;src:url(data:font/ttf;base64,${fs.readFileSync('"""+F+"""').toString('base64')})}
body{margin:0;width:1080px;height:260px;display:flex;align-items:center;justify-content:center;background:transparent}
div{font-family:N;font-size:54px;line-height:1.32;color:#fff;text-align:center;background:rgba(21,32,43,.88);padding:18px 34px;border-radius:22px;max-width:980px}</style></head><body><div>${t}</div></body></html>`);
await p.screenshot({path:`shorts/out3/cap${i}.png`,omitBackground:true});}await b.close()})();"""
open('shorts/out3/cap.js','w').write(js)
subprocess.run(['node','shorts/out3/cap.js',json.dumps([c[3] for c in CAP],ensure_ascii=False)],check=True)
# 장면 이어 붙이기
open('shorts/out3/l.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(len(D))))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','shorts/out3/l.txt','-c','copy','shorts/out3/v.mp4'],check=True)
# 음성: 구간 잘라 잇고 끝에 무음
fl=[];ins=['-i','tts/final_audio.wav']
for k,(s,e) in enumerate(A): fl.append(f"[0:a]atrim={s}:{e},asetpts=N/SR/TB,afade=t=in:d=0.05,afade=t=out:st={e-s-0.08:.3f}:d=0.08[a{k}]")
ins+=['-i','tts/cta.wav'];fl.append(f'[1:a]aresample=48000,adelay={int(0.3*1000)}|{int(0.3*1000)}[cta]');fl.append(''.join(f'[a{k}]' for k in range(len(A)))+'[cta]'+f'concat=n={len(A)+1}:v=0:a=1,apad[aud]')
T=sum(D)
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fl),'-map','[aud]','-t',f'{T}','shorts/out3/a.wav'],check=True)
# 자막 얹기 (장면 시작 누적)
st=[sum(D[:i]) for i in range(len(D))];args=['-i','shorts/out3/v.mp4','-i','shorts/out3/a.wav'];flt='[0:v]'
for j,(sc,a,b,_) in enumerate(CAP):
    args+=['-i',f'shorts/out3/cap{j}.png'];t0,t1=st[sc]+a,st[sc]+b
    flt+=f"[{j+2}:v]overlay=0:1440:enable='between(t,{t0:.2f},{t1:.2f})'"+(f'[v{j}];[v{j}]' if j<len(CAP)-1 else '[vo]')
subprocess.run(['ffmpeg','-v','error','-y',*args,'-filter_complex',flt,'-map','[vo]','-map','1:a','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-profile:v','high','-c:a','aac','-b:a','192k','-t',f'{T}','-movflags','+faststart','shorts/gateway_shorts_v3.mp4'],check=True)
print('shorts',round(T,2))
