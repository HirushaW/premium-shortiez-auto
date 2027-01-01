import numpy as np
from PIL import Image
q=np.load('clay/green/dem.npz'); print({k:(q[k].shape,q[k].min(),q[k].max()) for k in q.files})
g=q['world'][::2,::2].astype(float); la=np.linspace(85,-85,g.shape[0]); W=g.shape[1]
H=lambda la_,lo:int(round((85-la_)*2)); C=lambda lo:int(round((lo+180)*2))%W
w=np.cos(np.radians(la))[:,None]*np.ones((1,W)); s2=np.sin(np.radians(la))[:,None]**2; V=(np.clip(-g,0,None)*w).sum(); ims=[]
P=dict(everest=(28,87),singapore=(1.3,103.8),nairobi=(-1.3,36.8),quito=(-.2,-78.5),kili=(-3.07,37.35),miami=(25.8,-80.2),delhi=(28.6,77.2),colombo=(6.9,79.9),london=(51.5,0),newyork=(40.6,-73.9),northsea=(56,3),natlantic=(50,-30),arctic=(84,0),sydney=(-33.9,151),tokyo=(35.7,139.6),cairo=(30,31.2),rio=(-22.9,-43.2),chimborazo=(-1.5,-78.8))
for love in(1,.69):
    A=love*3*465.1**2/2/9.81; f=A*(1-s2-2/3); a,b=-40000,40000
    for _ in range(60):
        c=(a+b)/2; v=(np.clip(f+c-g,0,None)*w).sum(); a,b=(c,b) if v<V else (a,c)
    L=f+c; d=np.clip(L-g,0,None); print(love,'equator',round(L[H(0,0),0]),'pole',round(L[0,0]))
    for n,p in P.items(): print('  %-11s level %7d ground %6d'%(n,L[H(*p),0],g[H(*p),C(p[1])]),'WET' if L[H(*p),0]>g[H(*p),C(p[1])] else 'dry')
    im=np.zeros(g.shape+(3,),np.uint8); im[...]=(150,120,80); im[g<=0]=(210,190,140); im[d>0]=(30,90,170); im[(d>0)&(g>0)]=(60,170,200); ims.append(im)
    print('highest dry lat of belt edge', la[np.where(d[:,C(-40)]>0)[0][[0,-1]]])
Image.fromarray(np.concatenate(ims,1)).save('/tmp/sealevel.png')
