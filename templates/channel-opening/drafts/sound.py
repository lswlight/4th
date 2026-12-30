import sys,wave,numpy as np
SR=48000;N=SR*5;v=sys.argv[1];M=np.zeros((N,2));rng=np.random.default_rng(5)
def T(d):return np.arange(int(SR*d))/SR
def put(t,s,g,p=0.):
    i=int(t*SR);s=s[:N-i];M[i:i+len(s)]+=np.stack([s*(1-max(0,p)),s*(1+min(0,p))],1)*g
hz=lambda m:440*2**((m-69)/12)
def band(x,lo,hi):
    F=np.fft.rfft(x);q=np.maximum(np.fft.rfftfreq(len(x),1/SR),1);return np.fft.irfft(F*np.exp(-(np.log(q/(lo*hi)**.5)/np.log((hi/lo)**.5))**2),len(x))
def noise(d,lo,hi):
    n=band(rng.standard_normal(int(SR*d)),lo,hi);return n/np.abs(n).max()
def kick(f=48,d=.4):
    t=T(d);return np.sin(2*np.pi*(f*t+110*(1-np.exp(-38*t))/38))*np.exp(-8*t)*np.minimum(1,t/.001)
def clap():
    t=T(.25);return noise(.25,900,4200)*(np.exp(-24*t)+.5*np.exp(-300*(t-.012)**2*50))
def hat():return noise(.06,6000,14000)*np.exp(-70*T(.06))
def whoosh(d,lo,hi,pk):
    k=T(d)/d;return noise(d,lo,hi)[:len(k)]*np.where(k<pk,(k/pk)**2,((1-k)/(1-pk))**1.6)
def keys(m,d=1.6):
    t=T(d);f=hz(m);return np.sin(2*np.pi*f*t+1.6*np.exp(-6*t)*np.sin(2*np.pi*f*2*t))*np.exp(-2.6*t)*np.minimum(1,t/.004)
def saw(m,d,cut):
    t=T(d);s=sum(((hz(m)*(1+e)*t)%1-.5) for e in(-.004,0,.005));return band(s,60,cut)*3
def pad(ms,d,a,r):
    t=T(d);s=sum(np.sin(2*np.pi*hz(m)*t+.8*np.sin(2*np.pi*hz(m)*t+.3*np.sin(2*np.pi*.7*t))) for m in ms);return s*np.minimum(1,t/a)*np.minimum(1,(d-t)/r)
if v=='a':                                   # 딸깍 불 켜는 소리 → 창문이 켜지는 잔소리 → 따뜻한 화음
    put(.06,noise(.03,1500,6000)*np.exp(-160*T(.03)),.5);put(.075,kick(120,.08),.25)
    put(.1,pad([48,55],3.3,1.6,.5),.09);put(.5,whoosh(2.2,200,2600,.8),.22)
    for i in range(110):
        x=rng.random()**.7;put(.55+x*2.2,noise(.018,2500,8000)*np.exp(-260*T(.018)),.05+.09*x,rng.uniform(-.8,.8))
    for i in range(16):put(1.1+i*.115,keys([72,76,79,83,84,88][i%6]+(12 if i>9 else 0),.7),.035+.004*i,rng.uniform(-.6,.6))
    put(3.05,kick(44,.7),.75);put(3.05,pad([48,55,60,64,67,71],1.95,.05,1.1),.085)
    for m,p in[(60,0),(67,-.3),(71,.3),(76,0)]:put(3.05,keys(m,1.9),.17,p)
    put(3.4,keys(84,1.5),.12,.2);put(3.65,keys(88,1.3),.10,-.2)
if v=='b':                                   # 글자가 솟을 때마다 쿵·층층이 드르륵
    put(0,pad([53,60],2.2,.3,.6),.06)
    for i,m in enumerate([65,69,72,77]):
        t=.3+i*.38;put(t,kick(52+3*i,.5),.75);put(t,keys(m,1.1),.24,-.4+.27*i);put(t,keys(m-12,1.1),.17);put(t,clap(),.10)
        for j in range(7):put(t+.02+j*.026,noise(.02,900+350*j,3500+500*j)*np.exp(-200*T(.02)),.13,-.4+.27*i)
    put(1.95,whoosh(1.25,250,3500,.8),.3)
    for t in(2.0,2.38,2.76):put(t,hat(),.10)
    put(3.2,kick(44,.8),.95);put(3.2,clap(),.3)
    for m,p in[(53,0),(60,-.2),(65,.2),(69,-.3),(72,.3),(77,0)]:put(3.2,keys(m,1.8),.17,p)
    put(3.2,pad([53,60,65,69],1.8,.04,1.),.05)
if v=='c':                                   # 드럼과 베이스, 120bpm
    for i,m in enumerate([36,36,39,41]):
        t=i*.5+.02;put(t,kick(46,.4),.95);put(t,saw(m,.32,500)*np.exp(-5*T(.32)),.5);put(t,sum(keys(m+k,.4) for k in(24,31,36)),.10,-.4+.27*i)
        put(t+.25,hat(),.22);put(t+.125,hat(),.09)
        if i%2:put(t,clap(),.45)
    for i,m in enumerate([48,51,53,55]):
        t=2+i*.25;put(t,kick(50,.25),.8);put(t,saw(m-12,.2,700)*np.exp(-8*T(.2)),.5);put(t,sum(keys(m+k,.3) for k in(12,19,24)),.12,-.4+.27*i);put(t+.125,hat(),.2);put(t,clap(),.12+.08*i)
    put(2.4,whoosh(.65,500,6000,.92),.25)
    put(3,kick(42,.8),1.1);put(3,clap(),.5);put(3,saw(36,1.4,420)*np.exp(-2.4*T(1.4)),.6)
    for m,p in[(48,0),(55,-.2),(60,.2),(63,-.3),(67,.3),(72,0)]:put(3,keys(m,1.7),.15,p)
    put(3.75,whoosh(.4,1200,7000,.3),.16);put(4.0,hat(),.2);put(4.25,keys(84,.7),.10)
D=M.copy()
for d,g in[(.037,.15),(.061,.12),(.097,.09),(.151,.06),(.223,.04)]:
    k=int(d*SR);M[k:]+=D[:-k,::-1]*g
f=int(.3*SR);M[-f:]*=np.linspace(1,0,f)[:,None]**1.4
M=np.tanh(M*1.3);M*=.8/np.abs(M).max()
with wave.open(sys.argv[2],'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((M*32767).astype('<i2').tobytes())
