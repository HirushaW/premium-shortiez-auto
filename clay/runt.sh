#!/bin/bash
# runs.sh <film folder> out.jpg t1 t2 ... : draft stills side by side, 4 at a time
cd /tmp/w/clay; FLM=$1; O=$2; shift 2; P=${PCT:-30}; S=${SPP:-12}; mkdir -p s/T; rm -f s/T/err*
printf '%s\n' "$@" | xargs -P4 -I{} sh -c "timeout 170 ../b3/v/bin/python $FLM/test.py stills {} /tmp/w/clay/s/T/%06d.jpg $P $S > s/T/err{} 2>&1; grep -hE 'Error|jpg [0-9]+s|line [0-9]+, in' s/T/err{} | grep -v CUEW"
../b3/v/bin/python - "$O" $FLM "$@" <<'P'
import sys,os; from PIL import Image
f=[Image.open(p) for t in sys.argv[3:] if os.path.exists(p:='/tmp/w/clay/s/T/%06d.jpg'%(round(float(t)*1000)))]; w,h=f[0].size; n=min(6,len(f)); r=-(-len(f)//n); c=Image.new('RGB',(w*n,h*r))
for i,a in enumerate(f): c.paste(a,(i%n*w,i//n*h))
c.save(sys.argv[1],quality=90)
P
