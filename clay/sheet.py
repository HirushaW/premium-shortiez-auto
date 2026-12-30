import sys,os; from PIL import Image
d,o,a,b,st=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); n=12; f=[i for i in range(a,b,st)]; w=int(os.environ.get("W",165)); h=w*16//9; S=Image.new('RGB',(w*n,h*-(-len(f)//n)))
for k,i in enumerate(f):
    p=f'{d}/f_{i:05d}.jpg'
    if os.path.exists(p): S.paste(Image.open(p).resize((w,h)),(k%n*w,k//n*h))
S.save(o,quality=88)
