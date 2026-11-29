# 게이트웨이 편 유입용 쇼츠 (1080x1920, 약 44초)
# 본편 음성(tts/final_audio.wav)에서 구간을 잘라 쓰고, 장면은 HTML → render.js 로 만든 뒤 자막 PNG 를 얹는다.
# 사용: cd media/gateway && python3 shorts/build.py
import base64, subprocess, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
F = os.path.expanduser('~/.cache/slide-video/fonts/')
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
img = lambda p: f"data:image/{'png' if p.endswith('.png') else 'jpeg'};base64,{b64(p)}"
fnt = lambda w: f"data:font/ttf;base64,{b64(F + 'NotoSansKR-' + w + '.ttf')}"
DOH = f"data:font/ttf;base64,{b64(F + 'DoHyeon-Regular.ttf')}"

# 음성 구간 (본편 최종 음성 기준 초)
A = [(20.95, 31.95), (44.86, 53.85), (114.50, 119.94), (216.36, 219.48)]
END = 8.0                                   # 마지막 채널 카드(무음)
D = [round(e - s, 3) for s, e in A] + [END]

# 자막: (장면, 시작, 끝, 글)  — 장면 안 시각
CAP = [
 (0, 0.1, 5.9, '인터넷에는 게이트웨이 면세점으로<br>받으면 된다는 글이 퍼졌습니다'),
 (0, 6.2, 11.0, '그런데 병원에 직접 확인해 보니<br>조건이 있었습니다'),
 (1, 0.0, 4.8, '그래서 게이트웨이 면세점 픽업이<br>어떤 서비스인지'),
 (1, 4.8, 8.99, '누가 쓸 수 있는지까지 정리했습니다'),
 (2, 0.0, 5.44, '여기서 가장 많이 헷갈리시는데,<br>배송지는 면세점이 아닙니다'),
 (3, 0.0, 3.12, '그리고 많이들 오해하시는 부분이 있습니다'),
 (4, 0.3, 6.6, '배송지 주소와 신청 순서,<br>오해하는 부분까지 본편에 정리했습니다'),
 (4, 6.6, 8.0, '이라도시였습니다'),
]

css = f"""@font-face{{font-family:N;font-weight:700;src:url({fnt('700')})}}@font-face{{font-family:N;font-weight:900;src:url({fnt('900')})}}@font-face{{font-family:D;src:url({DOH})}}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;overflow:hidden;font-family:N;color:#15202b;position:relative;
background:#f4efe6;background-image:radial-gradient(#e0d5c1 2px,transparent 2px);background-size:36px 36px}}
.t{{display:inline-block;font-weight:900;font-size:44px;padding:10px 26px;border-radius:14px;margin-right:12px}}
.k{{background:#15202b;color:#ffd23f}}.o{{background:#e4572e;color:#fff}}
.d{{font-family:D;line-height:1.05;letter-spacing:-2px}}
.ph{{position:absolute;width:520px;height:1000px;background:#111;border-radius:70px;padding:20px;box-shadow:0 30px 60px rgba(40,30,10,.35)}}
.ph .s{{width:100%;height:100%;border-radius:52px;overflow:hidden;background:#fff}}.ph .s img{{width:100%;height:100%;object-fit:cover;object-position:top}}
.ph .n{{position:absolute;left:50%;top:30px;transform:translateX(-50%);width:130px;height:36px;background:#111;border-radius:20px}}
.rec{{position:absolute;background:#16a34a;color:#fff;font-weight:900;font-size:34px;padding:10px 22px;border-radius:12px}}
.stamp{{position:absolute;background:#e4572e;color:#fff;font-weight:900;font-size:76px;padding:18px 40px;border-radius:18px;border:6px solid #fff;box-shadow:0 14px 30px rgba(0,0,0,.35)}}
.card{{position:absolute;left:60px;right:60px;background:#fff;border-radius:30px;padding:44px 50px;box-shadow:0 16px 36px rgba(60,40,10,.18);font-weight:900;font-size:70px;line-height:1.2}}
.card small{{display:block;font-size:40px;font-weight:700;color:#8a7f6e;margin-bottom:14px}}
.card.r{{border:8px solid #e4572e}}.card.g{{border:8px solid #0f9d74}}
.pic{{position:absolute;border-radius:30px;overflow:hidden;border:8px solid #fff;box-shadow:0 16px 36px rgba(60,40,10,.25)}}.pic img{{width:100%;height:100%;object-fit:cover;display:block}}
.hl{{position:absolute;border:7px solid #e4572e;background:rgba(255,214,0,.30);border-radius:14px}}"""
page = lambda body: f"<html><head><style>{css}</style></head><body>{body}</body></html>"
TAGS = '<div class="a" data-t="0" style="position:absolute;left:60px;top:150px"><span class="t k">대마도 마운자로 | 팩트체크</span></div>'

