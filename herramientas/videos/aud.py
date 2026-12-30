# Música suave + efectos: python3 aud.py _c1.json a.wav semilla
import sys,json,numpy as np,wave
I=json.load(open(sys.argv[1]));seed=int(sys.argv[3]) if len(sys.argv)>3 else 0;SR=44100
dur=sum(s['d'] for s in I);N=int(dur*SR)+SR;x=np.zeros(N);fx=np.zeros(N)
keys=[[60,64,67,71],[57,60,64,67],[53,57,60,64],[55,59,62,65]];shift=[0,2,-3,5,-2][seed%5];bpm=[88,92,84,96,90][seed%5]
beat=60/bpm;f=lambda m:440*2**((m+shift-69)/12)
def env(n,a=.02,r=.3):
    t=np.arange(n)/SR;e=np.minimum(1,t/a)*np.exp(-t/r);return e
bar=4*beat;nb=int(dur/bar)+2
for b in range(nb):
    ch=keys[b%4];t0=int(b*bar*SR);n=int(bar*SR)
    t=np.arange(n)/SR;pad=sum(np.sin(2*np.pi*f(m)*t)+.3*np.sin(4*np.pi*f(m)*t) for m in ch)/len(ch)
    pad*=np.minimum(1,t/.4)*np.minimum(1,(bar-t)/.4)*.10
    seg=x[t0:t0+n];seg+=pad[:len(seg)]
    for q in range(8):  # arpegio
        m=ch[q%4]+12;s0=t0+int(q*beat/2*SR);nn=int(beat*SR);tt=np.arange(nn)/SR
        tone=np.sin(2*np.pi*f(m)*tt)*env(nn,.005,.25)*.05;seg2=x[s0:s0+nn];seg2+=tone[:len(seg2)]
    for q in range(4):  # pulso suave
        s0=t0+int(q*beat*SR);nn=int(.18*SR);tt=np.arange(nn)/SR
        k=np.sin(2*np.pi*(90-200*tt)*tt)*np.exp(-tt/.07)*.12;seg3=x[s0:s0+nn];seg3+=k[:len(seg3)]
# efectos
def sfx(kind,t0):
    s0=int(t0*SR);nn=int(.35*SR);tt=np.arange(nn)/SR
    if kind=='pop': y=np.sin(2*np.pi*(700+900*tt)*tt)*np.exp(-tt/.05)*.22
    elif kind=='t': y=np.sin(2*np.pi*1200*tt)*np.exp(-tt/.025)*.14
    elif kind=='wh': y=np.random.RandomState(1).randn(nn)*np.sin(np.pi*tt/.35)*.05
    elif kind=='ok': y=(np.sin(2*np.pi*f(72)*tt)+np.sin(2*np.pi*f(76)*tt*(tt>.08)))*np.exp(-tt/.15)*.12
    elif kind=='no': y=np.sin(2*np.pi*(260-80*tt)*tt)*np.exp(-tt/.12)*.16
    else: nn=int(1.2*SR);tt=np.arange(nn)/SR;y=sum(np.sin(2*np.pi*f(m)*tt) for m in (72,76,79,84))*np.exp(-tt/.5)*.07
    seg=fx[s0:s0+len(y)];seg+=y[:len(seg)]
acc=0
for s in I:
    for t0,k in s['sfx']: sfx(k,acc+t0)
    acc+=s['d']
MUS=float(sys.argv[4]) if len(sys.argv)>4 else .4
x=x/max(1e-9,np.abs(x).max())*MUS+fx*1.5;x=x[:int(dur*SR)];fade=int(2*SR);x[-fade:]*=np.linspace(1,0,fade);pk=np.abs(x).max();x=x/pk*.95 if pk>.95 else x
w=wave.open(sys.argv[2],'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
print('audio',round(dur,1))
