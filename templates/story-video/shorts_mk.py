import os,sys,json,subprocess
os.environ['NOSUB']='1'
B='/tmp/claude-0/s/697448573607/scratchpad/ep10_coffee/build'; S='/tmp/claude-0/s/697448573607/scratchpad/ep10_coffee/shorts'
sys.path.insert(0,B); os.chdir(B)
import render as R
from PIL import Image,ImageDraw,ImageFont
FD=os.path.expanduser('~/.cache/slide-video/fonts')
DH=lambda s:ImageFont.truetype(f'{FD}/DoHyeon-Regular.ttf',s); NS=lambda s:ImageFont.truetype(f'{FD}/NotoSansKR-900.ttf',s)
W,H,VY=1080,1920,640
SN=R.SENT
def A(n): return SN[n]['s']-0.2
def E(n): return SN[n]['e']+0.3
# (audio a, b, video lo, hi, sentences, tag, hook)
SEG=[(A(14),E(14),None,None,[14],'정류장 앞 가게',True),
     (A(23),E(23),None,122.70,[23],'쉰여섯, 첫 장사',False),
     (A(25),E(26),126.34,None,[25,26],'쉰여섯, 첫 장사',False),
     (A(98),E(101),527.04,545.90,[98,99,100,101],'첫날 아침',False),
     (A(116),E(118),None,640.80,[116,117,118],'15시간 반',False),
     (A(8),E(8),42.24,45.05,[8],'1년 정산 결과는 본편에서',False)]
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
FINAL=f'{B}/final.mp4'
_h=Image.open('/tmp/claude-0/s/697448573607/scratchpad/ep10_coffee/img/38.png').convert('RGB').resize((1920,1080),Image.LANCZOS)
def HOOK(t,L):
    z=1.0+0.05*t/L; w,h=1920/z,1080/z; x=(1920-w)/2; y=(1080-h)*0.4
    return _h.crop((int(x),int(y),int(x+w),int(y+h))).resize((1920,1080),Image.LANCZOS)
parts=[];subs=[];t0=0;bounds=[]
for k,(a,b,lo,hi,ns,tag,hook) in enumerate(SEG):
    L=b-a; nf=int(round(L*30)); lo=a if lo is None else lo; hi=b if hi is None else hi
    raw=f'{S}/v{k}.mp4'
    if not os.path.exists(raw):
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p',raw],stdin=subprocess.PIPE)
        for f in range(nf):
            t=min(max(a+f/30,lo),hi)
            im=HOOK(f/30,L) if hook else R.frame(t)
            p.stdin.write(im.convert('RGB').tobytes())
        p.stdin.close(); p.wait()
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    for txt,y,s,c in [('저가커피 1년,',150,116,(255,255,255)),('진짜 남을까?',290,110,(255,221,0))]:
        fo=DH(s); x=(W-d.textlength(txt,font=fo))/2
        d.text((x+6,y+8),txt,font=fo,fill=(0,0,0,170),stroke_width=11,stroke_fill=(0,0,0,170)); d.text((x,y),txt,font=fo,fill=c,stroke_width=11,stroke_fill=(0,0,0))
    fo=NS(44); tw=d.textlength(tag,font=fo); x=(W-tw-48)/2
    d.rounded_rectangle((x,VY-100,x+tw+48,VY-28),18,fill=(225,30,60)); d.text((x+24,VY-98),tag,font=fo,fill=(255,255,255))
    fo=NS(30); txt='※ 공개 자료를 바탕으로 재구성한 가상 인물 이야기입니다'
    d.text(((W-d.textlength(txt,font=fo))/2,VY+608+18),txt,font=fo,fill=(225,225,225),stroke_width=3,stroke_fill=(0,0,0))
    ov.save(f'{S}/ov{k}.png')
    out=f'{S}/seg{k}.mov'
    ff('-i',raw,'-ss',f'{a:.3f}','-t',f'{L:.3f}','-i',FINAL,'-loop','1','-i',f'{S}/ov{k}.png',
       '-filter_complex',f"[0:v]split[a1][a2];[a1]scale=-2:1920,crop=1080:1920,boxblur=30:4,eq=brightness=-0.28[bg];[a2]scale=1080:-2[fg];[bg][fg]overlay=0:{VY}[m];[m][2:v]overlay=0:0,format=yuv420p[v];"
       f"[1:a]aresample=48000,apad,afade=t=in:d=0.05,afade=t=out:st={L-0.15:.3f}:d=0.15[au]",
       '-map','[v]','-map','[au]','-t',f'{L:.3f}','-c:v','libx264','-preset','fast','-crf','17','-c:a','pcm_s16le',out)
    for s in R.SUBS:
        if s['n'] in ns: subs.append((t0+max(s['t0']+0.05-a,0),t0+min(s['t1']-a,L),s['t']))
    parts.append(out); bounds.append(t0); t0+=L
open(f'{S}/parts.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
ff('-f','concat','-safe','0','-i',f'{S}/parts.txt','-c','copy',f'{S}/joined.mov')
def ts(x): return f'{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}'
BAD=('씨','씨는','씨가','씨의','씨에게','씨와','씨보다')
def wr(s,m=18):
    import itertools
    w=s.split(); best=None
    for nl in range(1,5):
        for cuts in itertools.combinations(range(1,len(w)),nl-1):
            L=[' '.join(w[i:j]) for i,j in zip((0,)+cuts,cuts+(len(w),))]
            if max(len(x) for x in L)>m: continue
            if any(w[c] in BAD or w[c] in ('잔을','가게였습니다','섰고,','번도','장사가') for c in cuts): continue
            pen=sum(0 if w[c-1][-1] in ',.?!' else 3 for c in cuts)
            sc=pen+max(len(x) for x in L)-min(len(x) for x in L)
            if best is None or sc<best[0]: best=(sc,L)
        if best: return best[1]
    return [s]
ass=['[Script Info]','ScriptType: v4.00+','PlayResX: 1080','PlayResY: 1920','WrapStyle: 2','','[V4+ Styles]',
 'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
 'Style: Sub,Noto Sans KR Black,58,&H00271811,&H00271811,&H00FFFFFF,&H00FFFFFF,0,0,0,0,100,100,0,0,3,18,0,8,90,90,1330,1','','[Events]',
 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
mx=0; rows=[]
for a,b,x in subs:
    L=wr(x.replace('"','').replace("'",'').rstrip('.')); mx=max(mx,len(L)); rows.append(' / '.join(L))
    ass.append(f'Dialogue: 0,{ts(a)},{ts(b)},Sub,,0,0,0,,'+'\\N'.join(L))
open(f'{S}/short.ass','w').write('\n'.join(ass)+'\n')
ff('-i',f'{S}/joined.mov','-filter_complex',f"[0:v]ass={S}/short.ass:fontsdir={FD}[v];[0:a]volume=0.8dB,alimiter=limit=0.84:level=false[au]",
   '-map','[v]','-map','[au]','-c:v','libx264','-preset','medium','-crf','20','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',f'{S}/저가커피_쇼츠.mp4')
json.dump({'bounds':bounds,'T':t0},open(f'{S}/bounds.json','w'))
print('total',round(t0,2),'maxlines',mx); print('\n'.join(rows))
