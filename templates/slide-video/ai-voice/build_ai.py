# 이라도시 AI음성 파트(rec/p1.mp3, p2.mp3 …)를 자르지 않고 이어 붙이고, 고정 엔딩 CTA를 넣어
# video/voice_edit.wav 와 video/timeline.json(장면 시작·끝, 자막 문장 시각)을 만든다.
# 실행 위치: media/<편>/   준비물: voice_script.txt(▶ 화면 N 표시), rec/pN.mp3, rec/pN_words.json(stt_words.py)
#           video/disp.py (음성용 한글 숫자 → 화면 자막 숫자 바꾸기 표, disp_example.py 참고)
# 환경변수: CTA_BEFORE = 이 말로 시작하는 문장 바로 앞에 CTA를 넣는다(없으면 마지막 문장 앞)
#          CTA_END = 장면 번호. 주면 CTA를 음성 맨 끝(그 장면, 보통 엔딩 장표)에 붙인다. 그 장면의 대본 줄은 음성에 없어도 된다
#          NO_CTA=1 = CTA를 넣지 않는다(롱폼을 파트로 나눠 만들 때 마지막 파트가 아닌 파트)
#          CTA = CTA wav 경로(기본: 이 폴더의 ending_cta_ai.wav)
import json,re,difflib,subprocess,sys,os,glob
HERE=os.path.dirname(os.path.abspath(__file__))
CTA_WAV=os.environ.get('CTA',os.path.join(HERE,'ending_cta_ai.wav'))
CTA_BEFORE=os.environ.get('CTA_BEFORE','지금까지 이라도시')
sys.path.insert(0,'video')
try: from disp import disp
except ImportError: disp=lambda s:s
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
parts=sorted(glob.glob('rec/p[0-9]*.mp3'),key=lambda f:int(re.findall(r'\d+',os.path.basename(f))[0]))
os.makedirs('video',exist_ok=True)
# 파트 이어 붙이기 (44.1kHz 모노, 자르거나 속도 바꾸지 않음)
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y']+sum([['-i',p] for p in parts],[])+['-filter_complex',
  ''.join(f'[{i}:a]aresample=44100,aformat=channel_layouts=mono[a{i}];' for i in range(len(parts)))+''.join(f'[a{i}]' for i in range(len(parts)))+f'concat=n={len(parts)}:v=0:a=1[o]',
  '-map','[o]','rec/full_raw.wav'],check=True)
W=[];off=0
for p in parts:
    for w,a,b in json.load(open(p.rsplit('.',1)[0]+'_words.json')): W.append([w,a+off,b+off])
    off+=dur(p)
TOTAL0=dur('rec/full_raw.wav')
# 대본 문장
sc=[];cur=None
for l in open('voice_script.txt').read().split('\n'):
    m=re.match(r'▶ 화면 (\d+)',l)
    if m: cur=int(m.group(1));continue
    if cur and l.strip():
        for s in re.split(r'(?<=[.?!])\s+',l.strip()):
            if s: sc.append((cur,s))
norm=lambda s:re.sub(r'[^가-힣A-Za-z0-9]','',s)
S='';Si=[]
for i,(n,t) in enumerate(sc): t=norm(t);S+=t;Si+=[i]*len(t)
T='';Tw=[]
for i,(w,a,b) in enumerate(W): t=norm(w);T+=t;Tw+=[i]*len(t)
mp={}
for a,b,size in difflib.SequenceMatcher(None,S,T,autojunk=False).get_matching_blocks():
    for k in range(size): mp[a+k]=Tw[b+k]
first={};last={}
for pos,i in enumerate(Si):
    if pos in mp: first.setdefault(i,mp[pos]);last[i]=mp[pos]
segs=[]
for i,(n,t) in enumerate(sc):
    if i not in first: print('맞는 음성 없음:',n,t);continue
    segs.append({'sc':n,'na':W[first[i]][1],'nb':W[last[i]][2],'sub':disp(t)})
# 엔딩 CTA: 앞 0.3초 · 뒤 0.45초 쉼
PRE,POST=0.3,0.45;CTA=dur(CTA_WAV);shift=PRE+CTA+POST
NOCTA=bool(os.environ.get('NO_CTA'))
if NOCTA:
    k=len(segs);cut=TOTAL0;csc=None;shift=0
elif os.environ.get('CTA_END'):
    k=len(segs);cut=min(TOTAL0,segs[-1]['nb']+0.5);csc=int(os.environ['CTA_END'])
else:
    ks=[i for i,s in enumerate(segs) if s['sub'].startswith(CTA_BEFORE)]
    k=ks[-1] if ks else len(segs)-1
    cut=(segs[k-1]['nb']+segs[k]['na'])/2;csc=segs[k]['sc']
for s in segs[k:]: s['na']+=shift;s['nb']+=shift
if not NOCTA: segs.insert(k,{'sc':csc,'na':cut+PRE,'nb':cut+PRE+CTA,'sub':'구독과 좋아요 부탁드립니다','cta':1})
TOTAL=TOTAL0+shift
pad=max(0,1.5-(TOTAL-segs[-1]['nb']));TOTAL+=pad     # 마지막 문장 뒤 1초 넘게 여유
# 장면 시작 = 그 장면 첫 단어 0.25초 앞
st={}
for s in segs: st.setdefault(s['sc'],max(0,s['na']-0.25))
st[min(st)]=0.0
ns=sorted(st);en={n:(st[ns[j+1]] if j+1<len(ns) else TOTAL) for j,n in enumerate(ns)}
json.dump({'segs':segs,'sc_start':st,'sc_end':en,'total':TOTAL},open('video/timeline.json','w'),ensure_ascii=False,indent=0)
if NOCTA: subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i','rec/full_raw.wav','-af',f'apad=pad_dur={pad+0.01},atrim=0:{TOTAL:.3f},loudnorm=I=-16:TP=-1.5:LRA=11','-ar','44100','video/voice_edit.wav'],check=True)
else: subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i','rec/full_raw.wav','-i',CTA_WAV,'-filter_complex',
 f'[0:a]asplit[x][y];[x]atrim=0:{cut:.3f},asetpts=N/SR/TB[a];[y]atrim={cut:.3f},asetpts=N/SR/TB[c];'
 f'[1:a]aresample=44100,aformat=channel_layouts=mono,loudnorm=I=-16:TP=-1.5,adelay={int(PRE*1000)},apad=pad_dur={POST}[e];'
 f'[a][e][c]concat=n=3:v=0:a=1,apad=pad_dur={pad+0.01},atrim=0:{TOTAL:.3f},loudnorm=I=-16:TP=-1.5:LRA=11[o]','-map','[o]','-ar','44100','video/voice_edit.wav'],check=True)
print('장면 시작',{n:round(st[n],1) for n in ns});print('전체',round(TOTAL,1),'초 · 자막',len(segs),'줄 · CTA 위치',round(cut,2))
