"""그림마다 얼굴 위치 찾기: python3 faces.py → faces.json {그림: [[x0,y0,x1,y1], ...]} (0~1 비율)"""
import base64, json, os, subprocess, sys, time, tempfile
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__))
IMG = f'{D}/../img'
OUT = f'{D}/faces.json'
URL = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent'
Q = ('Find every human HEAD in this image (main characters, people seen from the side or behind, small background people). '
     'Give a TIGHT box around the head only: from the top of the hair to the chin, ear to ear. Never include shoulders, torso or body. '
     'Return JSON only: a list of {"label": "...", "box_2d": [ymin, xmin, ymax, xmax]} normalized to 0-1000. Return [] if there are no people.')


def detect(name):
    td = tempfile.mkdtemp(); jp = f'{td}/a.jpg'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{IMG}/{name}.png', '-q:v', '3', jp], check=True)
    b = base64.b64encode(open(jp, 'rb').read()).decode()
    json.dump({"contents": [{"parts": [{"inline_data": {"mime_type": "image/jpeg", "data": b}}, {"text": Q}]}],
               "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}, open(f'{td}/b.json', 'w'))
    for _ in range(6):
        r = subprocess.run(['curl', '-s', '-m', '90', URL, '-H', 'x-goog-api-key: ' + os.environ.get('GEMINI_API_KEY', 'dummy'), '-H', 'Content-Type: application/json',
                            '-d', f'@{td}/b.json'], capture_output=True, text=True).stdout
        try:
            items = json.loads(json.loads(r)['candidates'][0]['content']['parts'][0]['text'])
            return name, [[x0 / 1000, y0 / 1000, x1 / 1000, y1 / 1000] for y0, x0, y1, x1 in (it['box_2d'] for it in items)]
        except Exception:
            time.sleep(8)
    return name, None


if __name__ == '__main__':
    have = json.load(open(OUT)) if os.path.exists(OUT) else {}
    names = sys.argv[1:] or sorted(f[:-4] for f in os.listdir(IMG) if f.endswith('.png'))
    names = [n for n in names if n not in have or sys.argv[1:]]
    with ThreadPoolExecutor(3) as ex:
        for n, boxes in ex.map(detect, names):
            print(n, 'FAIL' if boxes is None else len(boxes), flush=True)
            if boxes is not None: have[n] = boxes
    json.dump(have, open(OUT, 'w'), indent=0)
