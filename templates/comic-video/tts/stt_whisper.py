"""Whisper(로컬, 무료) 받아쓰기 점검: 숫자는 화면 대본(disp)의 수와, 글자는 숫자를 뺀 한글끼리 비교
python3 stt_whisper.py [번호들]"""
import difflib, json, os, re, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel


def nums(s):
    s = s.replace(',', '')
    s = re.sub(r'(\d+)만 ?(\d+)천', lambda m: str(int(m[1]) * 10000 + int(m[2]) * 1000), s)
    s = re.sub(r'(\d+)만 ?(\d+)(?=원)', lambda m: str(int(m[1]) * 10000 + int(m[2])), s)
    s = re.sub(r'(\d+)천', lambda m: str(int(m[1]) * 1000), s)
    return re.findall(r'\d+(?:\.\d)?', s)
D = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(f'{D}/pieces.json'))
M = WhisperModel(os.environ.get('WM', 'large-v3-turbo'), device='cpu', compute_type='int8', cpu_threads=4)
han = lambda s: re.sub(r'[^가-힣]', '', re.sub(r'\d[\d,.]*\s*(만|천|억)?', '', s))
ids = [int(x) for x in sys.argv[1:]] or range(len(P))
for i in ids:
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{D}/n/{i:03d}.wav', '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout
    audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    segs, _ = M.transcribe(audio, language='ko', beam_size=5, vad_filter=False)
    hyp = ''.join(s.text for s in segs).strip()
    a, b = nums(P[i]['disp']), nums(hyp)
    r = difflib.SequenceMatcher(None, han(P[i]['disp']), han(hyp)).ratio()
    flag = 'OK' if a == b and r >= 0.93 else 'CHECK'
    print(f"{i} {flag} {r:.3f} num={'=' if a == b else f'{a}≠{b}'} | {hyp}", flush=True)
