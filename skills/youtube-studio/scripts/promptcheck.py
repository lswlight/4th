#!/usr/bin/env python3
"""스토리형 영상 그림 프롬프트 생성 전 자동 점검 (story-video 규칙 21).

크레딧을 쓰기 전에 컷 프롬프트 묶음(JSON 목록)을 검사한다. 하나라도 '오류'가 있으면
종료 코드 1을 돌려주고, 그때는 생성하지 않는다.

입력 JSON: [{"id": "16", "refs": ["C1", "11"], "prompt": "...",
             "month": "February"(선택), "time": "night"(선택),
             "same_composition": true(선택: 일부러 같은 구도),
             "crowd": true(선택: 주인공 없는 군중 컷, 구도 문장 검사),
             "overlay": true(선택: 나중에 글을 넣을 물건 컷, 크기·시간대 문장 검사)}, ...]
id 가 C 로 시작하면 캐릭터·장소 시트로 보고 계절·장소 검사를 건너뛴다.

사용:
  python3 promptcheck.py cuts.json
  python3 promptcheck.py cuts.json --need C4="HOME PROPS" --need C2=wristwatch
  python3 promptcheck.py redraw.json --approved approved.json --allow-drop 38:"Keep the same place"
  python3 promptcheck.py cuts.json --report 점검표.md      # Muse에게 보낼 결과표
"""
import argparse, json, re, sys

FORBIDDEN = [
    # 참고 그림의 사람까지 옮겨 그리게 만든 문장 (8탄 38번)
    "keep the same place, people and objects",
]
PLACE_KEYS = ["place:", "camera is inside", "set in ", "location:"]
NEW_FRAME_KEYS = ["do not copy the reference composition"]
NIGHT_WORDS = ["at night", "night sky", "evening", "dusk", "lamp light", "lamplight"]
DAY_SKY = ["cold pale sky", "pale winter daylight", "bright daylight", "sunny sky"]
# 주인공 없는 군중·풍경 컷 표시 문구와, 그런 컷에 꼭 있어야 할 구도 문구 (그림-32, 8탄 N20)
CROWD_KEYS = ["none of them is the main character", "no main character", "the crowd is the subject"]
CROWD_NEED = [("wide shot", "카메라 거리(WIDE SHOT …)"), ("frame height", "사람 크기 비율(… of the frame height)"),
              ("foreground", "앞쪽 비우기(nobody … in the foreground)")]
# 물건·정물 컷(글 넣을 컷 포함)에 꼭 있어야 할 크기·시간대 문구 (그림-34, 8탄 N58)
OBJECT_KEYS = ["still life"]
SIZE_KEYS = ["of the frame", "fills the frame", "filling the frame", "close-up", "close up"]
TIME_KEYS = ["daylight", "daytime", "morning", "afternoon", "noon", "at night", "night", "evening",
             "dusk", "sunset", "sunrise", "dawn"]
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august",
          "september", "october", "november", "december"]


def sentences(text):
    return [s.strip() for s in re.split(r'(?<=[.;])\s+', text) if len(s.strip()) > 25]


def season_clause(p):
    i = p.find('SEASON')
    return p[i:i + 400].lower() if i >= 0 else ''


