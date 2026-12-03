import json,subprocess,re
T=json.load(open('video/timeline.json'));segs=T['segs']
def ts(x): h=int(x//3600);m=int(x%3600//60);s=x%60;return f'{h}:{m:02d}:{s:05.2f}'
def wrap(t,w=38):
    if len(t)<=w: return t
    words=t.split(' ');best=None
    for i in range(1,len(words)):
        l=' '.join(words[:i]);r=' '.join(words[i:]);d=abs(len(l)-len(r))
        if best is None or d<best[0]: best=(d,l,r)
    return best[1]+r'\N'+best[2]
def split2(t):
    m=[x.end() for x in re.finditer(r'[,.] ',t)]
    if m:
        k=min(m,key=lambda p:abs(p-len(t)/2));return [t[:k].strip(),t[k:].strip()]
    w=t.split(' ');h=len(w)//2;return [' '.join(w[:h]),' '.join(w[h:])]
ev=[]
for i,s in enumerate(segs):
    a=s['na'];b=s['nb']
    if i+1<len(segs): b=min(b+0.3,segs[i+1]['na'])
    t=s['sub'].replace('"','"')
    t=re.sub(r'\.$','',t)
    if len(t)>58:
        p=split2(t);mid=a+(b-a)*len(p[0])/len(t)
        ev+= [(a,mid,p[0]),(mid,b,p[1])]
    else: ev.append((a,b,t))
H="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Noto Sans KR Black,50,&H00FFFFFF,&H00FFFFFF,&H00161616,&H64000000,0,0,0,0,100,100,0,0,1,2,0,2,100,100,22,1
Style: N,Noto Sans KR,34,&H00FFFFFF,&H00FFFFFF,&H00000000,&H50000000,1,0,0,0,100,100,0,0,3,14,0,8,200,200,40,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
L=[f'Dialogue: 0,{ts(a)},{ts(b)},S,,0,0,0,,{wrap(t)}' for a,b,t in ev]
d0=T['sc_start']['21']
#L.append(f'Dialogue: 0,{ts(d0)},{ts(T["total"])},N,,0,0,0,,Note. 여러 후기·보도·병원 공지를 조사해 정리한 내용이며 의학적 조언이 아닙니다\\N가격·규정은 수시로 바뀌니 출발 전 병원 공지와 관세청 안내를 꼭 확인하세요')
open('video/subs.ass','w').write(H+'\n'.join(L)+'\n')
open('video/sc/list.txt','w').write(''.join(f"file '{n:02d}.mp4'\n" for n in range(1,23)))
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-safe','0','-i','video/sc/list.txt','-i','video/voice_edit.wav',
 '-vf','scale=1680:945,pad=1920:1080:120:0:color=0xf6f4ef,drawbox=x=0:y=945:w=1920:h=135:color=0x161616:t=fill,subtitles=video/subs.ass:fontsdir=/root/.cache/slide-video/fonts','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','20','-profile:v','high','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','video/mj_update_full_v8.mp4'],check=True)
print(len(ev))
