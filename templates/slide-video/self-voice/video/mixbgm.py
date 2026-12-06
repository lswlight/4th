import subprocess,numpy as np,sys
SR=48000
def load(f,ch):
    x=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    return x.reshape(-1,ch)
v=load('video/voice_edit.wav',1)[:,0]; N=len(v)
m=load('video/bgm.mp3',2)
# trim music silence tail/head
L=len(m);F=int(4*SR)
# loop with crossfade
out=np.zeros((N+L,2),np.float32);pos=0;step=L-F
ramp=np.linspace(0,1,F)[:,None]
while pos<N:
    seg=m.copy()
    if pos>0: seg[:F]*=ramp
    seg[-F:]*=ramp[::-1]
    out[pos:pos+L]+=seg;pos+=step
mus=out[:N]
mus/= np.sqrt((mus**2).mean())+1e-9
mus*=10**(-20/20)   # music RMS -20 dBFS before ducking
# voice activity envelope
hop=480;fr=v[:N//hop*hop].reshape(-1,hop);rms=np.sqrt((fr**2).mean(1))
act=(20*np.log10(rms+1e-9)>-40).astype(float)
# hold 0.3s
k=int(0.3*SR/hop);act=np.convolve(act,np.ones(2*k+1),'same')>0
g_lo,g_hi=10**(-19/20),10**(-11/20)   # under speech / in gaps
tgt=np.where(act,g_lo,g_hi)
g=np.zeros_like(tgt);cur=g_hi
for i,t in enumerate(tgt):
    a=0.25 if t<cur else 0.04   # fast duck, slow release
    cur+= (t-cur)*a; g[i]=cur
gain=np.interp(np.arange(N),np.arange(len(g))*hop,g)
fade=np.ones(N);fi=int(3*SR);fade[:fi]=np.linspace(0,1,fi);fade[-fi:]=np.linspace(1,0,fi)
mix=v[:,None]+mus*(gain*fade)[:,None]
pk=np.abs(mix).max()
if pk>0.97: mix*=0.97/pk
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s16le','video/mix_bgm.wav'],input=mix.astype(np.float32).tobytes(),check=True)
print('done',N/SR,'peak',pk)
