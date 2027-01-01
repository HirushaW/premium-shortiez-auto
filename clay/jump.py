import numpy as np,os,sys
from PIL import Image
from multiprocessing import Pool
d=sys.argv[1]; FP=float(sys.argv[2]) if len(sys.argv)>2 else 30
N=max(int(x[2:7]) for x in os.listdir('/tmp/w/clay/'+d) if x.startswith('f_'))+1
def g(i):
    p=f'/tmp/w/clay/{d}/f_{i:05d}.jpg'
    if not os.path.exists(p): return None
    im=Image.open(p); im.draft('L',(216,384)); return np.asarray(im.convert('L').resize((108,192)),np.float32)
with Pool(4) as P: F=P.map(g,range(N))
print('missing',sum(f is None for f in F))
D=np.array([(np.nan if F[i] is None or F[i-1] is None else float(np.percentile(np.abs(F[i]-F[i-1]),98))) for i in range(1,N)])
for i in range(3,len(D)-3):
    m=np.nanmedian(D[max(0,i-6):i+7])
    if D[i]>2.2*m+4: print(i+1,round((i+1)/FP,2),round(D[i],1),round(m,1))
