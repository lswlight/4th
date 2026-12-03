import json,re,difflib
W=json.load(open('rec/words.json'))
lines=open('script_v3.txt').read().split('\n')
sc=[];cur=None
for l in lines:
    m=re.match(r'▶ 화면 (\d+)',l)
    if m: cur=int(m.group(1));continue
    if cur and l.strip(): sc.append((cur,l.strip()))
norm=lambda s:re.sub(r'[^가-힣A-Za-z0-9]','',s)
S='';Ssc=[]
for n,t in sc:
    t=norm(t);S+=t;Ssc+=[n]*len(t)
T='';Tw=[]
for i,(w,a,b) in enumerate(W):
    t=norm(w);T+=t;Tw+=[i]*len(t)
sm=difflib.SequenceMatcher(None,S,T,autojunk=False)
first={}
for a,b,size in sm.get_matching_blocks():
    for k in range(size):
        n=Ssc[a+k]
        if n not in first and size>=4: first[n]=Tw[b+k]
print({n:(first[n],W[first[n]][0],W[first[n]][1]) for n in sorted(first)})
json.dump({n:W[first[n]][1] for n in sorted(first)},open('video/scene_start.json','w'))
