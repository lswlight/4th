"""10탄 마운자로 동네 약국 본편 조립(배경음악 없음)
    python3 render.py sections [이름…]   장(섹션)별 영상(그림·그래픽·패널, 소리 없음) → out/sec_NN.mp4
    python3 render.py cards               장 카드 → out/card_NN.mp4
    python3 render.py audio               나레이션 이어 붙이기 + 음량(−14 LUFS, TP −1.5) → out/narr.wav
    python3 render.py final               이어 붙이기 + 자막 + 소리 → out/full.mp4"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gfxlib import F, W, H, FPS, GOLD, WHITE, SUB
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(D)
OUT, TMP = f'{D}/out', f'{D}/tmp'
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
TL = json.load(open(f'{D}/timeline.json'))
XF = 0.4
FD = os.path.expanduser('~/.cache/slide-video/fonts')


def run(a): subprocess.run(a, check=True)


# ---------------- 패널(G14~G25)·화면 자막·※ 글 ----------------
LN = {c['no']: c for c in TL['lines']}


def at(no, sub=None):
    c = LN[no]
    if sub is None: return c['t0'] + (c['words'][0][0] if c['words'] else 0)
    k = c['text'].find(sub); assert k >= 0, (no, sub); return c['ct'][k]


def panel_png(path, title, rows, x0=None, x1=None, y0=130, width=620, foot=None, hi=None):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rh = 62; ph = 84 + rh * len(rows) + (56 if foot else 18)
    if x0 is None: x1 = x1 or W - 90; x0 = x1 - width
    else: x1 = x0 + width
    d.rounded_rectangle((x0, y0, x1, y0 + ph), 20, fill=(14, 20, 34, 228), outline=(255, 255, 255, 70), width=2)
    d.text((x0 + 34, y0 + 42), title, font=F(900, 40), fill=GOLD, anchor='lm')
    d.line([(x0 + 30, y0 + 80), (x1 - 30, y0 + 80)], fill=(242, 196, 90, 120), width=2)
    for k, (lab, val) in enumerate(rows):
        y = y0 + 84 + rh * k + rh / 2; big = hi is not None and k == hi
        d.text((x0 + 34, y), lab, font=F(900 if big else 700, 38 if big else 36), fill=WHITE if big else SUB, anchor='lm')
        d.text((x1 - 34, y), val, font=F(900, 44 if big else 38), fill=GOLD if big else WHITE, anchor='rm')
        if k < len(rows) - 1: d.line([(x0 + 30, y + rh / 2), (x1 - 30, y + rh / 2)], fill=(255, 255, 255, 40), width=1)
    if foot: d.text((x1 - 34, y0 + ph - 30), foot, font=F(500, 34), fill=SUB, anchor='rm')
    im.save(path); return path


def note_png(path, txt):
    """오른쪽 위 작은 ※ 글"""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = F(500, 34); w = d.textlength(txt, font=f)
    d.rounded_rectangle((W - 70 - w - 40, 50, W - 70, 120), 14, fill=(14, 20, 34, 200))
    d.text((W - 90, 85), txt, font=f, fill=(225, 228, 235), anchor='rm')
    im.save(path); return path


def cap_png(path, txt):
    """화면 자막(대본 '(화면 자막: …)'): 화면 아래쪽 작은 글, 자막 자리(y>880) 위. ' / ' 는 줄바꿈"""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = F(500, 34); ls = txt.split(' / '); lh = 48
    w = max(d.textlength(s, font=f) for s in ls); y1 = 862; y0 = y1 - lh * len(ls) - 20
    d.rounded_rectangle((W / 2 - w / 2 - 28, y0, W / 2 + w / 2 + 28, y1), 14, fill=(14, 20, 34, 205))
    for k, s in enumerate(ls): d.text((W / 2, y0 + 10 + lh * k + lh / 2), s, font=f, fill=(228, 231, 238), anchor='mm')
    im.save(path); return path


def door_img(box):
    """66 큰 약국 유리문 종이 위 '마운자로 재고 있음'을 그림(2688x1512)에 바로 써서 tmp/66_door.png"""
    im = Image.open(f'{ROOT}/images/66.png').convert('RGB'); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = box; sz = int(min((x1 - x0) / 4.3, (y1 - y0) / 3.8)); cx = (x0 + x1) / 2; cy = (y0 + y1) / 2
    for k, (t, col) in enumerate([('마운자로', (40, 46, 60)), ('재고', (200, 60, 55)), ('있음', (200, 60, 55))]):
        d.text((cx, cy + (k - 1) * sz * 1.2), t, font=F(900, sz), fill=col, anchor='mm')
    p = f'{TMP}/66_door.png'; im.save(p); return p


_OV = None


def overlays():
    global _OV
    if _OV is None: _OV = _overlays()
    return _OV


DOOR = (1482, 896, 1522, 966)  # 66 역 앞 약국 유리문 종이 안쪽(새 그림, 그림 좌표 2688x1512)


def _overlays():
    """[(그림 png, 시작, 끝)] 전체 시간 기준. 패널은 cuts_v5 '대본 화면 패널' 표의 화면·자리 그대로"""
    S = {s['scr']: s for s in TL['screens']}
    ov = []
    def on(scr, png, lead=0.5, end=None): ov.append((png, S[scr]['start'] + lead, end or S[scr]['end']))
    R, L3 = W - 90, 90
    on('42', panel_png(f'{TMP}/p_g14.png', '전용 냉장고', [('냉장고 값', '180만 원'), ('5년으로 나누면', '연 36만 원'),
                                                      ('전기료·기록계·보냉팩', '월 4만 원')], width=660, y0=160, hi=1))
    on('64', panel_png(f'{TMP}/p_g15.png', '2.5mg 한 상자', [('판매', '32만 원'), ('매입', '27만 8,066원'), ('차이', '4만 1,934원')], hi=2))
    on('67', panel_png(f'{TMP}/p_g16.png', '12월부터', [('판매', '29만 6,000원'), ('매입', '27만 8,066원'), ('차이', '1만 7,934원')],
                       x0=L3, hi=2))
    on('70', panel_png(f'{TMP}/p_g17.png', '29만 6천 원 카드 결제', [('수수료', '3,404원'), ('남는 1만 7,934원의', '약 19%')],
                       y0=70, width=640, hi=0))
    on('78', panel_png(f'{TMP}/p_g18.png', '용량별 매입 가격', [('2.5mg', '27만 8,066원'), ('5mg', '36만 9,307원'),
                                                         ('7.5·10mg', '52만 1,377원')], width=720, y0=180))
    on('79', panel_png(f'{TMP}/p_g19.png', '7.5·10mg 한 상자', [('판매', '54만 5,000원'), ('매입', '52만 1,377원'), ('차이', '2만 3,623원')], hi=2))
    on('81', panel_png(f'{TMP}/p_g20.png', '12월 마운자로 매입', [('2.5mg', '8상자'), ('5mg', '8상자'), ('7.5mg', '4상자'),
                                                           ('합계', '726만 원')], hi=3))
    on('127', panel_png(f'{TMP}/p_g21.png', '12.5mg 한 상자', [('판매', '70만 원'), ('매입', '67만 5,131원'), ('차이', '2만 4,869원')],
                        x0=L3, y0=80, hi=2))
    on('140', panel_png(f'{TMP}/p_g22.png', '5mg 한 상자를 버리면', [('폐기', '36만 9,307원'), ('÷ 한 상자 남는 돈', '2만 1,693원'),
                                                              ('= 다시 팔아야 할 양', '약 17상자')], width=740, y0=160, hi=2))
    on('147', panel_png(f'{TMP}/p_g23.png', '용량별 1년 판매', [('2.5mg', '66상자'), ('5mg', '73상자'), ('7.5mg', '52상자'),
                                                         ('10mg', '45상자'), ('12.5mg', '5상자'), ('합계', '241상자')], width=700, y0=110, hi=5))
    on('150', panel_png(f'{TMP}/p_g24.png', '만약 2.5mg·5mg 한 상자씩 버렸다면', [('1년', '−13만 원'), ('한 달', '약 −1만 원')],
                        width=760, y0=70, hi=0))
    on('165', panel_png(f'{TMP}/p_g25.png', '2.5mg 한 달 치', [('국내 약국 평균', '약 30만 원'), ('일본 일부 의원 광고', '최저 6만 원대')],
                        width=700, y0=70), end=S['165-2']['start'] - 0.05)
    # 화면 자막(배정표 16개 중 그림 화면 9개; 그래픽 화면 7개는 gfx.py 안에 그림)
    CAP = [('11', '2025년 여름'), ('33', '한 상자 = 4주분, 주사펜 4개'), ('49', '직원 근무 하루 1시간 연장 → 월 25만 원 추가'),
           ('70', '연매출 5억~10억 원 중소가맹점 우대수수료율 신용 1.15% / 체크카드는 0.9%로 조금 낮음'),
           ('89', '전문의약품은 처방받은 본인에게만 판매 / 되팔기·대리 구매 불가'), ('104', '월 판매량 9월 6상자 → 3월 28상자'),
           ('117', '9월 이후 월평균 — 일반의약품·상담 판매 이익 약 6만 원 감소 / 새 손님의 다른 구매 이익 약 3만 원'),
           ('141', '2주치 재고 약 10상자 기준 / 도매 결제는 입고한 달 말일 / 팔리면 매출이 되는 재고, 버리면 손실'),
           ('165-2', '처음 시작하는 2.5mg 기준 비교')]
    for k, (scr, txt) in enumerate(CAP): on(scr, cap_png(f'{TMP}/c_{k:02d}.png', txt), lead=0.4)
    on('173', note_png(f'{TMP}/n_173.png', '※ 의약품 처방·반입은 의료진과 관세청 안내를 따르세요'), lead=0.3)
    return ov


# ---------------- 장면 ----------------
def shot(img, out, n, k, pan=None):
    """천천히 당기기/밀기 번갈아. pan=(시작 프레임)이면 조립-14: 앞 절반 확대 → 문장 경계에서 1.4초 옆으로 이동"""
    if pan is not None:
        P, Dn = pan, int(1.4 * FPS)
        f = f"min(max((on-{P})/{Dn},0),1)"; e = f"({f})*({f})*(3-2*({f}))"
        z = f"if(lt(on,{P}),1+0.08*on/{P},1.08)"
        x = f"(iw-iw/zoom)*(0.5-0.32*{e})"; y = "(ih-ih/zoom)*0.45"
    else:
        zin = k % 2 == 0
        z0, z1 = (1.0, 1.07) if zin else (1.07, 1.0)
        cx, cy = [(0.5, 0.5), (0.45, 0.5), (0.55, 0.48), (0.5, 0.45)][k % 4]
        z = f"{z0}+({z1}-{z0})*on/{n}"; x = f"(iw-iw/zoom)*{cx}"; y = f"(ih-ih/zoom)*{cy}"
    vf = (f"scale=2688:1512:flags=lanczos,zoompan=z='{z}':x='{x}':y='{y}':d={n}:s={W}x{H}:fps={FPS},"
          f"format=yuv420p")
    run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', img, '-vf', vf, '-frames:v', str(n), '-c:v', 'libx264',
         '-preset', 'veryfast', '-crf', '16', out])


def pan_frame(x, L):
    """10초 넘는 그림 화면: 가운데에 가장 가까운 문장·쉼표 경계(±3.5초) → 이동 시작 프레임(경계 0.7초 전)"""
    if x['kind'] != '그림' or L <= 10.0: return None
    mid = x['start'] + L / 2; cand = []
    for no in x['lines']:
        c = LN[no]; cand.append(c['t0'] - 0.25)
        for i, ch in enumerate(c['text']):
            if ch in ',.' and i + 1 < len(c['text']): cand.append(c['ct'][i + 1])
    cand = [t for t in cand if abs(t - mid) <= 3.5 and x['start'] + 2 < t < x['start'] + L - 2]
    t = min(cand, key=lambda t: abs(t - mid)) if cand else mid
    PAN_LOG.append((x['scr'], x['img'], round(x['start'], 2), round(L, 2), round(t - x['start'], 2)))
    return int(round((t - 0.7 - x['start']) * FPS))


PAN_LOG = []


def section(si):
    s = TL['sections'][si]
    scr = [x for x in TL['screens'] if s['start'] - 0.01 <= x['start'] < s['end']]
    if scr[0]['start'] > s['start'] + 0.05:  # 장 카드를 넘어 이어지는 화면(7장 첫 줄 = 화면 86 그림 42)
        prev = [x for x in TL['screens'] if x['start'] < s['start']][-1]
        scr = [dict(prev, start=s['start'], scr=str(prev['scr']) + '-c')] + scr
    total = s['end'] - s['start']
    clips = []
    for j, x in enumerate(scr):
        a = x['start'] - s['start']; b = (scr[j + 1]['start'] - s['start']) if j + 1 < len(scr) else total
        L = b - a + (XF if j + 1 < len(scr) else 0); n = int(round(L * FPS))
        p = f'{TMP}/s{si:02d}_{j:02d}.mp4'
        if x['kind'] == '그래픽':
            run(['ffmpeg', '-y', '-v', 'error', '-i', f'{D}/gfx/{x["img"]}.mp4', '-vf', 'tpad=stop_mode=clone:stop_duration=2',
                 '-frames:v', str(n), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', p])
        else:
            img = door_img(DOOR) if x['img'] == '66' and DOOR else f'{ROOT}/images/{x["img"]}.png'
            shot(img, p, n, j, pan_frame(x, b - a))
        clips.append((p, n / FPS))
    vin, fc, last, off = [], [], '0:v', 0.0
    for p, _ in clips: vin += ['-i', p]
    for j in range(1, len(clips)):
        off += clips[j - 1][1] - XF
        fc.append(f'[{last}][{j}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[x{j}]'); last = f'x{j}'
    # 패널
    ov = [o for o in overlays() if s['start'] <= o[1] < s['end']]
    k0 = len(clips)
    for q, (png, a, b) in enumerate(ov):
        vin += ['-loop', '1', '-i', png]
        a -= s['start']; b -= s['start']
        fc.append(f"[{k0 + q}:v]format=rgba,fade=in:st={a:.2f}:d=0.25:alpha=1,fade=out:st={b - 0.2:.2f}:d=0.2:alpha=1[o{q}]")
        fc.append(f"[{last}][o{q}]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})':shortest=1[y{q}]"); last = f'y{q}'
    fc.append(f'[{last}]format=yuv420p[v]')
    out = f'{OUT}/sec_{si:02d}.mp4'
    run(['ffmpeg', '-y', '-v', 'error', *vin, '-filter_complex', ';'.join(fc) if fc else 'null', '-map', '[v]',
         '-t', f'{total:.3f}', '-r', str(FPS), '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out])
    got = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out],
                               capture_output=True, text=True).stdout)
    print(f'sec {si:02d} {s["name"]} 화면 {len(scr)} 길이 {total:.2f} → {got:.2f}', flush=True)
    for pl in PAN_LOG: print('  조립-14 이동', pl, flush=True)


# ---------------- 장 카드 ----------------
def cards():
    for si, s in enumerate(TL['sections']):
        if 'card' not in s: continue
        im = Image.new('RGB', (W, H), (20, 33, 61)); d = ImageDraw.Draw(im)
        name, title = s['name'], s['title']
        if title:
            d.text((W / 2, H / 2 - 80), name, font=F(700, 56), fill=(232, 168, 103), anchor='mm')
            d.rectangle(((W - 110) / 2, H / 2 - 30, (W + 110) / 2, H / 2 - 26), fill=(232, 168, 103))
            d.text((W / 2, H / 2 + 60), title, font=F(900, 104), fill=WHITE, anchor='mm')
        else:
            d.text((W / 2, H / 2), name, font=F(900, 120), fill=WHITE, anchor='mm')
        if name == '1장':
            d.text((W / 2, H - 150), '이 이야기는 전체가 가상의 내용입니다', font=F(500, 38), fill=(200, 205, 215), anchor='mm')
        png = f'{TMP}/card_{si:02d}.png'; im.save(png)
        dur = s['card'][1] - s['card'][0]
        run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', png, '-vf',
             f'fade=in:st=0:d=0.35,fade=out:st={dur - 0.4}:d=0.4,format=yuv420p', '-t', f'{dur:.3f}', '-r', str(FPS),
             '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', f'{OUT}/card_{si:02d}.mp4'])
    print('cards ok')


# ---------------- 소리 ----------------
def audio():
    SR = 48000; total = TL['total']
    import numpy as np, wave
    buf = np.zeros(int(total * SR) + SR, np.float32)
    for c in TL['lines']:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{ROOT}/{c["file"]}', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                             capture_output=True).stdout
        x = np.frombuffer(raw, np.float32); i = int(c['t0'] * SR); buf[i:i + len(x)] += x
    buf = buf[:int(total * SR)]
    pcm = (np.clip(buf, -1, 1) * 32767).astype('<i2').tobytes()
    raw_wav = f'{TMP}/narr_raw.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', raw_wav], input=pcm, check=True)
    # 조립-4: 고역 통과 → 압축 → 1차 정규화 → 리미터(오버샘플) → 측정 후 보정
    chain = ('highpass=f=70,acompressor=threshold=-24dB:ratio=3:attack=8:release=200:makeup=4,'
             'loudnorm=I=-14:TP=-2:LRA=7:linear=false,aresample=192000,alimiter=limit=0.83:attack=3:release=60:level=false,aresample=48000')
    run(['ffmpeg', '-y', '-v', 'error', '-i', raw_wav, '-af', chain, '-ac', '2', '-ar', str(SR), f'{TMP}/narr_1.wav'])
    I = float(measure(f'{TMP}/narr_1.wav').split(': ')[1].split(' LUFS')[0])
    g = -14.0 - I  # 측정 후 이득 보정, 마지막 리미터로 TP -1.5 이하 유지
    run(['ffmpeg', '-y', '-v', 'error', '-i', f'{TMP}/narr_1.wav', '-af',
         f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.84:attack=2:release=50:level=false,aresample=48000',
         '-ar', str(SR), f'{OUT}/narr.wav'])
    print(measure(f'{OUT}/narr.wav'))


def measure(p):
    import re
    o = subprocess.run(['ffmpeg', '-nostats', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1]; tp = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1]
    return f'{p.split("/")[-1]}: {I} LUFS, 트루피크 {tp} dBTP'


# ---------------- 최종 ----------------
def ts(x):
    x = max(0, x); return f'{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}'


def final():
    seq = []
    for si, s in enumerate(TL['sections']):
        if 'card' in s: seq.append((f'{OUT}/card_{si:02d}.mp4', s['card'][1] - s['card'][0]))
        seq.append((f'{OUT}/sec_{si:02d}.mp4', s['end'] - s['start']))
    cues = json.load(open(f'{D}/subs.json'))
    # 그래픽 안 조건 글·패널 아래 글과 겹치는 자막은 없음(자막 자리 y>880). 오른쪽 위 ※ 글은 자막 자리 아님.
    ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1920", "PlayResY: 1080", "WrapStyle: 2", "", "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, "
           "StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           "Style: Sub,Noto Sans KR,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,3.5,1.5,2,80,80,60,1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for a, b, s, _ in cues: ass.append(f"Dialogue: 0,{ts(a)},{ts(b)},Sub,,0,0,0,,{{\\fad(60,60)}}{s}")
    open(f'{OUT}/subs.ass', 'w').write('\n'.join(ass) + '\n')
    with open(f'{OUT}/10탄_마운자로_본편.srt', 'w') as f:
        for n, (a, b, s, _) in enumerate(cues, 1):
            f.write(f"{n}\n{ts(a).replace('.', ',')}0 --> {ts(b).replace('.', ',')}0\n{s}\n\n")
    # 각 조각을 계획 길이에 정확히 맞춰(프레임 반올림 누적 방지) 이어 붙임
    vin, fc, lab = [], [], []
    for k, (p, L) in enumerate(seq):
        vin += ['-i', p]
        fc.append(f'[{k}:v]tpad=stop_mode=clone:stop_duration=0.5,trim=duration={L:.4f},setpts=PTS-STARTPTS,fps={FPS}[v{k}]')
        lab.append(f'[v{k}]')
    fc.append(''.join(lab) + f'concat=n={len(seq)}:v=1:a=0[c];[c]ass={OUT}/subs.ass:fontsdir={FD}[v]')
    na = len(seq)
    run(['ffmpeg', '-y', '-v', 'error', *vin, '-i', f'{OUT}/narr.wav', '-filter_complex', ';'.join(fc),
         '-map', '[v]', '-map', f'{na}:a', '-c:v', 'libx264', '-preset', 'medium',
         '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-shortest',
         '-movflags', '+faststart', f'{OUT}/full.mp4'])
    print('full ok', measure(f'{OUT}/full.mp4'))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'sections':
        idx = [int(x) for x in sys.argv[2:]] or list(range(len(TL['sections'])))
        overlays()  # 패널 그림은 한 번만 만들고 나눠 씀(동시에 덮어쓰기 방지)
        with ThreadPoolExecutor(3) as ex: list(ex.map(section, idx))
    elif cmd == 'cards': cards()
    elif cmd == 'audio': audio()
    elif cmd == 'final': final()
