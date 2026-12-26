"""Own recording of two public-domain tunes: Silent Night (1818) -> Jingle Bells chorus (1857). python3 music.py out.wav"""
import numpy as np,sys
from scipy.signal import fftconvolve,butter,sosfilt
from scipy.io import wavfile
SR=48000;T=37.0;N=int(SR*T);L=np.zeros(N+SR*4);Rr=L.copy();rng=np.random.default_rng(5)
n2=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11);f=lambda s:440*2**((12*(int(s[-1])+1)+n2[s[0]]-69)/12)
def add(x,t,g,p=0.):
    i=int(t*SR);j=min(len(L),i+len(x));x=x[:j-i];L[i:j]+=x*g*np.cos((p+1)*np.pi/4)*1.4;Rr[i:j]+=x*g*np.sin((p+1)*np.pi/4)*1.4
def bell(h,d=2.6):
    t=np.arange(int(SR*d))/SR;x=sum(a*np.sin(2*np.pi*h*m*t)*np.exp(-t*k)for m,a,k in((1,1,1.7),(2,.42,2.8),(3.01,.2,4.5),(4.2,.13,7),(6.8,.06,13)));return x*np.minimum(1,t/.003)*np.minimum(1,(d-t)/.05)
def pad(h,d):
    t=np.arange(int(SR*(d+.7)))/SR;x=sum(np.sin(2*np.pi*h*(1+c)*t*m+m)/m**1.7 for c in(-.0022,0,.0025)for m in(1,2,3,4));return x*np.minimum(1,t/.5)*np.minimum(1,np.maximum(0,(d+.7-t)/.7))
def jing(g=1):
    d=.16;t=np.arange(int(SR*d))/SR;return sosfilt(butter(2,[5200,13000],'band',fs=SR,output='sos'),rng.normal(size=len(t)))*np.exp(-t*26)*np.minimum(1,t/.004)*g
CH=dict(C=['C4','E4','G4'],G=['B3','D4','G4'],F=['C4','F4','A4']);BS=dict(C='C2',G='G2',F='F2')
def play(mel,ch,t0,q,bar,up,mg):
    t=t0
    for m in mel.split():
        n,b=m.split(':');b=float(b)
        if n!='-': add(bell(f(n)*up),t,.30*mg,.12);add(bell(f(n)*up*.5,2.),t+.004,.10*mg,-.25)
        t+=b*q
    for i,k in enumerate(ch.split()):
        x=t0+i*bar*q
        for j,h in enumerate(CH[k]): add(pad(f(h),bar*q),x,.022,(-.5,0,.5)[j])
        add(pad(f(BS[k])*2,bar*q),x,.045)
        for b in range(bar):
            for h,o in((CH[k][b%3],0),)+(((CH[k][(b+1)%3],.5),)if bar==3 else ()): add(bell(f(h)*2,1.4),x+(b+o)*q,.055,-.4+.8*((b+o)%2))
q=2.2/3
play('G4:1.5 A4:.5 G4:1 E4:3 G4:1.5 A4:.5 G4:1 E4:3 D5:2 D5:1 B4:3 C5:2 C5:1 G4:3 A4:2 A4:1 C5:1.5 B4:.5 A4:1 G4:1.5 A4:.5 G4:1 E4:3','C C C C G G C C F F C C',0.0,q,3,2,1)
q=.29;t0=26.4
play('E5:1 E5:1 E5:2 E5:1 E5:1 E5:2 E5:1 G5:1 C5:1.5 D5:.5 E5:4 F5:1 F5:1 F5:1.5 F5:.5 F5:1 E5:1 E5:1.5 E5:.5 G5:1 G5:1 F5:1 D5:1 C5:4','C C C C F C G C',t0,q,4,1,1.15)
for b in range(32): add(jing(.10 if b%2==0 else .065),t0+b*q,1,.3);add(jing(.04),t0+(b+.5)*q,1,-.3)
for h in('C5','E5','G5','C6'): add(bell(f(h),3.5),t0+32*q,.16)
w=sosfilt(butter(2,[250,900],'band',fs=SR,output='sos'),rng.normal(size=len(L)));tt=np.arange(len(L))/SR;w*=.012*(1+.6*np.sin(tt*.9))*np.clip(1-(tt-20)/6,.25,1);L+=w;Rr+=np.roll(w,900)
ir=lambda s:np.random.default_rng(s).normal(size=int(SR*2.2))*np.exp(-np.arange(int(SR*2.2))/SR*3.1)
out=[]
for x,s in((L,1),(Rr,2)): v=fftconvolve(x,ir(s))[:N];out.append(x[:N]+v*.018)
o=np.stack(out,1);o/=np.abs(o).max();o*=.8;fd=int(SR*1.1);o[-fd:]*=np.linspace(1,0,fd)[:,None];wavfile.write(sys.argv[1],SR,(o*32767).astype(np.int16))
