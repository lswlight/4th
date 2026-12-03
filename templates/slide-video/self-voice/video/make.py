import json,subprocess,os,textwrap
T=json.load(open('video/timeline.json'));segs=T['segs']
st={int(k):v for k,v in T['sc_start'].items()};en={int(k):v for k,v in T['sc_end'].items()}
meta={int(k):v for k,v in json.load(open('video/st/meta.json')).items()}
os.makedirs('video/sc',exist_ok=True)
XF=0.3
def run(c): subprocess.run(c,check=True)
for n in range(1,23):
    S=meta[n];a,b=st[n],en[n];D=b-a
    subs=[s for s in segs if s['sc']==n]
    if n==1: reveals=[0.0]; S=1; first=meta[1]-1
    else:
        first=0
        reveals=[0.0]+[max(0.6,subs[min(len(subs)-1,round(k*len(subs)*0.45/S))]['na']-a) for k in range(1,S)]
        if S>1: reveals[1]=min(reveals[1],2.5)
        for k in range(1,S): reveals[k]=max(reveals[k],reveals[k-1]+0.8)
    if os.environ.get('ONLY') and str(n)!=os.environ['ONLY']: continue
    nn=f'{n:02d}';cmd=['ffmpeg','-nostdin','-loglevel','error','-y']
    durs=[(reveals[k+1] if k+1<S else D)-reveals[k] for k in range(S)]
    for k in range(S):
        cmd+=['-loop','1','-framerate','30','-t',f'{durs[k]+(XF if k<S-1 else 0):.3f}','-i',f'video/st/{nn}_{k+first}.png']
    fc='';last='[0:v]'
    for k in range(1,S):
        fc+=f'{last}[{k}:v]xfade=transition=fade:duration={XF}:offset={reveals[k]:.3f}[v{k}];';last=f'[v{k}]'
    fc+=f'{last}format=yuv420p,trim=duration={D:.3f}[o]'
    run(cmd+['-filter_complex',fc,'-map','[o]','-r','30','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',f'video/sc/{nn}.mp4'])
    print(n,round(D,1),S,flush=True)
