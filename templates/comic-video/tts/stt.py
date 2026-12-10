"""받아쓰기 점검: python3 stt.py [번호들] → 대본(read)과 다른 곳만 출력"""
import base64, difflib, json, os, re, subprocess, sys, time, tempfile
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(f'{D}/pieces.json'))
URL = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent'
Q = '이 한국어 음성을 들리는 음절 그대로 한글로만 받아써. 수와 금액도 빠뜨리지 말고 들리는 소리 그대로 한글로 적어(예: 이백이십만 원, 삼 점 삼 퍼센트). 아라비아 숫자나 영어는 쓰지 마. 문장부호 없이 받아쓴 것만 출력.'


def stt(path):
    td = tempfile.mkdtemp()
    mp3 = f'{td}/a.mp3'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-b:a', '96k', mp3], check=True)
    b = base64.b64encode(open(mp3, 'rb').read()).decode()
    json.dump({"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mpeg", "data": b}}, {"text": Q}]}],
               "generationConfig": {"temperature": 0.2}}, open(f'{td}/b.json', 'w'))
    for _ in range(6):
        r = subprocess.run(['curl', '-s', '-m', '60', URL, '-H', 'x-goog-api-key: dummy', '-H', 'Content-Type: application/json',
                            '-d', f'@{td}/b.json'], capture_output=True, text=True).stdout
        try:
            return json.loads(r)['candidates'][0]['content']['parts'][0]['text']
        except Exception:
            time.sleep(5)
    return ''


norm = lambda s: re.sub('[^가-힣]', '', s)


def one(i):
    ref, hyp = norm(P[i]['read']), norm(stt(f'{D}/n/{i:03d}.wav'))
    sm = difflib.SequenceMatcher(None, ref, hyp)
    diffs = [(ref[max(0, a - 4):b + 4], hyp[max(0, c - 4):d + 4]) for op, a, b, c, d in sm.get_opcodes() if op != 'equal']
    return f"{i} {sm.ratio():.3f} " + (' | '.join(f'[{x}→{y}]' for x, y in diffs) or 'OK')


if __name__ == "__main__":
  ids = [int(x) for x in sys.argv[1:]] or range(len(P))
  with ThreadPoolExecutor(2) as ex:
    for r in ex.map(one, ids):
        print(r, flush=True)