S = []
# 0) 첫 장면: 결론은 말하지 않는다
S.append(page(TAGS + f"""<div class="a" data-t="0" style="position:absolute;left:60px;top:240px"><span class="t o">게이트웨이 면세점 픽업</span></div>
<div class="d a" data-t="0" style="position:absolute;left:56px;top:350px;font-size:140px">게이트웨이로</div>
<div class="d a" data-t="0.15" style="position:absolute;left:56px;top:500px;font-size:140px;color:#e4572e">받으면 된다?</div>
<div class="ph a" data-t="0.3" style="left:330px;top:720px;width:420px;height:720px;border-radius:56px;padding:16px"><div class="s"><img src="{img('hold/t4.0.png')}"></div><div class="n"></div></div>
<div class="rec a" data-t="0.3" style="left:560px;top:690px">📱 직접 녹화한 화면</div>
<div class="a" data-t="0.3" style="position:absolute;left:346px;top:985px;width:388px;height:260px;backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);background:rgba(255,255,255,.3);border-radius:10px"></div>
<div class="a" data-t="6.2" style="position:absolute;left:60px;top:1000px"><div class="stamp pop" style="position:relative;transform:rotate(-8deg)">병원 답은 달랐다 ⚠</div></div>"""))
# 1) 누가 쓸 수 있나? (답은 본편)
S.append(page(TAGS + f"""<div class="d a" data-t="0" style="position:absolute;left:56px;top:250px;font-size:120px">누가 쓸 수<br><span style="color:#e4572e">있을까?</span></div>
<div class="card a" data-t="0.4" style="top:600px;display:flex;justify-content:space-between;align-items:center">개인 신청<span style="color:#e4572e;font-size:110px">?</span></div>
<div class="card a" data-t="1.2" style="top:830px;display:flex;justify-content:space-between;align-items:center">여행사·단체 신청<span style="color:#e4572e;font-size:110px">?</span></div>
<div class="a" data-t="4.8" style="position:absolute;left:0;right:0;top:1110px;text-align:center"><span class="pop" style="display:inline-block;background:#15202b;color:#ffd23f;font-weight:900;font-size:56px;padding:18px 38px;border-radius:20px">정답은 본편에서</span></div>"""))
# 2) 배송지는 면세점이 아님 (주소는 가림)
S.append(page(TAGS + f"""<div class="d a" data-t="0" style="position:absolute;left:56px;top:250px;font-size:120px">배송지는<br><span style="color:#e4572e">면세점이 아님</span></div>
<div class="ph a" data-t="0.2" style="left:330px;top:560px;width:420px;height:860px;border-radius:56px;padding:16px"><div class="s"><img src="{img('hold/t4.0.png')}" style="filter:blur(0)"></div><div class="n"></div></div>
<div class="a" data-t="0.2" style="position:absolute;left:346px;top:900px;width:388px;height:330px;backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);background:rgba(255,255,255,.35);border-radius:10px"></div>
<div class="a" data-t="2.6" style="position:absolute;left:0;right:0;top:980px;text-align:center"><span class="pop" style="display:inline-block;background:#15202b;color:#ffd23f;font-weight:900;font-size:60px;padding:18px 38px;border-radius:20px">그럼 어디로? 🤔</span></div>"""))
# 3) 많이 오해하는 부분 (답은 본편)
S.append(page(TAGS + f"""<div class="d a" data-t="0" style="position:absolute;left:56px;top:250px;font-size:120px">많이 오해하는<br><span style="color:#e4572e">한 가지</span></div>
<div class="card a" data-t="0.3" style="top:620px;text-align:center;font-size:96px">보관 14일이면<br>아무 날이나 OK?</div>
<div class="a" data-t="1.4" style="position:absolute;left:0;right:0;top:1000px;text-align:center"><span class="pop" style="display:inline-block;background:#e4572e;color:#fff;font-weight:900;font-size:120px;padding:10px 60px;border-radius:30px">?</span></div>"""))
# 5) 채널 카드
S.append(page(f"""<div class="d a" data-t="0" style="position:absolute;left:0;right:0;top:250px;text-align:center;font-size:96px">누가 쓸 수 있는지 · 배송지 주소</div>
<div class="d a" data-t="0.15" style="position:absolute;left:0;right:0;top:380px;text-align:center;font-size:120px;color:#e4572e">본편에서 전부 정리</div>
<div class="a" data-t="0.4" style="position:absolute;left:90px;right:90px;top:600px;border-radius:30px;overflow:hidden;background:#fff;box-shadow:0 20px 50px rgba(60,40,10,.25)">
<img src="{img('../pickle/brand/ch/banner.png')}" style="display:block;width:100%;height:370px;object-fit:cover">
<div style="display:flex;align-items:center;gap:24px;padding:24px 30px"><img src="{img('../pickle/brand/ch/avatar_iv.png')}" style="width:110px;height:110px;border-radius:50%"><span style="font-size:52px;font-weight:900">이라도시 | 재테크 일상</span></div></div>
<div class="a" data-t="0.8" style="position:absolute;left:0;right:0;top:1250px;text-align:center"><span class="pop" style="display:inline-block;background:#e4572e;color:#fff;font-weight:900;font-size:62px;padding:22px 56px;border-radius:70px">▶ 본편 보러 가기</span></div>"""))

os.makedirs('shorts/out3', exist_ok=True)
for i, h in enumerate(S):
    if os.environ.get('ONLY') and str(i) not in os.environ['ONLY'].split(','): continue
    open(f'shorts/out3/s{i}.html', 'w').write(h)
    subprocess.run(['node', 'shorts/render.js', f'shorts/out3/s{i}.html', f'{D[i]:.3f}', f'shorts/out3/s{i}.mp4', '1080', '1920'], check=True)
json.dump({'A': A, 'D': D, 'CAP': CAP}, open('shorts/out3/plan.json', 'w'), ensure_ascii=False)
print(D, round(sum(D), 2))
