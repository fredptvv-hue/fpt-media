import numpy as np, subprocess, wave, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S='/tmp/claude-0/s/637800930981/scratchpad/bar/';W,H,F,D=1080,1920,30,16.0
font=lambda n,s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'%n,s)
ez=lambda t:1-(1-min(max(t,0),1))**3
T=[("EVERYONE STARTS","Bold",100,310,.1,2.35,0),("WITH THE BAR.","Bold",112,450,.6,2.35,1),
("STRENGTH","Bold",128,320,2.5,4.75,1),("Get strong on","Bold",68,500,2.85,4.75,0),("the big lifts.","Bold",68,590,2.85,4.75,0),
("CONDITIONING","Bold",118,320,5,7.25,1),("Build an engine","Bold",68,500,5.35,7.25,0),("that lasts.","Bold",68,590,5.35,7.25,0),
("PROGRESSION","Bold",118,320,7.5,9.5,1),("Add a little","Bold",68,500,7.85,9.5,0),("every week.","Bold",68,590,7.85,9.5,0),
("THE WORK CHANGES","Bold",92,320,10,12.3,0),("YOUR BODY","Bold",124,455,10.3,12.3,1),("And your mindset.","Bold",70,650,11,12.3,0),
("TRAIN LIKE","Bold",116,650,12.55,99,0),("AN ATHLETE","Bold",116,795,12.8,99,1),
("Online strength and","Bold",62,1000,13.15,99,0),("conditioning coaching","Bold",62,1085,13.15,99,0),
("Link in my bio","Medium",54,1215,13.5,99,0),("fredpt.lovable.app","Medium",42,1295,13.5,99,0),("@fredd_pt","Medium",40,1375,13.5,99,0)]
def spr(s,n,z,box):
    f=font(n,z);l,t,r,b=f.getbbox(s);p=44;im=Image.new('RGBA',(r-l+2*p,int(z*1.25)+2*p));d=ImageDraw.Draw(im)
    if box:d.rounded_rectangle((8,p-8,im.width-8,p+z*1.25),18,fill='white')
    d.text((p-l,p+z*.6),s,font=f,fill=(10,10,10) if box else 'white',anchor='lm')
    assert im.width-2*p<=960,(s,im.width);return im,p
SP=[spr(*t[:3],t[6]) for t in T]
lg=Image.open('../repo/fpt-media/brand/fpt-logo-badge.png').convert('L');w,h=lg.size;m=min(w,h)
lg=lg.crop((w//2-m//2,0,w//2-m//2+m,m)).resize((300,300),Image.LANCZOS).point(lambda v:0 if v<45 else min(255,int((v-45)*1.25)))
lg.paste(0,(0,291,300,300));lg.paste(0,(0,0,300,4))
white=Image.new('RGB',(300,300),'white');rng=np.random.default_rng(2);G=[rng.normal(0,3.5,(H,W)) for _ in range(6)]
def frame(i):
    t=i/F;A=np.asarray(Image.open(S+'fr/%04d.jpg'%i).convert('L'),float)
    if t>12.3:
        k=ez((t-12.3)/.5);b=np.asarray(Image.fromarray(A.astype('uint8')).filter(ImageFilter.GaussianBlur(9*k)),float);A=b*(1-.75*k)
    fl=sum(max(0,1-(t-c)/.12) for c in(2.5,5,7.5,10) if t>=c);A=A+G[i%6]+55*fl
    im=Image.fromarray(np.clip(A,0,255).astype('uint8')).convert('RGB')
    for(s,n,z,y,i0,o,bx),(sp,p) in zip(T,SP):
        if t<i0 or t>=o+.12:continue
        q=ez((t-i0+.03)/.28);al=q*(1 if t<o else 1-(t-o)/.12);m=sp
        if bx:c=1.18-.18*q;m=sp.resize((int(sp.width*c),int(sp.height*c)))
        im.paste(m,(int((W-m.width)/2),int(y-p-(m.height-sp.height)/2+(1-q)*46)),m.getchannel('A').point(lambda v:int(v*al)))
    if t>12.4:q=ez((t-12.4)/.5);im.paste(white,(390,290),lg.point(lambda v:int(v*q)))
    return im
R=44100;N=int(D*R);o=np.zeros(N+4*R);tt=lambda d:np.arange(int(d*R))/R;sd=[0]
def add(x,t,v=1):i=int(t*R);x=x[:len(o)-i];o[i:i+len(x)]+=x*v
def n(d,k):sd[0]+=1;return np.random.default_rng(sd[0]).normal(0,1,int(d*R))*np.exp(-tt(d)*k)
def lp(x,a):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(X/(1+(f/a)**2),len(x))
def clang(v=1):
    x=tt(1.6);return v*(sum(a*np.sin(2*np.pi*f*x)*np.exp(-x*k) for f,a,k in[(412,.5,7),(977,.4,9),(1523,.3,11),(2391,.22,14),(3710,.14,20)])+lp(n(1.6,30),2500)*1.2+np.sin(2*np.pi*(52*x+3*(1-np.exp(-x*30))))*np.exp(-x*6)*1.2)
def boom():x=tt(2.2);return np.sin(2*np.pi*(34*x+7*(1-np.exp(-x*14))))*np.exp(-x*2.1)+lp(n(2.2,7),420)*1.6
kick=lambda:np.sin(2*np.pi*(50*tt(.4)+6*(1-np.exp(-tt(.4)*30))))*np.exp(-tt(.4)*9)
tom=lambda f:np.sin(2*np.pi*(f*tt(.6)+3*(1-np.exp(-tt(.6)*18))))*np.exp(-tt(.6)*7)
def st(f,d):x=tt(d);s=sum(np.sin(2*np.pi*f*h*x*(1+.0015*c))/h for h in range(1,8) for c in(-1,1));return lp(s,900)*np.minimum(1,x*12)*np.minimum(1,(d-x)*8)
b=.625
for bar,f in enumerate([41.2,41.2,49,55,41.2]):
    t0=bar*2.5
    for q in range(8):
        if bar or q%2==0:add(st(f*(2 if q%4==3 else 1),b/2),t0+q*b/2,.10+.012*bar)
    if 1<=bar<=3:
        for q in(1.5,2,3.5):add(kick(),t0+q*b,.7)
        for q,g in((1,82),(3,82),(3.5,98)):add(tom(g),t0+q*b,.5)
        for q in range(16):add(lp(np.diff(n(.05,80),prepend=0),9000),t0+q*b/4,.10+.03*bar)
    if bar==4:
        for q in(1,2,3):add(kick(),t0+q*b,.7);add(tom(82),t0+q*b,.4)
for h in(2.5,5,7.5):add(clang(),h,.62);x=n(.42,0)*np.linspace(0,1,int(.42*R))**3;add(lp(x,3000),h-.42,.2)
add(boom(),10,1.0);add(clang(.8),10,.6);add(boom(),10.42,.35);add(boom(),12.5,.7);add(st(41.2,3.2),12.5,.13);add(st(61.7,3.2),12.5,.08)
o=np.tanh(o[:N]*.95);o*=np.minimum(1,(D-np.arange(N)/R)/1.6);o=o/np.abs(o).max()*.85
with wave.open(S+'b.wav','wb') as w:w.setparams((1,2,R,0,'NONE',''));w.writeframes((o*32767).astype('<i2').tobytes())
out=S+'2026-12-22-built-not-guessed.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',S+'b.wav','-c:v','libx264','-crf','21','-maxrate','6M','-bufsize','12M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
for i in range(480):p.stdin.write(frame(i).tobytes())
p.stdin.close();assert p.wait()==0;print(os.path.getsize(out))
