"""작은 소리 도우미: wav 읽기, 쓰기, 16kHz로 바꾸기 (numpy만 씀)."""
import wave
import numpy as np


def read(path):
    """16비트 wav → (소리 배열 -1~1, 샘플 수/초). 두 채널이면 한 채널로 섞는다."""
    w = wave.open(path)
    sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
    if sw != 2:
        raise SystemExit(f"{path}: 16비트 wav만 읽습니다. ffmpeg -i 원본 -ac 1 -sample_fmt s16 새.wav 로 바꾸세요.")
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
    if ch > 1:
        x = x.reshape(-1, ch).mean(1)
    return x, sr


def write(path, x, sr):
    w = wave.open(path, "wb")
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    w.close()


def to16k(x, sr):
    if sr == 16000:
        return x.astype(np.float32)
    n = int(len(x) * 16000 / sr)
    return np.interp(np.arange(n) * sr / 16000, np.arange(len(x)), x).astype(np.float32)
