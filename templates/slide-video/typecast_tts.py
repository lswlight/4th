"""타입캐스트 API 음성 생성 (크레딧 한도 지킴).

생성하기 전에 남은 월 크레딧을 확인하고, 이번 글자 수를 더하면 월 한도를 넘는 경우
아무것도 만들지 않고 멈춘다. 한도를 넘으면 타입캐스트가 추가 크레딧을 자동 결제하므로
(라이트: 10만 크레딧당 $9) 사용자에게 먼저 알리고 허락을 받아야 한다.

사용법
  python3 typecast_tts.py --credits
      남은 크레딧만 본다.
  python3 typecast_tts.py --text-file part1.txt --out part1.mp3
      음성을 만든다. --voice 를 빼면 기본 목소리 keechang-pro(사용자 본인, 프리미엄 복제).
      --voice 에는 tc_/uc_ ID 나 내 목소리 이름(keechang 등)을 줄 수 있다. --emotion normal|happy|sad|angry|toneup|tonedown|whisper
      --model ssfm-v31 (기본), --format mp3|wav

API 키는 환경(네트워크 비밀값)에 저장돼 있어 프록시가 X-API-KEY 헤더를 붙인다.
코드와 저장소에는 키를 넣지 않는다. 표준 라이브러리만 쓴다.

종료 코드: 0 성공, 2 크레딧 한도 초과로 멈춤, 1 그 밖의 오류.
"""

import argparse
import json
import os
import ssl
import sys
import urllib.error
import urllib.request

API = "https://api.typecast.ai"
WARN_RATIO = 0.9  # 이 비율을 넘으면 경고만 한다.
DEFAULT_VOICE = "keechang-pro"  # 사용자 본인 목소리 프리미엄 복제 (2026-12-08 기본으로 정함)


def _ctx():
    # 클라우드 환경은 프록시 인증서 묶음을 쓴다.
    for path in (os.environ.get("SSL_CERT_FILE"), "/root/.ccr/ca-bundle.crt"):
        if path and os.path.exists(path):
            return ssl.create_default_context(cafile=path)
    return ssl.create_default_context()


def _request(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method)
    # 프록시가 실제 키로 바꿔 넣는다. 값은 자리표시자다.
    req.add_header("X-API-KEY", "proxy-injected")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, context=_ctx(), timeout=180) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def credits():
    status, raw = _request("GET", "/v1/users/me/subscription")
    if status != 200:
        sys.exit(f"크레딧 조회 실패 (HTTP {status}): {raw[:300].decode(errors='replace')}")
    info = json.loads(raw)
    c = info["credits"]
    return info.get("plan"), c["plan_credits"], c["used_credits"]


def report():
    plan, total, used = credits()
    left = total - used
    print(f"요금제 {plan}: 월 {total:,} 크레딧 중 {used:,} 사용, 남은 {left:,} ({used / total:.1%})")
    return plan, total, used


def resolve_voice(v):
    """ID(tc_/uc_)는 그대로, 이름이면 내 목소리 목록에서 찾는다. ID는 저장소에 적지 않는다."""
    if v.startswith(("tc_", "uc_")):
        return v
    status, raw = _request("GET", "/v1/custom-voices")
    if status != 200:
        sys.exit(f"내 목소리 조회 실패 (HTTP {status}): {raw[:300].decode(errors='replace')}")
    for x in json.loads(raw):
        if x.get("name") == v:
            if x.get("status") != "completed":
                sys.exit(f"목소리 {v} 는 아직 쓸 수 없습니다 (상태 {x.get('status')}).")
            return x["voice_id"]
    sys.exit(f"내 목소리 목록에 {v} 가 없습니다.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--credits", action="store_true", help="남은 크레딧만 본다")
    ap.add_argument("--voice", default=DEFAULT_VOICE)
    ap.add_argument("--text-file")
    ap.add_argument("--out")
    ap.add_argument("--model", default="ssfm-v31")
    ap.add_argument("--language", default="kor")
    ap.add_argument("--emotion", default="normal")
    ap.add_argument("--format", default="mp3", choices=["mp3", "wav"])
    a = ap.parse_args()

    plan, total, used = report()
    if a.credits:
        return

    if not (a.text_file and a.out):
        sys.exit("--text-file, --out 이 필요합니다.")
    voice_id = resolve_voice(a.voice)
    print(f"목소리: {a.voice}")
    text = open(a.text_file, encoding="utf-8").read().strip()
    need = len(text)  # 글자 하나에 1 크레딧
    left = total - used
    if need > left:
        print(
            f"멈춤: 이번 생성에 {need:,} 크레딧이 필요한데 남은 크레딧은 {left:,} 입니다. "
            "더 만들면 추가 크레딧이 자동 결제됩니다. 사용자에게 알리고 허락을 받으세요.",
            file=sys.stderr,
        )
        sys.exit(2)
    if (used + need) / total >= WARN_RATIO:
        print(f"주의: 이번 생성 후 월 크레딧의 {(used + need) / total:.0%} 를 쓰게 됩니다.", file=sys.stderr)

    body = {
        "voice_id": voice_id,
        "text": text,
        "model": a.model,
        "language": a.language,
        "prompt": {"emotion_preset": a.emotion},
        "output": {"audio_format": a.format},
    }
    status, raw = _request("POST", "/v1/text-to-speech", body)
    if status != 200 or raw[:1] == b"{":
        sys.exit(f"생성 실패 (HTTP {status}): {raw[:300].decode(errors='replace')}")
    with open(a.out, "wb") as f:
        f.write(raw)
    print(f"저장: {a.out} ({need:,}자 = 약 {need:,} 크레딧)")
    report()


if __name__ == "__main__":
    main()
