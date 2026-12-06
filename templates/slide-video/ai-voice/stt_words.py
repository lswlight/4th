"""이라도시 AI음성 받아쓰기 (faster-whisper medium, 단어 시각). 사용: python3 stt_words.py rec/p1.mp3 rec/p2.mp3 ...
→ 같은 이름의 _words.json([단어, 시작, 끝]) · _words.txt(문장 시각). 오디오는 ffmpeg로 풀어서 넣는다
(faster-whisper 1.2 + av 19 조합은 파일 경로를 주면 'metadata_errors' 오류가 난다)."""
import sys,json,subprocess,numpy as np
from faster_whisper import WhisperModel
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
m=WhisperModel('medium',device='cpu',compute_type='int8')
for f in sys.argv[1:]:
    segs,_=m.transcribe(load(f),language='ko',word_timestamps=True,beam_size=5)
    W=[];T=[]
    for s in segs:
        T.append(f'[{s.start:7.2f}-{s.end:7.2f}] {s.text.strip()}')
        for w in s.words: W.append([w.word.strip(),w.start,w.end])
    b=f.rsplit('.',1)[0]
    json.dump(W,open(b+'_words.json','w'),ensure_ascii=False); open(b+'_words.txt','w').write('\n'.join(T))
    print(f,'done',flush=True)
