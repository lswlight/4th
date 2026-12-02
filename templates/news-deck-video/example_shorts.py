# 롱폼 음성·장표로 세로 쇼츠(1080x1920) 만들기 (크레딧 0). 사용: python3 example_shorts.py
# PIECES 만 바꾼다: 쓸 음성 파일·구간(받아쓰기 쉼 자리)·상단 제목·문장별 장표와 자막
import subprocess, json, os
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR = 44100
GAP = 0.3

def load(f):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f, '-f', 's16le', '-ar', str(SR), '-ac', '1', '-'])
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

# (음성 파일, 시작, 끝, 상단 제목, [(문장 시작, 장표, 자막)])  시각은 음성 파일 기준
PIECES = [
  ('audio/n01.mp3', 1.95, 13.2, '워런 버핏 별세', [
    (1.95, 'slide_01', '‘오마하의 현인’<br><b>워런 버핏</b>이<br>세상을 떠났습니다'),
    (6.75, 'slide_01', '향년 <b>96세</b>,<br>평화롭게 별세'),
  ]),
  ('audio/n05.mp3', 0.0, 22.3, '1달러가 5만 5천 달러로', [
    (0.0,  'slide_05', '그 결과는<br>숫자가 말해 줍니다'),
    (3.1,  'slide_05', '1965년 버크셔에 넣은 <b>1달러</b><br>→ 2024년 <b>5만 5천 달러</b>'),
    (10.6, 'slide_05', '같은 기간 미국 대표 지수는<br><b>391달러</b>'),
    (16.0, 'slide_05', '해마다 <b>20%</b> 가까이<br><b>60년</b> 동안'),
  ]),
  ('audio/n11.mp3', 0.0, 21.35, '마지막 메시지', [
    (0.0,  'slide_10', '기부와 함께 남긴<br>추수감사절 메시지가<br>마지막 인사가 됐습니다'),
    (5.65, 'slide_11', '“친절은<br><b>복리</b>로 늘어난다”'),
    (8.15, 'slide_11', '“찰리와 내가 산 그 무엇보다<br>더 좋은 <b>수익률</b>로”'),
    (13.2, 'slide_11', '평생 복리를 말해 온<br>투자자다운 마지막 문장'),
    (18.4, 'slide_11', '삼가 고인의<br><b>명복을 빕니다</b>'),
  ]),
]

# 1) 음성 이어 붙이기 + 화면 상태 시간표
audio, states, t = [], [], 0.0
for f, a, b, title, sents in PIECES:
    x = load(f)[int(a * SR):int(b * SR)].copy()
    n = int(0.015 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    for k, (s, slide, sub) in enumerate(sents):
        st = t + (s - a)
        en = t + ((sents[k + 1][0] - a) if k + 1 < len(sents) else (b - a) + GAP)
        states.append(dict(start=st, dur=en - st, title=title, slide=slide, sub=sub))
    audio += [x, np.zeros(int(GAP * SR), np.float32)]
    t += (b - a) + GAP
tail = 1.0
audio.append(np.zeros(int(tail * SR), np.float32)); states[-1]['dur'] += tail; T = t + tail
os.makedirs('shorts', exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', 'shorts/voice.wav'],
               input=np.concatenate(audio).tobytes(), check=True)

# 2) 화면 HTML (상태마다 한 장)
css = '''
:root{--navy:#0b1426;--gold:#e5bd72;--ink:#f4f1ea;--mute:#9aa8c0}
*{margin:0;padding:0;box-sizing:border-box}
body{background:var(--navy)}
section{position:relative;width:1080px;height:1920px;overflow:hidden;
  background:radial-gradient(ellipse at 50% 35%,#16244a 0%,var(--navy) 70%)}
.top{position:absolute;left:0;top:150px;width:1080px;text-align:center}
.chip{display:inline-block;background:var(--gold);color:var(--navy);font:900 46px 'Noto Sans KR';padding:6px 28px;border-radius:10px}
.title{margin-top:26px;color:var(--ink);font:900 92px/1.12 'Noto Serif KR';letter-spacing:-2px;padding:0 50px}
.slide{position:absolute;left:0;top:520px;width:1080px;height:608px;background-size:cover;
  border-top:6px solid var(--gold);border-bottom:6px solid var(--gold)}
.sub{position:absolute;left:50px;top:1200px;width:980px;text-align:center;color:var(--ink);
  font:800 70px/1.32 'Noto Sans KR';letter-spacing:-1.5px;word-break:keep-all}
.sub b{color:var(--gold);font-weight:900}
.foot{position:absolute;left:0;top:1600px;width:1080px;text-align:center;color:var(--mute);font:500 30px 'Noto Sans KR'}
'''
secs = []
for s in states:
    foot = '정보 제공용 · 매수·매도 권유 아님' if s['slide'] == 'slide_05' else ''
    secs.append(f'''<section><div class="top"><span class="chip">1930 – 2026</span><div class="title">{s['title']}</div></div>
<div class="slide" style="background-image:url(../out/{s['slide']}.png)"></div>
<div class="sub">{s['sub']}</div><div class="foot">{foot}</div></section>''')
html = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;800;900&family=Noto+Serif+KR:wght@900&display=block" rel="stylesheet">
<style>{css}</style></head><body>{''.join(secs)}</body></html>'''
open('shorts/frames.html', 'w').write(html)
json.dump(states, open('shorts/states.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['node', '-e', '''
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto('file://' + path.resolve('shorts/frames.html'), { waitUntil: 'networkidle' }); await pg.evaluate(() => document.fonts.ready);
  const s = await pg.$$('section'); for (let i = 0; i < s.length; i++) await s[i].screenshot({ path: 'shorts/f' + String(i).padStart(2, '0') + '.png' });
  await b.close(); })();'''], check=True)

# 3) 영상: 상태별 이미지 이어 붙이기 + 음성 + 낮은 BGM
with open('shorts/list.txt', 'w') as f:
    for i, s in enumerate(states):
        f.write(f"file 'f{i:02d}.png'\nduration {s['dur']:.3f}\n")
    f.write(f"file 'f{len(states)-1:02d}.png'\n")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'shorts/list.txt',
                '-i', 'shorts/voice.wav', '-stream_loop', '-1', '-i', 'bgm.m4a',
                '-filter_complex', f"[0:v]fps=30,format=yuv420p[v];[2:a]volume=0.10,atrim=0:{T:.3f},afade=t=out:st={T-2:.3f}:d=2[m];"
                                   f"[1:a]aresample=48000,pan=stereo|c0=c0|c1=c0[vo];[vo][m]amix=inputs=2:duration=first:normalize=0[a]",
                '-map', '[v]', '-map', '[a]', '-t', f'{T:.3f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart',
                'out/buffett_shorts.mp4'], check=True)
print('done out/buffett_shorts.mp4', round(T, 1), 's')
