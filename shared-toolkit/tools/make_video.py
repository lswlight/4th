#!/usr/bin/env python3
"""그림 + 나레이션 조각 → 한 편의 영상 (무료: ffmpeg + Pillow).

이라도시 기본 방식(1번 저장소 규칙)을 따른다.
  - 아래쪽 받아쓰기 자막은 넣지 않는다. 꼭 필요한 숫자, 짧은 제목만 크게(가장 작은 글자 72).
  - 한 화면 최대 8초. 넘으면 경고한다.
  - 그림은 아주 천천히 다가가거나(zoom) 옆으로 움직인다(pan). 사람을 들썩이지 않는다.
  - 마지막에 소리를 -14 LUFS, 최대 -1 dB로 맞춘다. 400MB가 넘으면 경고한다.

사용:
  python3 make_video.py scenes.json 결과.mp4
  python3 make_video.py scenes.json 결과.mp4 --check   # 만들지 않고 길이만 점검

scenes.json 예(examples/scenes_example.json):
{
  "size": [1920, 1080], "fps": 30,
  "font": "~/.cache/slide-video/fonts/NotoSansKR-900.ttf",
  "bgm": "bgm.wav", "bgm_db": -24,
  "scenes": [
    {"image": "img/001.png", "audio": "narr/001.wav", "move": "zoom", "after": 0.7},
    {"image": "img/002.png", "dur": 4.0, "move": "pan",
     "text": "월 312만 원", "text_pos": "left"}
  ]
}
  audio 가 있으면 길이 = 음성 길이 + after(기본 0.7초). 없으면 dur.
  move: zoom(기본), pan, still.  text_pos: left, right, top, center.
"""
import json, os, subprocess, sys, tempfile

from PIL import Image, ImageDraw, ImageFont

MAX_SCENE = 8.0
MIN_FONT = 72


def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.stderr.write(r.stderr[-2000:])
        raise SystemExit(f"실패: {' '.join(cmd[:4])} ...")
    return r.stdout


def length(path):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                     "-of", "csv=p=0", path]).strip())


def text_layer(text, size, font_path, pos, out):
    W, H = size
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    fs = max(MIN_FONT, int(H * 0.11))
    font = ImageFont.truetype(os.path.expanduser(font_path), fs)
    lines = text.split("\n")
    boxes = [d.textbbox((0, 0), l, font=font, stroke_width=8) for l in lines]
    tw = max(b[2] - b[0] for b in boxes)
    th = sum(b[3] - b[1] for b in boxes) + int(fs * 0.2) * (len(lines) - 1)
    margin = int(W * 0.06)
    x = {"left": margin, "right": W - margin - tw}.get(pos, (W - tw) // 2)
    y = {"top": margin}.get(pos, (H - th) // 2)
    # 오른쪽 아래(영상 길이 표시 자리)는 비운다
    for l, b in zip(lines, boxes):
        d.text((x, y), l, font=font, fill=(255, 255, 255), stroke_width=8, stroke_fill=(10, 10, 30))
        y += (b[3] - b[1]) + int(fs * 0.2)
    img.save(out)


def scene_clip(i, sc, cfg, tmp, base):
    W, H = cfg["size"]
    fps = cfg.get("fps", 30)
    img = os.path.join(base, sc["image"])
    dur = sc.get("dur")
    aud = sc.get("audio")
    if aud:
        aud = os.path.join(base, aud)
        dur = length(aud) + sc.get("after", 0.7)
    if not dur:
        raise SystemExit(f"{i + 1}번 장면: audio 나 dur 가 필요합니다")
    n = int(round(dur * fps))
    move = sc.get("move", "zoom")
    big = f"scale={W * 2}:{H * 2}:force_original_aspect_ratio=increase,crop={W * 2}:{H * 2}"
    if move == "zoom":
        vf = f"{big},zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={fps}"
    elif move == "pan":
        vf = f"{big},zoompan=z=1.08:x='(iw-iw/zoom)*on/{n}':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={fps}"
    else:
        vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={fps}"
    inputs = ["-loop", "1", "-t", f"{dur:.3f}", "-i", img]
    fc = f"[0:v]{vf},format=yuv420p[vb]"
    if sc.get("text"):
        lay = os.path.join(tmp, f"t{i}.png")
        text_layer(sc["text"], (W, H), cfg.get("font", "~/.cache/slide-video/fonts/NotoSansKR-900.ttf"),
                   sc.get("text_pos", "left"), lay)
        inputs += ["-loop", "1", "-t", f"{dur:.3f}", "-i", lay]
        fc += ";[vb][1:v]overlay=0:0:format=auto,format=yuv420p[v0]"
    else:
        fc += ";[vb]null[v0]"
    if aud:
        inputs += ["-i", aud]
        ai = 2 if sc.get("text") else 1
        fc += f";[{ai}:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={dur:.3f}[a0]"
    else:
        inputs += ["-f", "lavfi", "-t", f"{dur:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
        ai = 2 if sc.get("text") else 1
        fc += f";[{ai}:a]anull[a0]"
    out = os.path.join(tmp, f"s{i:03d}.mp4")
    sh(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", fc, "-map", "[v0]", "-map", "[a0]",
        "-t", f"{dur:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-r", str(fps),
        "-c:a", "pcm_s16le", out])
    return out, dur


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    spec, result = sys.argv[1], sys.argv[2]
    check_only = "--check" in sys.argv
    cfg = json.load(open(spec, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(spec))
    cfg.setdefault("size", [1920, 1080])
    total, warn = 0.0, 0
    for i, sc in enumerate(cfg["scenes"]):
        d = sc.get("dur")
        if sc.get("audio"):
            d = length(os.path.join(base, sc["audio"])) + sc.get("after", 0.7)
        total += d or 0
        if d and d > MAX_SCENE:
            warn += 1
            print(f"경고: {i + 1}번 장면 {d:.1f}초. 한 화면은 8초까지입니다. 장면을 나누세요.")
    print(f"장면 {len(cfg['scenes'])}개, 전체 {total:.1f}초, 8초 넘는 장면 {warn}개")
    if check_only:
        return
    with tempfile.TemporaryDirectory() as tmp:
        parts = [scene_clip(i, sc, cfg, tmp, base)[0] for i, sc in enumerate(cfg["scenes"])]
        lst = os.path.join(tmp, "list.txt")
        with open(lst, "w") as f:
            f.writelines(f"file '{p}'\n" for p in parts)
        joined = os.path.join(tmp, "joined.mkv")
        sh(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined])
        af = "loudnorm=I=-14:TP=-1:LRA=11"
        inputs = ["-i", joined]
        if cfg.get("bgm"):
            inputs += ["-stream_loop", "-1", "-i", os.path.join(base, cfg["bgm"])]
            fc = (f"[1:a]volume={cfg.get('bgm_db', -24)}dB[b];[0:a][b]amix=inputs=2:duration=first:"
                  f"normalize=0,{af}[a]")
        else:
            fc = f"[0:a]{af}[a]"
        sh(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
            "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", result])
    mb = os.path.getsize(result) / 1e6
    print(f"완성: {result} ({mb:.1f}MB)" + ("  경고: 400MB를 넘었습니다. crf를 올려 다시 만드세요." if mb > 400 else ""))


if __name__ == "__main__":
    main()
