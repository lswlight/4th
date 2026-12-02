# 장표 PNG(out/slide_NN.png) + 장별 음성(audio/nNN.mp3) → 영상. 사용: python3 make_video.py [시작장 끝장 출력이름]
# 검토용 파트: python3 make_video.py 1 4 part1.mp4 / 전체: python3 make_video.py  (bgm.m4a 가 있으면 낮게 깐다)
import subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
LEAD, TAIL, FPS = 0.5, 0.9, 30

def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

os.makedirs('clips', exist_ok=True)
a, b = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (1, len([f for f in os.listdir('audio') if f[0] == 'n' and f.endswith('.mp3')]))
name = sys.argv[3] if len(sys.argv) > 3 else 'buffett_v2.mp4'
parts = []; procs = []
for i in range(a, b + 1):
    au = f'audio/n{i:02d}.mp3'
    d = LEAD + dur(au) + TAIL
    n = round(d * FPS)
    out = f'clips/c{i:02d}.mp4'
    zin = '(1+0.035*on/%d)' % n          # 천천히 3.5% 확대
    vf = (f"scale=2880:1620,zoompan=z='{zin}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1920x1080:fps={FPS},"
          f"fade=t=in:st=0:d=0.35,fade=t=out:st={d-0.35:.3f}:d=0.35,format=yuv420p")
    af = f"adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad=whole_dur={d:.3f}"
    procs.append(subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-i', f'out/slide_{i:02d}.png',
                    '-i', au, '-filter_complex', f'[0:v]{vf}[v];[1:a]{af}[a]', '-map', '[v]', '-map', '[a]',
                    '-t', f'{d:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-profile:v', 'high',
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', out]))
    parts.append(out); print(out, round(d, 2), flush=True)

for p in procs: assert p.wait() == 0
with open('clips/list.txt', 'w') as f:
    f.writelines(f"file '{os.path.basename(p)}'\n" for p in parts)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'clips/list.txt', '-c', 'copy', 'clips/joined.mp4'], check=True)
T = dur('clips/joined.mp4')
# 배경음악을 낮게 깔고 끝에서 줄인다 (bgm.m4a 없으면 make_bgm.py 로 만든다)
if not os.path.exists('bgm.m4a'):
    subprocess.run(['python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'make_bgm.py'), str(int(T) + 5)], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'clips/joined.mp4', '-stream_loop', '-1', '-i', 'bgm.m4a',
                '-filter_complex', f"[1:a]volume=0.10,atrim=0:{T:.3f},afade=t=in:d=1.5,afade=t=out:st={T-3:.3f}:d=3[m];[0:a][m]amix=inputs=2:duration=first:normalize=0[a]",
                '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'out/{name}'], check=True)
print('done', f'out/{name}', round(T, 1))
