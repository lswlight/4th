"""음량 맞추기: python3 loud.py 입력.mp4 출력.mp4 [목표LUFS=-14]
유튜브는 -14 LUFS 근처로 맞춘다. 실측값과 목표의 차이만큼 전체를 똑같이 올리고(volume),
넘치는 순간만 리미터로 눌러 최대를 약 -1.5 dBTP 아래로 둔다. loudnorm 동적 모드처럼 음량이 출렁이지 않는다.
영상은 다시 압축하지 않고(-c:v copy) 소리만 바꾼다. 끝나면 결과 음량을 다시 재서 보여 준다."""
import json, re, subprocess, sys


def measure(p, extra=''):
    af = (extra + ',' if extra else '') + 'loudnorm=print_format=json'
    err = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-vn', '-af', af, '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    return json.loads(re.findall(r'\{[^{}]+\}', err)[-1])


def main():
    src, dst = sys.argv[1], sys.argv[2]
    target = float(sys.argv[3]) if len(sys.argv) > 3 else -14.0
    m = measure(src)
    print(f"원본: {m['input_i']} LUFS, 최대 {m['input_tp']} dBTP")
    gain = round(target - float(m['input_i']), 2)
    print(f"올릴 양: {gain:+.2f} dB")
    ln = f"volume={gain}dB,alimiter=limit=0.8:attack=5:release=80:level=false,aresample=48000"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-map', '0', '-c:v', 'copy', '-c:s', 'copy', '-af', ln,
                    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', dst], check=True)
    r = measure(dst)
    print(f"결과: {r['input_i']} LUFS, 최대 {r['input_tp']} dBTP")


if __name__ == '__main__':
    main()
