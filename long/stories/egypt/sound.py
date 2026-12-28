from music import *
VOICE=('bm_george',1.0);LEAD=.15;TAIL=4.5;BED=.24
CAP={'twelve fifty BC':'1250 BC'}
S=[0,1,4,5,7,8,11] # double harmonic scale on D
n=lambda d,o=0:50+12*(o+d//7)+S[d%7]
def style(st,L,r):
    o=np.zeros(int((L+4)*SR),np.float32)
    dr=lambda ms,v,step=6.:[put(o,pad(ms,step+2,i+1),i*step,v) for i in range(int(L/step)+1)]
    def tune(b,start,prob,oct=1,v=.4):
        d=4;t=start
        while t<L-1.5:
            ln=r.choice([1,1,2,3])*b
            if r.random()<prob:put(o,flute(n(d,oct),ln*1.15+.1,seed=int(t*10)%97,bend=r.choice([0,0,1])),t,v)
            d=int(np.clip(d+r.choice([-2,-1,-1,1,1,2]),0,9));t+=ln
    if st=='calm':
        b=60/72/2;dr([38,45],.32);pat=[0,2,4,7,4,2,5,4]
        for i in range(int(L/b)):
            ch=[0,0,3,1][(i//16)%4]
            if i%8!=7:put(o,pl(n(pat[i%8]+ch,0),2.4,.35),i*b,.55 if i%8 else .8)
        tune(b*2,b*16,.62,1,.26)
    if st=='dark':
        dr([26,38],.8,5);dr([39],.14,7)
        for i in range(int(L/3.2)):put(o,pl(n(int(r.choice([0,1,4,6])),-1),3.2,.25),i*3.2+r.random()*.4,.75)
        for i in range(int(L/6.4)):put(o,flute(n(int(r.choice([4,5,7,8])),0),3.2,seed=i,breath=.35,bend=1),i*6.4+2.6,.2)
    if st in('walk','dance'):
        b=60/(96 if st=='walk' else 112)/2;bass=[0,None,0,1,0,None,4,None];mel=[4,5,4,2,1,2,0,None,2,4,5,7,5,4,2,1]
        dr([38,45],.2)
        for i in range(int(L/b)):
            q=bass[i%8];bar=i//16
            if q is not None:put(o,pl(n(q,-1),1.1,.45),i*b,.9)
            m=mel[(i+(bar%3)*5)%16]
            if m is not None and bar%4!=0:put(o,pl(n(m+(2 if st=='dance' else 0),1),1.,.65),i*b,.42)
            if i%8 in(0,3,6):put(o,drum(0,i%5),i*b,.75 if i%8==0 else .5)
            if i%8 in(2,4,7):put(o,drum(1,i%5),i*b,.3)
            put(o,shaker(i%7),i*b,.14 if i%2 else .07)
        tune(b*2,b*32,.45,1,.2)
    if st=='chase':
        b=60/138/2;dr([26,33],.5,4)
        for i in range(int(L/b)):
            put(o,pl(n([0,0,1,0,0,4,1,0][i%8],-1),.6,.5),i*b,.9)
            if i%8 in(0,3,6):put(o,taiko(i%4),i*b,.85)
            if i%2:put(o,drum(1,i%5),i*b,.32)
        for i in range(int(L/(b*16))):put(o,bow(n([0,1,4,5][i%4],0),b*17,i),i*b*16,.3)
    if st=='tense':
        dr([26,27],.35,6)
        b=60/60
        for i in range(int(L/b)):put(o,taiko(2,1.,52),i*b,.6);put(o,taiko(3,.8,48),i*b+.24,.34)
        for i in range(int(L/4)):put(o,bow(n([7,8,7,8,9,8][i%6],0),4.4,i,4),i*4,.13)
    if st=='holy':
        for i in range(int(L/5)+1):put(o,pad([[38,50,57,66],[43,55,59,62],[38,50,57,62],[45,52,57,64]][i%4],7,i),i*5,.7)
        for i in range(int(L/.625)):put(o,pl([62,66,69,74,78,74,69,66][i%8]+(-2 if (i//8)%4==3 else 0),2.6,.4),i*.625,.4)
    if st=='bright':
        b=60/104/2;M=[62,66,69,74,71,69,66,64]
        for i in range(int(L/b)):
            put(o,pl([38,None,45,None,43,None,45,None][i%8] or 38,1.,.4),i*b,.6 if i%2==0 else 0);put(o,pl(M[(i*3+i//16)%8],1.4,.6),i*b,.4)
            if i%8 in(0,3,6):put(o,drum(0,i%4),i*b,.4)
            put(o,shaker(i%7),i*b,.09)
        d=2;t=b*16;P=[62,64,66,69,71,74,76,78]
        while t<L-1.5:
            ln=r.choice([1,2,2,4])*b
            if r.random()<.7:put(o,flute(P[d]+12,ln*1.1+.1,seed=int(t*9)%91),t,.17)
            d=int(np.clip(d+r.choice([-1,1,1,-2]),0,7));t+=ln
    return o
def score(dur,ch,when):
    w=when
    return song(dur,[(0,'dark'),(w('open.1'),'walk'),(w('open.3')-.2,'tense'),(w('senbi.0')-.4,'dance'),(w('senbi.3')-.2,'dark'),(w('body.0')-.4,'walk'),(w('body.4')-.2,'holy'),(w('body.5')-.2,'calm'),(w('scroll.0')-.4,'dance'),(w('scroll.6')-.3,'dark'),(w('river.0')-.3,'calm'),(w('river.6:water')-.4,'rest'),(w('apep.0')-.3,'chase'),(w('apep.5')-.3,'dark'),(w('gates.0')-.4,'walk'),(w('gates.3')-.2,'tense'),(w('gates.5')-.2,'dance'),(w('gates.10')-.2,'tense'),(w('gates.13')-.3,'dark'),(w('gates.16')-.6,'holy'),(w('hall.0')-.2,'calm'),(w('hall.3')-.2,'walk'),(w('hall.7')-.3,'rest'),(w('scale.0')-.4,'dark'),(w('scale.4')-.2,'dance'),(w('scale.6')-.2,'dark'),(w('scale.7')-.2,'tense'),(w('scale.10')-.2,'calm'),(w('scale.13')-.4,'rest'),(w('scale.14:level')-.5,'holy'),(w('think.0')-.3,'calm'),(w('reeds.0')-.4,'bright'),(w('end.0')-.4,'calm'),(w('end.2')-.2,'dark'),(w('end.3')-.2,'holy'),(w('end.5')-.4,'tense')],style)
FX=[('ping','open.0:easy',.2,dict(f=900)),('whoosh','open.1',.25,{}),('slosh','open.2',.4,{}),('rumble','open.2:snake-0.3',.45,dict(d=2)),('ping','open.2:seven+1.4',.25,dict(f=2300)),('chime','open.3:feather',.3,{}),('thud','open.3:heart+0.2',.6,{}),('creak','open.3:heart+0.4',.35,{}),('thud','open.4:eat',.7,{}),('boom','open.4:gone',.45,{}),
('chime','senbi.0:senbi',.25,{}),('ticks','senbi.2:write',.35,dict(d=1.4)),('creak','senbi.2:weigh',.25,{}),('thud','senbi.3:pressed',.6,{}),('creak','senbi.3:pressed+0.1',.45,{}),('boom','senbi.5',.4,{}),
('whoosh','body.0',.2,{}),('ticks','body.0:seventy-1.5',.35,dict(d=1.7)),('gloop','body.1:pull+0.8',.55,{}),('gloop','body.1:nose+0.3',.45,{}),('whoosh','body.1:throw',.4,{}),('thud','body.1:throw+1.3',.5,{}),('thud','body.2:liver',.45,{}),('thud','body.2:lungs',.45,{}),('thud','body.2:stomach',.45,{}),('thud','body.2:intestines',.45,{}),('tear','body.3',.25,dict(d=2.2)),('thud','body.4:bad',.5,{}),('chime','body.4:good',.25,{}),('chime','body.5',.3,dict(f=880)),('whoosh','body.5:message',.3,{}),('ping','body.6:touches',.35,{}),('wind','body.6:breathe',.35,dict(d=2)),
('tear','scroll.1',.3,{}),('whoosh','scroll.2:snakes-0.3',.25,{}),('whoosh','scroll.2:crocodiles-0.3',.25,{}),('chime','scroll.2:remembering',.25,{}),('ticks','scroll.3:half-0.4',.3,dict(d=1)),('ticks','scroll.4',.25,{}),('tear','scroll.5:wrong',.3,{}),('tear','scroll.6',.35,{}),('boom','scroll.6:empty',.5,{}),
('wind','river.0',.3,{}),('slosh','river.2',.4,{}),('rumble','river.1:lakes-0.6',.35,dict(d=3)),('slosh','river.3',.35,{}),('chime','river.4:light',.35,{}),('boom','river.5:doesnt',.45,{}),('rumble','river.6:water',.7,dict(d=3)),('slosh','river.6:water',.5,{}),
('boom','apep.0:apep',.75,{}),('rumble','apep.0',.55,dict(d=3)),('whoosh','apep.1:swallow-0.6',.45,{}),('tear','apep.2',.3,{}),('ping','apep.3',.35,{}),('boom','apep.3+1.4',.5,{}),('whoosh','apep.4+0.2',.4,{}),('whoosh','apep.4+0.6',.4,{}),('whoosh','apep.4+1',.4,{}),('slosh','apep.4:goes',.7,{}),('slosh','apep.4:boat',.4,{}),
('thud','gates.1:seven',.4,{}),('thud','gates.1:twelve',.4,{}),('thud','gates.1:twentyone',.4,{}),('ping','gates.2:knives',.35,dict(f=2400)),('thud','gates.3:pay-0.6',.35,{}),('chime','gates.3:names',.3,{}),('chime','gates.5:face',.25,{}),('chime','gates.5:eavesdropper',.25,dict(f=784)),('creak','gates.6',.6,dict(d=1.3)),('rumble','gates.6',.4,dict(d=1.6)),('whoosh','gates.7:burning-0.2',.35,{}),('whoosh','gates.7:reviler-0.2',.3,{}),('gloop','gates.7:worms-0.3',.4,{}),('creak','gates.9',.35,{}),('creak','gates.9+1.4',.35,{}),('creak','gates.9+2.6',.35,{}),('boom','gates.10:slaughters-0.5',.6,{}),('ping','gates.10:slaughters',.3,dict(f=2400)),('creak','gates.11',.3,{}),('boom','gates.12:empty',.45,{}),('wind','gates.14',.45,dict(d=5)),('chime','gates.16',.5,{}),('chime','gates.17:senbi',.45,dict(f=880)),('creak','gates.18+0.9',.5,dict(d=1.3)),
('chime','hall.0:they',.3,dict(f=440)),('ping','hall.4:killed',.2,{}),('ping','hall.4:robbed',.2,{}),('ping','hall.4:told',.2,{}),('ping','hall.5:gossiped',.2,{}),('ping','hall.5:raised',.2,{}),('ping','hall.5:talked',.2,{}),('whoosh','hall.6:fourteen-0.6',.35,{}),('boom','hall.6:fourteen',.4,{}),('wind','hall.8:hall',.25,dict(d=2.4)),
('boom','scale.0',.5,{}),('thud','scale.2:pan',.55,{}),('creak','scale.2:pan+0.1',.5,{}),('chime','scale.2:maat',.35,{}),('ticks','scale.3:writes',.4,{}),('gloop','scale.4:rumbling-0.3',.8,dict(d=1.3)),('thud','scale.5:ammit',.6,{}),('tear','scale.6:stop',.5,dict(d=1.6)),('creak','scale.7',.6,dict(d=2)),('creak','scale.7:going',.6,dict(d=1.5)),('thud','scale.8:barley',.4,{}),('thud','scale.8:farmers',.4,{}),('boom','scale.8:thumb',.5,{}),('chime','scale.10:stone',.4,dict(f=880)),('whoosh','scale.11',.3,{}),('creak','scale.14',.5,dict(d=2)),('chime','scale.14:level',.5,{}),('ticks','scale.15',.35,{}),('chime','scale.15:true',.4,dict(f=880)),('gloop','scale.15:hungry',.5,{}),
('ping','think.1:quiet',.2,{}),('slosh','reeds.0:water',.3,{}),('thud','reeds.2:somebody',.6,{}),('thud','reeds.3:dig',.4,{}),('thud','reeds.4:shabtis',.4,{}),('chime','reeds.4:here',.3,{}),('ticks','reeds.5',.3,{}),('slosh','end.0',.35,{}),('gloop','end.1:pours',.35,{}),('chime','end.1:name',.35,{}),('boom','end.2:empty',.4,{}),('ping','end.3+0.4',.35,dict(f=1300)),('ping','end.3+1.1',.35,dict(f=1300)),('ping','end.3+1.8',.35,dict(f=1300)),('ping','end.3+2.5',.35,dict(f=1300)),('chime','end.4',.35,{}),('tear','end.5:window',.6,dict(d=1.1)),('boom','end.5:skin',.6,{})]
