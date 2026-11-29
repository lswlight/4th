# 원본 full.mp3 의 구간을 다시 만든 r0~r4 로 바꿔 끼운다 → full_v2.wav
import subprocess,numpy as np,wave
SR=44100
def load(f):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(raw,np.int16).astype(np.float32)
def trim(a,th=0.01):
    idx=np.where(np.abs(a)>th*32768)[0];return a[max(0,idx[0]-int(.02*SR)):idx[-1]+int(.05*SR)]
full=load('full.mp3')
# (자를 시작, 끝(원본 초), 대체 파일)  — 앞뒤 무음 가운데서 자른다
CUT=[(147.75,153.43,'r5b.mp3'),(158.37,163.46,'r0_fast.wav'),(167.82,175.22,'r1.mp3'),(187.50,216.20,'r2.mp3'),(265.95,290.30,'r3.mp3'),(325.10,332.00,'r6d.mp3'),(341.80,350.86,'r4.mp3')]
out=[];pos=0;pad=np.zeros(int(.2*SR),np.float32)
for s,e,f in CUT:
    a,b=int(s*SR),int(e*SR);out.append(full[pos:a])
    orig=full[a:b];new=trim(load(f))
    g=np.sqrt(np.mean(orig**2))/np.sqrt(np.mean(new**2));new=new*g
    out+= [pad,new,pad];pos=b;print(f,f'{e-s:.2f}s -> {len(new)/SR+.4:.2f}s gain {g:.2f}')
out.append(full[pos:]);y=np.clip(np.concatenate(out),-32768,32767).astype(np.int16)
w=wave.open('full_v2.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(y.tobytes());w.close()
print('total',len(y)/SR)
