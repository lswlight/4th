import json, subprocess, numpy as np, os
from faster_whisper import WhisperModel
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=4)
out = {}
for n in (3, 17, 37, 173):
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{R}/narr/redo/{n:03d}.wav', '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    segs, _ = M.transcribe(a, language='ko', beam_size=5, word_timestamps=True, condition_on_previous_text=False)
    out[n] = [(w.start, w.end, w.word) for s in segs for w in s.words]
json.dump(out, open(f'{R}/narr/stt/redo_words.json', 'w'), ensure_ascii=False)
print({k: len(v) for k, v in out.items()})
