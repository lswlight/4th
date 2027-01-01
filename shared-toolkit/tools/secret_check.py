#!/usr/bin/env python3
"""올리기 전 비밀 정보 점검 (파이썬 표준 라이브러리만 씀, 무료).

사용: python3 secret_check.py <폴더나 파일> [...]
  오류(API 열쇠, 토큰, 비밀 열쇠 파일)가 1건이라도 있으면 종료 코드 1. 그때는 올리지 않는다.
  주의(메일 주소, 녹음 파일, 드라이브 파일 주소)는 사람이 보고 판단한다.
"""
import os, re, sys

ERR = [
    ("구글 API 열쇠", re.compile(r"AIza[0-9A-Za-z_\-]{30,}")),
    ("OpenAI, Anthropic 열쇠", re.compile(r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_\-]{20,}")),
    ("GitHub 토큰", re.compile(r"\b(?:ghp|gho|ghs|ghu)_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}")),
    ("Slack 토큰", re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}")),
    ("AWS 열쇠", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("비밀 열쇠 파일 내용", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("Bearer 토큰", re.compile(r"Bearer\s+[A-Za-z0-9._\-]{24,}")),
    ("열쇠 값 직접 넣기", re.compile(r"(?i)(api[_-]?key|secret|token|password|passwd)\s*[=:]\s*['\"][^'\"\s]{16,}['\"]")),
]
WARN = [
    ("메일 주소", re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")),
    ("드라이브 파일 주소", re.compile(r"https://drive\.google\.com/\S+")),
]
BAD_NAMES = re.compile(r"(?i)(^|/)(\.env(\..*)?|.*api_key.*\.txt|.*secret.*\.(txt|json|env|ya?ml)|.*\.pem|id_rsa.*|credentials\.json)$")
VOICE = re.compile(r"(?i)\.(wav|m4a|mp3|flac|ogg)$")
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".cache"}
SKIP_EXT = re.compile(r"(?i)\.(png|jpg|jpeg|webp|gif|mp4|mov|zip|ttf|otf|woff2?|npy|npz|pt|pth|onnx|bin|safetensors)$")


def files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, names in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for n in names:
                yield os.path.join(root, n)


def main(paths):
    errs, warns = [], []
    for f in files(paths):
        rel = f.replace("\\", "/")
        if BAD_NAMES.search(rel):
            errs.append((rel, 0, "비밀 정보가 들었을 수 있는 파일 이름"))
        if VOICE.search(rel):
            warns.append((rel, 0, "녹음 파일(개인 목소리는 올리지 않음)"))
            continue
        if SKIP_EXT.search(rel):
            continue
        try:
            text = open(f, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        for i, line in enumerate(text.splitlines(), 1):
            for name, rx in ERR:
                if rx.search(line):
                    errs.append((rel, i, name))
            for name, rx in WARN:
                if rx.search(line):
                    warns.append((rel, i, name))
    for rel, i, name in errs:
        print(f"오류  {rel}:{i}  {name}")
    for rel, i, name in warns:
        print(f"주의  {rel}:{i}  {name}")
    print(f"결과: 오류 {len(errs)}건, 주의 {len(warns)}건")
    return 1 if errs else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))
