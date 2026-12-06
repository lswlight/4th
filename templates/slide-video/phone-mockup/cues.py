# 장별 길이와 요소 등장 시각(초)을 cues.json 으로. 음성 받아쓰기(words.json)가 있으면 그 시각을, 없으면 글자 위치 비율로 추정한다.
import json,os,re
d=json.load(open('narration.json'))
words=json.load(open('words.json')) if os.path.exists('words.json') else None   # [{slide, start, end, words:[{w,s,e}]}]
out={}
for i,s in enumerate(d):
    n=f'{i+1:02d}'
    html=open(f'slides/{n}.html').read()
    kws=re.findall(r'data-kw="([^"]*)"',html)
    if words:
        seg=words[i];D=seg['dur'];ws=seg['words']
        def find(kw):
            k=kw.replace(' ','').replace(',','')
            acc='';idx=[]
            for j,w in enumerate(ws):
                acc+=w['w'].replace(' ','').replace(',','');idx.append((len(acc),w['s']))
            p=acc.find(k)
            if p<0: return None
            for L,t in idx:
                if L>p: return t
    else:
        D=len(s['text'].replace(' ',''))/5.2+0.8
        t=s['text']
        def find(kw):
            p=t.find(kw)
            return None if p<0 else 0.35+p/len(t)*(D-0.8)
    m={}
    prev=0.15
    for kw in kws:
        if kw=='^': m[kw]=0.15; continue
        v=find(kw)
        if v is None: v=prev+0.6; print('키워드 못 찾음',n,kw)
        m[kw]=max(0.15,v-0.15); prev=m[kw]
    out[n]={'D':round(D,3),'cue':m}
json.dump(out,open('cues.json','w'),ensure_ascii=False,indent=1)
print({k:v['D'] for k,v in out.items()})
