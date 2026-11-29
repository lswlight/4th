# 최종 음성 받아쓰기(tts/stt_final.json)로 장별 시작·길이·단어 시각 → words.json
import json
st=json.load(open('tts/stt_final.json'))
W=[(w[0],w[1],w[2].strip()) for s in st for w in s['words']]
heads=['안녕하세요','그러자인터넷에는','먼저지금상황부터','이서비스는일본','의약품에대해서는','여기서가장많이','택배를실제로','보관비는택배','픽업시간','그리고많이들','다시한번강조','그러면신청순서','오늘내용을정리']
norm=lambda s:s.replace(' ','').replace(',','').replace('.','')
flat='';idx=[]
for i,(s,e,w) in enumerate(W):
    for ch in norm(w): flat+=ch;idx.append(i)
starts=[]
for h in heads:
    p=flat.find(norm(h),idx and 0 if not starts else flat.find('',0))
    # 순서대로 찾기
    p=flat.find(norm(h), starts[-1][1] if starts else 0)
    assert p>=0,h
    starts.append((W[idx[p]][0],p))
T=[0.0]+[max(0,s-0.35) for s,_ in starts[1:]]
END=W[-1][1]+1.6
out=[]
for k in range(13):
    a=T[k];b=T[k+1] if k<12 else END
    ws=[{'w':w,'s':round(s-a,3),'e':round(e-a,3)} for s,e,w in W if a<=s<b]
    out.append({'slide':k+1,'start':round(a,3),'dur':round(b-a,3),'words':ws})
json.dump(out,open('words.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['slide'],o['start'],o['dur'],' '.join(x['w'] for x in o['words'][:4]))
