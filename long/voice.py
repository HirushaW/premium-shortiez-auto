"""Voice, word times, music and sounds for a long story.  voice.py <story folder>  -> build/voice.wav, timeline.json, audio.m4a, captions.srt"""
import sys,os,re,json,hashlib,subprocess,importlib.util,difflib
import numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));D=os.path.abspath(sys.argv[1]);B=D+'/build';os.makedirs(B,exist_ok=True);sys.path.insert(0,H)
M=os.environ.get('KOKORO_DIR',H+'/voice-model')  # filled by tools/get_voice.py
import sfx
def imp(p,n):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
S=imp(D+'/script.py','script');C=imp(D+'/sound.py','sound');SR=24000;V,SP=C.VOICE
_k=None
def say(text):
    global _k
    c=M+'/cache';os.makedirs(c,exist_ok=True);p=f"{c}/{hashlib.md5(f'L1|{V}|{SP}|{text}'.encode()).hexdigest()[:16]}"
    if not os.path.exists(p+'.json'):
        if _k is None:
            from kokoro_onnx import Kokoro
            _k=Kokoro(M+'/kokoro-q8-timed.onnx',M+'/voices.bin')
        a,sr,tm=_k.create_timed(getattr(C,'SAY',{}).get(text,text),voice=V,speed=SP,lang='en-us',sentence_pause=.22,clause_pause=.05)
        said=getattr(C,'SAY',{}).get(text,text);P='.,:;!?"“”—…'
        snd=[x for x in tm if x.phoneme.strip() and x.phoneme not in P];words=said.split();own,first='',[]
        for w in words:first.append(len(own));own+=re.sub(r'[\s.,:;!?"“”—…]','',_k.tokenizer.phonemize(w,'en-us'))
        real=''.join(x.phoneme for x in snd);mp={}
        for i,j,n in difflib.SequenceMatcher(None,own,real,autojunk=False).get_matching_blocks():
            for k in range(n):mp[i+k]=j+k
        mp[len(own)]=len(real);ks=sorted(mp)
        def at(i):
            lo=max([k for k in ks if k<=i],default=None);hi=min(k for k in ks if k>=i)
            return (0 if i==0 else mp[hi]) if lo is None else mp[lo] if lo==hi else round(mp[lo]+(mp[hi]-mp[lo])*(i-lo)/(hi-lo))
        st=[at(i) for i in first]+[len(real)];o=[]
        for n,w in enumerate(words):
            x,y=min(st[n],len(snd)-1),max(st[n],st[n+1]-1);o.append([w,float(snd[x].start),float(snd[min(y,len(snd)-1)].end)])
        sf.write(p+'.wav',a,sr);json.dump(o,open(p+'.json','w'))
    return sf.read(p+'.wav')[0].astype(np.float32),json.load(open(p+'.json'))
t=C.LEAD;ch=[np.zeros(int(t*SR),np.float32)];words=[];lines=[];chap=[]
for name,L in S.CH:
    chap.append([name,round(t,3),len(lines)])
    for text,gap in L:
        a,w=say(text);i=len(lines);lines.append([round(t,3),round(t+len(a)/SR,3),text])
        words+=[dict(w=x,t0=round(t+p,3),t1=round(t+q,3),line=i) for x,p,q in w];ch+=[a,np.zeros(int(gap*SR),np.float32)];t+=len(a)/SR+gap
ch.append(np.zeros(int(C.TAIL*SR),np.float32));v=np.concatenate(ch);dur=len(v)/SR
def when(c):
    m=re.fullmatch(r'(\w+)\.(\d+)(?::([a-z0-9]+))?([+-][\d.]+)?',c);b=next(x[2] for x in chap if x[0]==m[1])+int(m[2])
    return (lines[b][0] if not m[3] else next(x['t0'] for x in words if x['line']==b and re.sub(r'\W','',x['w'].lower()).startswith(m[3])))+float(m[4] or 0)
json.dump(dict(duration=dur,lines=lines,words=words,chapters=chap),open(B+'/timeline.json','w'))
sub=getattr(C,'CAP',{})
def cap(x):
    for a,b in sub.items():x=x.replace(a,b)
    return x
n=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t%3600//60,t%60,t%1*1000)
srt=[]
def cut(q,mx=76):
    """One caption per sentence; long ones are split evenly, at a comma where there is one."""
    T=lambda r:len(' '.join(w['w'] for w in r))
    if T(q)<=mx or len(q)<4:return [q]
    k=min(range(2,len(q)-1),key=lambda k:abs(T(q[:k])-T(q[k:]))-(26 if q[k-1]['w'][-1] in ',;:' else 0)+(14 if q[k-1]['w'].lower() in('the','a','of','to','and','in','you','is','that','his','her','your') else 0))
    return cut(q[:k],mx)+cut(q[k:],mx)
for i,(a,b,x) in enumerate(lines):
    W=[w for w in words if w['line']==i];cur=[]
    for j,w in enumerate(W):
        cur.append(w)
        if re.search(r'[.?!]$',w['w']) or j==len(W)-1:
            srt+=[(r[0]['t0'],r[-1]['t1'],cap(' '.join(z['w'] for z in r))) for r in cut(cur)];cur=[]
json.dump(srt,open(B+'/caps.json','w'))
open(B+'/captions.srt','w').write('\n'.join(f"{i+1}\n{n(a)} --> {n(b)}\n{x}\n" for i,(a,b,x) in enumerate(srt)))
print('%.1f s'%dur,len(words),'words',[(c[0],round(c[1],1)) for c in chap])
if '--voice' in sys.argv:sys.exit()
N=len(v);fx=np.zeros(N+SR*10,np.float32)
for q,(name,at,vol,args) in enumerate(C.FX):
    try:tt=when(at)
    except StopIteration:sys.exit('no word for '+at)
    s=getattr(C,name,None) or getattr(sfx,name);s=s(seed=q+1,**args)*vol;i=max(0,int(tt*SR));m=min(len(s),len(fx)-i)
    if m>0:fx[i:i+m]+=s[:m]
fx=fx[:N];bed=C.score(dur,{c[0]:c[1] for c in chap},when)[:N]
def band(x):
    o=np.empty(len(x));K=SR*40
    for i in range(0,len(x),K):
        s=x[i:i+K];F=np.fft.rfft(s);q=np.fft.rfftfreq(len(s),1/SR);F[(q<300)|(q>4000)]=0;o[i:i+K]=np.fft.irfft(F,len(s))
    return o
bg=bed*C.BED+fx*.85;vb,bb=band(v),band(bg);g=np.ones(N);rms=lambda x:np.sqrt(np.mean(x**2)+1e-12)
for a,b,_ in lines:
    i,j=max(0,int((a-.08)*SR)),int(b*SR);g[i:j]=min(.8,rms(vb[i:j])/rms(bb[i:j])*10**(-15/20))
k=int(.25*SR);ker=np.ones(k)/k;cs=np.cumsum(np.r_[0,np.pad(g,(k//2,k-k//2),mode='edge')]);g=((cs[k:]-cs[:-k])/k)[:N]
mix=np.tanh((v*.95+bg*g)*1.05);f=int(1.2*SR);mix[-f:]*=np.linspace(1,0,f);sf.write(B+'/mix.wav',mix,SR)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',B+'/mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k',B+'/audio.m4a'],check=True)
