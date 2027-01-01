#!/usr/bin/env python3
"""잘라 둔 문장 녹음을 받아쓰기해서 원고와 맞는지 보고, 낱말마다 시각을 남긴다. (무료, faster-whisper)

사용: python3 stt_check.py <문장 폴더> [--model small] [--out words.json]
  <문장 폴더>: split_lines.py 가 만든 001.wav ... 와 lines.json
  화면에 "번호, 길이, 받아쓴 글 | 원고"를 한 줄씩 보여 준다. 다른 곳은 사람이 듣고 그 문장만 다시 녹음한다.
  words.json: {번호: [[시작초, 끝초, 낱말], ...]} (입 모양, 화면 바뀌는 시각을 잡을 때 씀)
  --model: small(기본, 빠름), large-v3-turbo(더 정확, 느림). 처음 한 번 허깅페이스에서 모델을 받는다.
필요: pip install faster-whisper (install/requirements-core.txt 에 있음)
원본: 1번 저장소 episodes/공공기관이전_티어표/조립/전체/chk.py (작업 폴더, 반쪽 나눔을 뺐음)
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _wav


def opt(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith("--"):
        print(__doc__); sys.exit(2)
    d = sys.argv[1]
    from faster_whisper import WhisperModel
    m = WhisperModel(opt("--model", "small"), device="cpu", compute_type="int8")
    J = json.load(open(os.path.join(d, "lines.json"), encoding="utf-8"))
    out, bad = {}, 0
    for k, v in J.items():
        x, sr = _wav.read(os.path.join(d, k + ".wav"))
        seg = m.transcribe(_wav.to16k(x, sr), language="ko", word_timestamps=True, beam_size=3)[0]
        W = [(round(float(w.start), 2), round(float(w.end), 2), w.word) for s in seg for w in s.words]
        out[k] = W
        heard = "".join(w[2] for w in W).strip()
        same = re.sub(r"[^가-힣0-9]", "", heard) == re.sub(r"[^가-힣0-9]", "", v["text"])
        bad += not same
        print(("  " if same else "× ") + f"{k} {v['dur']:.2f}초  {heard} | {v['text']}", flush=True)
    path = opt("--out", os.path.join(d, "words.json"))
    json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False)
    print(f"다른 곳 {bad}문장 (숫자 읽기, 띄어쓰기 차이도 ×로 나옴, 직접 들어 보세요) → {path}")


if __name__ == "__main__":
    main()
