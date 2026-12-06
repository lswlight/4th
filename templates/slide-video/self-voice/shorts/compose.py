import json,subprocess
meta=json.load(open('shorts/st/meta.json'))
# 장면별 음성 구간(본편 voice_edit.wav 기준)과 꼬리 무음
A=[[(24.39,31.91),(36.75,46.82)],[(56.0,67.5)],[(667.9,673.55)],[(93.35,101.75)]]
TAIL=[0.3,0.3,0.4,2.2]
CAP=[(0,0.0,7.4,'그런데 바로 어제와 오늘, 12월 1일과 2일 사이에\\N상황이 크게 바뀌었습니다'),(0,7.5,13.8,'한국어로 예약을 받던 일본 병원들이\\N하나둘 접수를 멈추고'),(0,13.8,17.6,'이미 받은 주문까지 취소하기 시작했습니다'),
(1,0,6.1,'그래서 항공권과 호텔비까지 전부 넣어서'),(1,6.1,11.5,'지금 가도 정말 이득이 남는지 계산해 봤습니다'),
(2,0,5.65,'그런데 비행기로 가면 10mg부터는\\N이야기가 완전히 달라집니다'),
(3,0,3.8,'끝까지 보시면 지금 맞고 계신 용량 기준으로'),(3,3.8,8.4,'가는 게 나은지 바로 판단하실 수 있도록\\N정리했습니다')]
D=[sum(b-a for a,b in A[i])+TAIL[i] for i in range(4)]
XF=0.25
def run(c): subprocess.run(c,check=True)
for i,ts in enumerate(meta):
    S=len(ts);cmd=['ffmpeg','-nostdin','-loglevel','error','-y']
    durs=[(ts[k+1] if k+1<S else D[i])-ts[k] for k in range(S)]
    for k in range(S): cmd+=['-loop','1','-framerate','30','-t',f'{durs[k]+(XF if k<S-1 else 0):.3f}','-i',f'shorts/st/{i}_{k}.png']
    fc='';last='[0:v]'
    for k in range(1,S): fc+=f'{last}[{k}:v]xfade=transition=fade:duration={XF}:offset={max(0.01,ts[k]-XF):.3f}[v{k}];';last=f'[v{k}]'
    fc+=f'{last}format=yuv420p,trim=duration={D[i]:.3f}[o]'
    run(cmd+['-filter_complex',fc,'-map','[o]','-r','30','-c:v','libx264','-preset','veryfast','-crf','18',f'shorts/s{i}.mp4'])
open('shorts/l.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(4)))
# audio
fl=[];n=0;labels=''
for i in range(4):
    for a,b in A[i]:
        fl.append(f"[0:a]atrim={a}:{b},asetpts=N/SR/TB,afade=t=in:d=0.04,afade=t=out:st={b-a-0.06:.3f}:d=0.06[a{n}]");labels+=f'[a{n}]';n+=1
    fl.append(f"anullsrc=r=48000:cl=mono,atrim=0:{TAIL[i]}[z{i}]");labels+=f'[z{i}]';n+=0
T=sum(D)
fl.append(labels+f'concat=n={labels.count("[")}:v=0:a=1[v]')
fl.append(f"[1:a]aformat=channel_layouts=mono,volume=0.10,atrim=0:{T},afade=t=in:d=1,afade=t=out:st={T-2}:d=2[m];[v][m]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5[out]")
run(['ffmpeg','-nostdin','-loglevel','error','-y','-i','video/voice_edit.wav','-i','video/bgm.mp3','-filter_complex',';'.join(fl),'-map','[out]','-ar','48000','shorts/a.wav'])
st=[sum(D[:i]) for i in range(4)]
ts=lambda x:f'0:{int(x//60):02d}:{x%60:05.2f}'
ass="""[Script Info]
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Noto Sans KR Black,54,&H00FFFFFF,&H00FFFFFF,&H28161616,&H28161616,0,0,0,0,100,100,0,0,3,18,0,8,60,60,1400,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+''.join(f'Dialogue: 0,{ts(st[s]+a)},{ts(st[s]+b)},S,,0,0,0,,{t}\n' for s,a,b,t in CAP)
open('shorts/subs.ass','w').write(ass)
run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-safe','0','-i','shorts/l.txt','-i','shorts/a.wav','-vf','subtitles=shorts/subs.ass:fontsdir=/root/.cache/slide-video/fonts','-map','0:v','-map','1:a','-c:v','libx264','-crf','19','-preset','medium','-profile:v','high','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',f'{T:.2f}','-movflags','+faststart','shorts/mj_update_shorts_v1.mp4'])
print('T',round(T,1))
