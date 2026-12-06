import json,re,difflib
W=json.load(open('rec/words.json'))
segs=[]
for l in open('rec/words.txt'):
    m=re.match(r'\[\s*([\d.]+)-\s*([\d.]+)\]\s*(.*)',l)
    if m: segs.append([float(m.group(1)),float(m.group(2)),m.group(3).strip()])
txt=open('script_v3.txt').read()
txt=re.sub(r'▶ 화면[^\n]*','\n',txt).replace('Mounjaro','마운자로').replace('Zepbound','젭바운드')
keep=lambda c:re.match(r'[가-힣A-Za-z0-9]',c)
S='';Spos=[]
for i,c in enumerate(txt):
    if keep(c): S+=c;Spos.append(i)
T='';Tseg=[]
for si,(a,b,t) in enumerate(segs):
    for c in t:
        if keep(c): T+=c;Tseg.append(si)
sm=difflib.SequenceMatcher(None,S,T,autojunk=False)
t2s={}
for a,b,n in sm.get_matching_blocks():
    for k in range(n): t2s[b+k]=a+k
out=[]
for si,(a,b,t) in enumerate(segs):
    idx=[t2s[j] for j,s in enumerate(Tseg) if s==si and j in t2s]
    nt=len(re.sub(r'[^가-힣A-Za-z0-9]','',t))
    sub=t;src='stt'
    if idx and len(idx)>=0.75*nt:
        lo,hi=min(idx),max(idx)
        cand=txt[Spos[lo]:Spos[hi]+1].replace('\n',' ').strip()
        r=difflib.SequenceMatcher(None,re.sub(r'\W','',cand),re.sub(r'\W','',t)).ratio()
        if r>0.8 and len(cand)<len(t)*1.4: sub=cand;src='scr'
    out.append(dict(a=a,b=b,stt=t,sub=sub,src=src))
json.dump(out,open('video/subs.json','w'),ensure_ascii=False,indent=0)
for i,o in enumerate(out):
    if o['src']=='stt': print(i,round(o['a'],1),o['sub'])
print(sum(o['src']=='scr' for o in out),len(out))
