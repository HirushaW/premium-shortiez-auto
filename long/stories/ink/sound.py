from music import *
VOICE=('bf_emma',.98);LEAD=.2;TAIL=4.5;BED=.24;CAP={};SAY={}
P=mixroot([0,2,4,7,9],50);M=mixroot([0,3,5,7,10],50) # bright and dark pentatonic
xiao=lambda m,d,s:flute(m,d,4.6,.22,s,(s%3==0)*1.6)
erhu=lambda m,d,s:bow(m,d,s,9)
def style(st,L,r):
    o=np.zeros(int((L+4)*SR),np.float32)
    def zheng(t,m,v=.6,d=2.6):put(o,pl(m,d,.75),t,v)
    def gliss(t,n,v=.28):
        for i in range(9):put(o,pl(n(i,0),1.8,.75),t+i*.055,v)
    if st in('road','sad'):
        n=P if st=='road' else M;b=60/(76 if st=='road' else 58)/2;pat=[0,3,5,7,8,7,5,3]
        for i in range(int(L/b)):
            c=[0,2,0,3][(i//16)%4]
            if i%16==15:gliss(i*b,n)
            elif st=='road' or i%2==0:zheng(i*b,n(pat[i%8]+c,0),.5 if i%8 else .8)
        lead(o,L,n,r,b*2,b*8,.68,1,.3 if st=='road' else .22,xiao if st=='road' else erhu)
        for i in range(int(L/6)+1):put(o,pad([38,45],8,i),i*6,.2)
    if st in('eerie','still'):
        for i in range(int(L/5)+1):put(o,pad([26,38,39] if i%2 else [26,38,45],7,i),i*5,.75)
        for i in range(int(L/2.3)):
            m=M(int(r.choice([0,1,3,4,6])),0);zheng(i*2.3+r.random()*.3,m,.55,3.2)
            if st=='eerie' and i%3==1:put(o,erhu(M(int(r.choice([6,7,8])),0)+(1 if i%2 else 0),2.6,i),i*2.3+.7,.2)
        if st=='eerie':
            for i in range(int(L/4.6)):put(o,bell(int(r.choice([74,75,81])),2.6),i*4.6+1.1,.1)
    if st=='chase':
        b=60/132/2
        for i in range(int(L/b)):
            if i%8 in(0,3,4,6):put(o,taiko(i%4,1.1,66),i*b,.8 if i%8==0 else .5)
            put(o,drum(1,i%5),i*b,.3 if i%2 else .14)
            zheng(i*b,M([0,0,3,0,5,0,3,4][i%8],-1),.6,.8)
            if i%32==24:gliss(i*b,M,.35)
        for i in range(int(L/(b*8))):put(o,erhu(M([5,6,5,8][i%4],0),b*8.4,i),i*b*8,.24)
    if st=='market':
        b=60/108/2;mel=[0,2,3,5,3,2,0,None,5,7,5,3,2,3,0,None]
        for i in range(int(L/b)):
            m=mel[(i+(i//32)*4)%16]
            if m is not None:zheng(i*b,P(m,1),.42,1.2)
            if i%4==0:zheng(i*b,P([0,3,2,4][(i//16)%4],-1),.6,1.6)
            if i%8 in(3,6,7):put(o,drum(1,i%5),i*b,.26)
            if i%16==0:put(o,bell(81,1.4),i*b,.12)
        lead(o,L,P,r,b*2,b*32,.5,1,.2,xiao)
    if st=='warm':
        for i in range(int(L/5)+1):put(o,pad([[38,50,57,64],[43,55,59,62],[47,54,57,62],[45,52,57,64]][i%4],7,i),i*5,.65)
        b=.62
        for i in range(int(L/b)):zheng(i*b,P([0,2,4,5,7,5,4,2][i%8],1),.36)
        lead(o,L,P,r,b*2,5,.7,1,.26,xiao)
    return o
def score(dur,ch,w):
    return song(dur,[(0,'eerie'),(w('open.5')-.3,'road'),(w('author.0')-.3,'market'),(w('road.0')-.4,'road'),(w('wife.0')-.3,'sad'),(w('wife.3')-.2,'rest'),(w('priest.0')-.4,'market'),(w('priest.2')-.2,'still'),(w('priest.4')-.2,'road'),(w('window.0')-.4,'eerie'),(w('whisk.0')-.4,'chase'),(w('whisk.0:finds')-.3,'still'),(w('whisk.2')-.2,'road'),(w('night.0')-.4,'still'),(w('night.3')-.2,'eerie'),(w('night.4:goes')+1,'rest'),(w('night.5')-.1,'eerie'),(w('night.7')-.2,'chase'),(w('night.8')-.2,'still'),(w('hunt.0')-.4,'chase'),(w('hunt.1')-.3,'still'),(w('hunt.3')-.3,'chase'),(w('hunt.7')-.3,'road'),(w('beggar.1')-.3,'sad'),(w('beggar.3')-.3,'market'),(w('beggar.4')-.2,'sad'),(w('beggar.7')-.2,'still'),(w('beggar.8')-.2,'rest'),(w('beggar.10')-.2,'eerie'),(w('heart.0')-.4,'sad'),(w('heart.2')-.1,'eerie'),(w('heart.3')-.2,'warm'),(w('think.0')-.3,'road'),(w('think.3')-.3,'sad'),(w('think.4')-.3,'warm'),(w('end.0')-.4,'still')],style)
F=dict
FX=[('thud','open.0:wall',.3,F()),('creak','open.1:teeth-0.2',.3,F()),('tear','open.2:painting',.14,F(d=2)),('whoosh','open.3:shakes',.5,F()),('whoosh','open.3:shakes+0.45',.4,F()),('tear','open.3:puts',.4,F()),('boom','open.4',.4,F()),('chime','open.5:hero',.25,F()),
('thud','author.0:failing',.4,F()),('ticks','author.2',.3,F(d=2)),('chime','author.2:painted',.35,F()),('ticks','road.0:hurrying-0.6',.25,F(d=2)),('ping','road.3',.2,F()),('whoosh','road.4:ran',.25,F()),('creak','road.5',.25,F()),('chime','wife.0:chen',.3,F()),
('ping','priest.0:stops',.3,F()),('wind','priest.2',.5,F(d=4)),('whoosh','priest.4:beautiful-1',.2,F()),('thud','priest.5:locked',.6,F()),
('thud','window.0+1.6',.35,F()),('creak','window.0:creeps',.25,F()),('boom','window.2',.55,F()),('ping','window.2:teeth',.35,F(f=2300)),('tear','window.3:paints',.14,F(d=1.6)),('tear','window.3:other-0.6',.14,F(d=1.2)),('ticks','window.5',.2,F(d=2)),
('ticks','whisk.0',.4,F(d=2.6)),('thud','whisk.0:falls',.4,F()),('wind','whisk.1:searching',.3,F(d=3)),('chime','whisk.2:whisk',.3,F()),('boom','whisk.3',.35,F()),
('wind','night.0',.35,F(d=4)),('ticks','night.1:soft',.3,F(d=1.2)),('creak','night.3:grinding',.6,F(d=1.4)),('wind','night.4:goes',.4,F(d=3)),('boom','night.5',.8,F()),('tear','night.7',.8,F(d=1)),('boom','night.7:breaks',.8,F()),('thud','night.7:door',.6,F()),('tear','night.7:tears',.7,F(d=.9)),('gloop','night.7:heart',.5,F()),('wind','night.8',.4,F(d=2)),
('whoosh','hunt.0',.3,F()),('thud','hunt.2:knocked',.6,F()),('thud','hunt.2:knocked+0.25',.6,F()),('ping','hunt.3:sword',.35,F()),('whoosh','hunt.5:strikes',.6,F()),('thud','hunt.5:falls',.6,F()),('tear','hunt.5:skin',.7,F(d=1.1)),('gloop','hunt.5:grunting',.6,F()),('whoosh','hunt.6',.6,F()),('ping','hunt.6:cork',.5,F(f=700)),('wind','hunt.6:breathes',.7,F(d=3)),('tear','hunt.7:rolls',.35,F(d=1.6)),
('chime','beggar.0:end',.35,F(f=440)),('thud','beggar.1:begs',.3,F()),('thud','beggar.6:hits',.6,F()),('thud','beggar.6:hits+0.8',.6,F()),('gloop','beggar.7:spits',.5,F()),('gloop','beggar.10',.6,F()),('ticks','beggar.11:runs',.3,F(d=1.4)),('wind','beggar.11:nobody',.35,F(d=2.5)),
('gloop','heart.1:lump',.5,F()),('gloop','heart.1:coming',.6,F()),('whoosh','heart.2',.4,F()),('gloop','heart.2:falls',.7,F()),('boom','heart.3',.5,F())]+[('thud',f'heart.4+{i*.9:.1f}',.5,F()) for i in range(6)]+[('tear','heart.5:tears',.5,F()),('wind','heart.7:breath',.3,F(d=1.8)),('chime','heart.7:morning',.4,F()),('ping','heart.9:coin',.35,F()),('thud','think.4',.4,F()),('thud','think.4+0.9',.4,F()),('ticks','end.0+0.8',.3,F(d=2.6)),('chime','end.0:lost',.25,F())]
