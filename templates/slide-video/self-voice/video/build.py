import json
segs=json.load(open('video/subs_fixed.json'))
ss={int(k):v for k,v in json.load(open('video/scene_start.json')).items()}
DUR=1120.789
sil=[tuple(map(float,l.split())) for l in open('video/sil.txt') if len(l.split())==2]
KEEP=0.55
keep=[];cur=0.0
for a,b in sil:
    if b-a>KEEP+0.1:
        ca=a+KEEP/2; cb=b-KEEP/2
        keep.append((cur,ca)); cur=cb
keep.append((cur,DUR))
CUTS=[(397.50,398.42),(1082.25,DUR)]
k2=[]
for a,b_ in keep:
    segs_=[(a,b_)]
    for ca,cb in CUTS:
        nxt=[]
        for x,y in segs_:
            if cb<=x or ca>=y: nxt.append((x,y))
            else:
                if ca>x: nxt.append((x,ca))
                if cb<y: nxt.append((cb,y))
        segs_=nxt
    k2+=segs_
keep=k2
# map
off=[];t=0.4
for a,b in keep: off.append((a,b,t)); t+=b-a
MR0=t+0.55;MA,MB=1.35,7.35
RET0=MR0+(MB-MA)+0.8;RLEN=17.02
total_audio=RET0+RLEN
def M(x):
    for a,b,o in off:
        if x<=b: return o+max(0,x-a)
    return total_audio
scene_of=lambda t:max(n for n in ss if ss[n]<=t+0.05)
segs=[s for s in segs if s['a']<1082.0]
for s in segs: s['sc']=scene_of(s['a']); s['na']=M(s['a']); s['nb']=M(s['b'])
total=total_audio+2.0
segs.append(dict(a=0,b=0,stt='',sub='그렇기 때문에 석 달 처방이 확정된 분들에게만 메리트가 있는 것 같습니다',src='retake',sc=21,na=MR0+0.15,nb=MR0+(7.1-MA)))
for a_,b_,t_ in [(0.0,5.95,'일본이 막히면서 중국 쪽으로 눈을 돌리시는 분들도 계실 겁니다'),(6.05,11.7,'이 부분은 제가 좀 더 조사해서 다음 영상에서 설명드리겠습니다'),(12.15,15.7,'도움이 되셨다면 좋아요와 구독 부탁드리겠습니다'),(15.95,16.6,'감사합니다')]:
    segs.append(dict(a=0,b=0,stt=t_,sub=t_,src='retake',sc=22,na=RET0+a_,nb=RET0+b_))
sc_start={n:(0.0 if n==1 else M(ss[n])-0.3) for n in ss}
sc_start[22]=RET0-0.35
sc_end={n:(sc_start[n+1] if n<22 else total) for n in ss}
FD=0.02
parts=';'.join(f"[0]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d={FD},afade=t=out:st={max(0,b-a-FD):.3f}:d={FD}[p{i}]" for i,(a,b) in enumerate(keep))
parts+=f';[0]atrim=0:{M(1095.70)-0.4+0.3:.3f}' if False else ''
parts+=f';[2]atrim={MA}:{MB},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=mono,afftdn=nr=22:nf=-45:tn=1,equalizer=f=13000:t=o:w=1.5:g=-12,equalizer=f=7000:t=o:w=1:g=3,equalizer=f=450:t=o:w=1:g=2,equalizer=f=150:t=o:w=1.5:g=-2.5,equalizer=f=2500:t=o:w=1.5:g=-2,afade=t=in:d=0.05,afade=t=out:st={MB-MA-0.08:.3f}:d=0.08,adelay={int(MR0*1000)}|{int(MR0*1000)}[q]'
parts+=f';[1]aresample=48000,aformat=channel_layouts=mono,lowshelf=f=120:g=-6,equalizer=f=220:t=o:w=1:g=2.5,equalizer=f=1800:t=o:w=1:g=2,highshelf=f=6000:g=-3.5,afade=t=in:d=0.05,adelay={int(RET0*1000)}|{int(RET0*1000)}[r]'
cat=''.join(f'[p{i}]' for i in range(len(keep)))+f'concat=n={len(keep)}:v=0:a=1,adelay=400|400,apad=whole_dur={total}[m];[3]aloop=loop=-1:size=2000000,atrim=0:{total},volume=0.7[rt];[m][r][q][rt]amix=inputs=4:normalize=0,apad=whole_dur={total},loudnorm=I=-16:TP=-1.5:LRA=11[out]'
open('video/afilter.txt','w').write(parts+';'+cat)
json.dump(dict(segs=segs,sc_start=sc_start,sc_end=sc_end,total=total),open('video/timeline.json','w'),ensure_ascii=False)
print('cuts',len(keep)-1,'total',round(total,1))
