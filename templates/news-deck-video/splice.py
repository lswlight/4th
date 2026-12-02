"""AI 음성 손보기 (크레딧 0). 다시 녹음하지 않고 고칠 수 있는 것은 여기서 고친다.

  python3 splice.py words n02.mp3
      단어 시각과 쉼(무음) 구간을 출력한다. 자를 자리는 반드시 '쉼' 안에서 고른다.

  python3 splice.py join 출력.mp3 A.mp3:0:5.85 B.mp3:6.55:14.62 A.mp3:15.05:
      여러 녹음(테이크)에서 문장 단위로 잘라 잇는다. 끝을 비우면 파일 끝까지.
      두 번째 조각부터 첫 조각 음량에 맞추고, 이음새마다 20ms 페이드를 넣는다.

  python3 splice.py pause 입력.mp3 출력.mp3 26.15:0.5 [18.1:0.45 ...]
      그 시각(쉼 안)에 무음을 끼워 넣는다. "문장 사이를 0.5초 더 띄워 줘"용.

규칙 (2026-12 버핏 편에서 확인)
- 단어 하나만 다른 테이크에서 가져오면 이음새가 들린다("짤린다"). 문장 단위로 바꾼다.
- 테이크가 둘 이상 있으면 문장마다 좋은 쪽을 골라 잇는다 (사용자가 들어 보고 고른다).
"""
import subprocess, sys
import numpy as np

SR = 44100


def load(f, sr=SR):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f, '-f', 's16le', '-ar', str(sr), '-ac', '1', '-'])
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def save(x, f):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k', f],
                   input=x.astype(np.float32).tobytes(), check=True)


def rms(x):
    v = x[np.abs(x) > 0.01]
    return float(np.sqrt(np.mean(v ** 2))) if len(v) else 1.0


def silences(a, sr=16000, thr=-50, min_len=0.12):
    db = np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + 160] ** 2)) + 1e-9) for i in range(0, len(a) - 160, 160)])
    runs, st = [], None
    for i, q in enumerate(db < thr):
        if q and st is None:
            st = i
        if not q and st is not None:
            if (i - st) / 100 >= min_len:
                runs.append((st / 100, i / 100))
            st = None
    return runs


def words(f):
    from faster_whisper import WhisperModel  # templates/slide-video/stt.py 와 같은 모델
    a = load(f, 16000)
    m = WhisperModel('small', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(a, language='ko', word_timestamps=True,
                           initial_prompt='숫자는 아라비아 숫자로 쓰지 말고 들리는 발음 그대로 한글로 적습니다.')
    for s in segs:
        for w in s.words:
            print(f'{w.start:7.2f} {w.end:7.2f}  {w.word.strip()}')
    print('쉼:', ', '.join(f'{a_:.2f}~{b_:.2f}' for a_, b_ in silences(a)))


def join(out, specs):
    parts = []
    for sp in specs:
        f, a, b = sp.rsplit(':', 2)
        x = load(f)
        parts.append(x[int(float(a or 0) * SR):(int(float(b) * SR) if b else len(x))].copy())
    ref = rms(parts[0])
    n = int(0.02 * SR)
    for i, p in enumerate(parts):
        if i:
            p *= ref / rms(p)
            p[:n] *= np.linspace(0, 1, n)
        if i < len(parts) - 1:
            p[-n:] *= np.linspace(1, 0, n)
    save(np.concatenate(parts), out)


def pause(src, out, specs):
    x = load(src)
    cuts = sorted((float(t), float(d)) for t, d in (s.split(':') for s in specs))
    res, last = [], 0
    for t, d in cuts:
        res += [x[last:int(t * SR)], np.zeros(int(d * SR), np.float32)]
        last = int(t * SR)
    res.append(x[last:])
    save(np.concatenate(res), out)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'words':
        words(sys.argv[2])
    elif cmd == 'join':
        join(sys.argv[2], sys.argv[3:])
    elif cmd == 'pause':
        pause(sys.argv[2], sys.argv[3], sys.argv[4:])
    else:
        print(__doc__)
