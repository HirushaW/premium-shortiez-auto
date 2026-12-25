"""Small numpy band shared by the long stories: every sound is made here, nothing is downloaded."""
import numpy as np
from sfx import *
from sfx import _t,_n,_band,_noise
def put(o,x,t,v=1.):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,len(o)-i)];o[i:i+len(x)]+=x*v
midi=lambda m:440*2**((m-69)/12)
_c={}
def pl(m,d=1.8,b=.5):
    k=(m,d,b)
    if k not in _c:_c[k]=pluck(midi(m),d,int(m),b).astype(np.float32)
    return _c[k]
def flute(m,d,vib=5.2,breath=.12,seed=1,bend=0.):
    t=_t(d);f=midi(m)*(1+.006*np.sin(2*np.pi*vib*t)*np.minimum(1,t/.5))*2**(-bend/12*np.exp(-t*9));p=2*np.pi*np.cumsum(f)/SR
    x=np.sin(p)+.32*np.sin(2*p)+.12*np.sin(3*p)+breath*_n(_band(_noise(len(t),seed),midi(m)*.8,midi(m)*4))
    return (x*np.minimum(1,t/.09)*np.minimum(1,(d-t)/.18)).astype(np.float32)*.6
def bow(m,d,seed=1,bright=6):
    t=_t(d);p=np.cumsum(midi(m)*(1+.004*np.sin(2*np.pi*5.4*t+seed)))/SR
    x=sum(np.sin(2*np.pi*k*p)/k**1.25 for k in range(1,bright));return _n(x*np.minimum(1,t/(d*.25))*np.minimum(1,(d-t)/(d*.3)))
def pad(ms,d,seed=1):
    t=_t(d);x=sum(np.sin(2*np.pi*midi(m)*(1+q)*t+seed*m)+.25*np.sin(4*np.pi*midi(m)*(1-q)*t) for m in ms for q in(-.0016,.0019))
    return _n(x*np.minimum(1,t/(d*.3))*np.minimum(1,(d-t)/(d*.35)))
def drum(hi=0,seed=1):
    t=_t(.5);f=(95 if not hi else 230)+(80 if not hi else 200)*np.exp(-t*45);return _n(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*(9 if not hi else 20))+(.35 if not hi else .7)*_n(_band(_noise(len(t),seed),700 if hi else 150,6000 if hi else 2000))*np.exp(-t*(50 if not hi else 34)))
def shaker(seed=1,d=.13,lo=4200,hi=11000):
    t=_t(d);return _n(_band(_noise(len(t),seed),lo,hi)*np.sin(np.pi*np.minimum(1,t/d))**2)
def bell(m,d=2.4):
    t=_t(d);return _n(sum(a*np.sin(2*np.pi*midi(m)*k*t)*np.exp(-t*q) for k,a,q in((1,1,1.9),(2.76,.35,3.4),(5.4,.14,7))))
def room(x,d=1.9,wet=.26,seed=3):
    """Plain hall echo so that the dry instruments sit in one space."""
    n=int(d*SR);r=np.random.default_rng(seed).standard_normal(n).astype(np.float32)*np.exp(-np.arange(n)/SR*3.2/d*1.6);r=_band(r,180,4200).astype(np.float32);r/=np.sqrt((r**2).sum())
    N=1<<int(np.ceil(np.log2(len(x)+n)));y=np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(r,N),N)[:len(x)].astype(np.float32);return x*(1-wet*.4)+y*wet
def song(dur,parts,fn,xf=1.2):
    """parts=[(t0,style,key...)]; fn(style,length,rng,*rest) returns one stretch of music. Neighbours overlap for xf seconds."""
    o=np.zeros(int((dur+3)*SR),np.float32)
    for i,(t0,st,*rest) in enumerate(parts):
        t1=parts[i+1][0] if i+1<len(parts) else dur+1.5
        if st=='rest' or t1<=t0:continue
        L=t1-t0+xf;x=fn(st,L,np.random.default_rng(50+i),*rest)[:int(L*SR)];x=np.pad(x,(0,max(0,int(L*SR)-len(x))));rms=np.sqrt((x**2).mean())+1e-6;x=x/rms*.12
        k=int(xf*SR);x[:k]*=np.linspace(0,1,k)**.7;x[-k:]*=np.linspace(1,0,k)**.7;put(o,x,t0)
    return room(o)
def mixroot(S,root):return lambda d,o=0:root+12*(o+d//len(S))+S[d%len(S)]
def lead(o,L,n,r,b,start,prob,oct,v,fl,lo=0,hi=9,lens=(1,1,2,3)):
    d=(lo+hi)//2;t=start
    while t<L-1.5:
        ln=r.choice(lens)*b
        if r.random()<prob:put(o,fl(n(d,oct),ln*1.15+.1,int(t*10)%97),t,v)
        d=int(np.clip(d+r.choice([-2,-1,-1,1,1,2]),lo,hi));t+=ln