def check(cut, needs):
    errs, warns = [], []
    p = cut['prompt']; low = p.lower(); cid = str(cut['id']); refs = cut.get('refs', [])
    sheet = cid.upper().startswith('C')
    for f in FORBIDDEN:
        if f in low:
            errs.append(f'금지 문장: "{f}"')
    if not sheet:
        sc = season_clause(p)
        if not sc:
            errs.append('계절 문장(SEASON) 없음 (규칙 18)')
        m = (cut.get('month') or '').lower()
        if m and sc and m not in sc:
            errs.append(f'계절 문장에 대응표의 달 "{m}" 이 없음')
        if sc:
            named = [x for x in MONTHS if x in sc]
            if m and named and any(x != m for x in named):
                errs.append(f'계절 문장의 달 {named} 이 대응표 "{m}" 과 다름')
        if not any(k in low for k in PLACE_KEYS):
            errs.append('장소 문장(Place:/Camera is INSIDE) 없음 (규칙 18)')
        scene_refs = [r for r in refs if not str(r).upper().startswith('C')]
        if scene_refs and not cut.get('same_composition'):
            if not any(k in low for k in NEW_FRAME_KEYS):
                errs.append(f'앞 장면 참고({",".join(scene_refs)})인데 새 구도 문장 없음 (규칙 19)')
        if len(scene_refs) >= 2:
            warns.append(f'앞 장면 참고 그림이 {len(scene_refs)}장: 구도를 베끼는 힘이 커짐 (규칙 19, 한 장 권장)')
        t = (cut.get('time') or '').lower()
        is_night = t in ('night', 'evening') or any(w in low for w in NIGHT_WORDS)
        if is_night and any(d in sc for d in DAY_SKY):
            errs.append('밤·저녁 장면인데 계절 문장에 낮 하늘 (규칙 20)')
        if cut.get('crowd') or any(k in low for k in CROWD_KEYS):
            miss = [name for key, name in CROWD_NEED if key not in low]
            if miss:
                errs.append('주인공 없는 군중 컷인데 구도 문장 없음: ' + ', '.join(miss) + ' (그림-32)')
        if cut.get('overlay') or any(k in low for k in OBJECT_KEYS):
            miss = []
            if not any(k in low for k in SIZE_KEYS):
                miss.append('크기(close-up, … of the frame)')
            if not any(k in low for k in TIME_KEYS):
                miss.append('시간대(daytime/no sunset, at night 등)')
            if miss:
                errs.append('물건·정물 컷인데 ' + ', '.join(miss) + ' 문장 없음 (그림-34)')
        if 'no people' in low and any(str(r).upper() == 'C1' for r in refs):
            warns.append('사람 없음(NO PEOPLE) 컷에 인물 시트 참고가 들어 있음')
    for ref, phrase in needs:
        if ref in refs and phrase.lower() not in low:
            errs.append(f'{ref} 참고 컷에 필수 문장 "{phrase}" 없음')
    return errs, warns


def diff(cut, approved, allow):
    old = approved.get(str(cut['id']))
    if not old:
        return [], []
    new = cut['prompt']
    lost = [s for s in sentences(old['prompt']) if s not in new]
    added = [s for s in sentences(new) if s not in old['prompt']]
    ok = allow.get(str(cut['id']), [])
    bad = [s for s in lost if not any(a.lower() in s.lower() for a in ok)]
    return bad, added


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cuts')
    ap.add_argument('--need', action='append', default=[], help='시트=필수문장, 예: C4="HOME PROPS"')
    ap.add_argument('--approved', help='다시 그리기일 때 승인본 JSON (규칙 20)')
    ap.add_argument('--allow-drop', action='append', default=[], help='컷:일부러 뺀 문장 일부')
    ap.add_argument('--report', help='결과표(마크다운) 저장 경로')
    a = ap.parse_args()
    cuts = json.load(open(a.cuts, encoding='utf-8'))
    needs = [tuple(n.split('=', 1)) for n in a.need]
    approved = {str(c['id']): c for c in json.load(open(a.approved, encoding='utf-8'))} if a.approved else {}
    allow = {}
    for x in a.allow_drop:
        k, v = x.split(':', 1); allow.setdefault(k, []).append(v)
    rows, nerr = [], 0
    for c in cuts:
        errs, warns = check(c, needs)
        lost, added = diff(c, approved, allow) if approved else ([], [])
        for s in lost:
            errs.append(f'승인본에서 빠진 문장: "{s[:90]}"')
        nerr += len(errs)
        rows.append((c, errs, warns, added))
    out = ['| 컷 | 결과 | 오류 | 주의 |', '|---|---|---|---|']
    for c, e, w, _ in rows:
        out.append(f"| {c['id']} | {'×' if e else '○'} | {'<br>'.join(e)} | {'<br>'.join(w)} |")
    if approved:
        out += ['', '## 승인본 대비 추가된 문장']
        for c, _, _, added in rows:
            for s in added:
                out.append(f"- {c['id']}: {s[:160]}")
    text = '\n'.join(out)
    print(text)
    print(f'\n컷 {len(cuts)}개, 오류 {nerr}건 → ' + ('생성하지 않는다' if nerr else '통과'))
    if a.report:
        open(a.report, 'w', encoding='utf-8').write(text + '\n')
    sys.exit(1 if nerr else 0)


if __name__ == '__main__':
    main()
