"""pieces.json 의 read 를 타입캐스트 엉클 행크(템포 1.0)로 녹음 → raw/NNN.wav, 다듬은 n/NNN.wav
python3 gen.py [번호들]  (없으면 전체, 이미 있는 건 건너뜀)"""
import json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(f'{D}/pieces.json'))
VID = 'tc_602bd4fa8cfef478f1ceef0d'  # 엉클 행크
TRIM = ('silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,'
        'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse')
LN = 'loudnorm=I=-18.5:TP=-2:LRA=11'
os.makedirs(f'{D}/raw', exist_ok=True); os.makedirs(f'{D}/n', exist_ok=True)


def one(i):
    raw, out = f'{D}/raw/{i:03d}.wav', f'{D}/n/{i:03d}.wav'
    if not os.path.exists(raw):
        body = {"voice_id": VID, "text": P[i]['read'], "model": "ssfm-v31", "language": "kor",
                "prompt": {"emotion_type": "preset", "emotion_preset": "tonedown", "emotion_intensity": 1.0},
                "output": {"audio_format": "wav", "audio_tempo": 1.0, "volume": 100}}
        jf = f'{D}/raw/{i:03d}.json'
        json.dump(body, open(jf, 'w'), ensure_ascii=False)
        for _ in range(6):
            r = subprocess.run(['curl', '-s', '-m', '120', '-X', 'POST', 'https://api.typecast.ai/v1/text-to-speech',
                                '-H', 'Content-Type: application/json', '-d', '@' + jf, '-o', raw + '.part', '-w', '%{http_code}'],
                               capture_output=True, text=True).stdout
            if r == '200':
                os.rename(raw + '.part', raw); break
            time.sleep(5)
        else:
            return f'{i} 실패 {r}'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', f'{TRIM},highpass=f=80,{LN}', '-ar', '44100', '-ac', '1', out], check=True)
    return f'{i} ok'


ids = [int(x) for x in sys.argv[1:]] or range(len(P))
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(one, ids):
        print(r, flush=True)
print('ALL DONE', flush=True)
