"""장면별 AI음성 ai/sNN.mp3 받아쓰기(faster-whisper small, 단어 시각) → stt.json"""
import json,subprocess,numpy as np,sys
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8')
d=json.load(open('narr.json'));out={}
for i,o in enumerate(d):
    f=f'ai/s{i:02d}.mp3'
    pcm=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
    a=np.frombuffer(pcm,np.float32)
    segs,_=m.transcribe(a,language='ko',word_timestamps=True,initial_prompt='숫자는 한글 발음으로 적는다.')
    ws=[];txt=''
    for s in segs:
        txt+=s.text
        for w in s.words: ws.append([round(w.start,2),round(w.end,2),w.word])
    out[i]=dict(text=txt.strip(),words=ws,dur=len(a)/16000)
    print(i,txt.strip(),flush=True)
json.dump(out,open('stt.json','w'),ensure_ascii=False)
