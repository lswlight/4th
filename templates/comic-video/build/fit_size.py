"""롱폼 최종본을 사용자가 받을 수 있는 최대 용량에 맞춘다 (표준 라이브러리 + ffmpeg).

사용: python3 fit_size.py 입력.mp4 출력.mp4 [목표MiB=390]
- 입력이 이미 최대 용량 아래면 다시 압축하지 않고 그대로 복사한다 (화질 손실 없음).
- 넘으면 소리는 그대로 두고, 영상 비트레이트를 (최대 용량 − 소리) 에 맞춰 2패스로 다시 압축한다.
- 전달 한도는 바뀔 수 있다(500MiB → 400MiB). 거절 메시지의 한도보다 10MiB 작게 목표를 준다. 기본 390MiB.
"""
import json, os, shutil, subprocess, sys, tempfile

src, dst = sys.argv[1], sys.argv[2]
cap = float(sys.argv[3]) if len(sys.argv) > 3 else 390.0
limit = cap * 1024 * 1024
if os.path.getsize(src) <= limit:
    shutil.copyfile(src, dst)
    print(f'그대로 복사: {os.path.getsize(dst) / 1048576:.1f} MiB')
    sys.exit()
info = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,bit_rate', '-of', 'json', src]))
dur = float(info['format']['duration'])
abr = sum(int(s.get('bit_rate') or 0) for s in info['streams'] if s['codec_type'] == 'audio')
vbr = int((limit * 8 / dur - abr) * 0.985)  # 컨테이너 여유 1.5%
print(f'길이 {dur:.1f}s, 소리 {abr // 1000}k, 영상 목표 {vbr // 1000}k')
log = os.path.join(tempfile.mkdtemp(), 'pass')
base = ['ffmpeg', '-v', 'error', '-y', '-i', src, '-c:v', 'libx264', '-preset', 'medium', '-b:v', str(vbr), '-pix_fmt', 'yuv420p', '-passlogfile', log]
subprocess.run(base + ['-pass', '1', '-an', '-f', 'mp4', os.devnull], check=True)
subprocess.run(base + ['-pass', '2', '-c:a', 'copy', '-movflags', '+faststart', dst], check=True)
print(f'완성: {os.path.getsize(dst) / 1048576:.1f} MiB')
