"""Original beat per Story. python3 beat.py seed seconds out.wav [scene_seconds]
Tempo locks to the scene cuts. The seed picks groove, key and sounds, so no two Stories share a track."""
import sys, wave, zlib, numpy as np
seed,D,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]; SD=2.9
r=np.random.default_rng(zlib.crc32(seed.encode())); R=44100; N=int(D*R); o=np.zeros(N+3*R); tt=lambda d:np.arange(int(d*R))/R
def add(x,t,v):
    i=int(t*R)
    if i<N: x=x[:len(o)-i]; o[i:i+len(x)]+=x*v
def lp(x,a): f=np.fft.rfftfreq(len(x),1/R); return np.fft.irfft(np.fft.rfft(x)/(1+(f/a)**2),len(x))
nz=lambda d,k:r.normal(0,1,int(d*R))*np.exp(-tt(d)*k)
beats=int(r.choice([4,5,6])); q=SD/beats/4   # 83, 103 or 124 BPM
groove={4:([0,3,6,10],[4,12]),5:([0,6,10,14],[4,12]),6:([0,4,8,12,16,20],[4,12,20])}[beats]
root=36.7*2**(r.integers(0,8)/12); mel=[0,3,5,7,10,12]; line=[int(r.choice(mel)) for _ in range(8)]
kf,kd=r.uniform(42,54),r.uniform(5,9); kx=tt(.5); K=np.sin(2*np.pi*(kf*kx+8*(1-np.exp(-kx*26))))*np.exp(-kx*kd)
sx=tt(.3); SN=nz(.3,r.uniform(12,24))*.5+np.sin(2*np.pi*r.uniform(160,220)*sx)*np.exp(-sx*20)*.5
tone=r.integers(0,3); ho=int(r.choice([1,2])); T=beats*4; bright=r.uniform(900,2600)
def bass(f,d): x=tt(d); return np.tanh(2*np.sin(2*np.pi*f*x)+.4*np.sin(4*np.pi*f*x))*np.exp(-x*1.5)*np.minimum(1,(d-x)*25)
def pl(f,d=.5):
    x=tt(d); w=[np.sin(2*np.pi*f*x),np.sign(np.sin(2*np.pi*f*x))*.5,2*((f*x)%1)-1][tone]; return lp(w,bright)*np.exp(-x*7)
bars=int(np.ceil(D/SD))
for b in range(bars):
    t0=b*SD; last=t0>=(bars-1)*SD-.01
    for s in groove[0]: add(K,t0+s*q,.9)
    if b: [add(SN,t0+s*q,.42) for s in groove[1] if s<T]
    for s in range(0,T,ho): add(np.diff(nz(.05,70),prepend=0),t0+s*q,.16 if s%4 else .24)
    for s in groove[0][::2]: add(bass(root*2**([0,0,3,-2,0,5][b%6]/12),q*4.5),t0+s*q,.34)
    for i,m in enumerate(line):
        if i*3<T and b: add(pl(root*4*2**(m/12)),t0+i*3*q,.13)
    add(nz(1.4,3.5),t0,.07); add(lp(nz(.35,0)*np.linspace(0,1,int(.35*R))**3,4000),t0+SD-.35,.12)
o=np.tanh(o[:N]*.9)*np.minimum(1,(D-np.arange(N)/R)/1.3); o*=.85/np.abs(o).max()
w=wave.open(out,'wb'); w.setparams((1,2,R,0,'NONE','')); w.writeframes((o*32767).astype('<i2').tobytes()); w.close()
