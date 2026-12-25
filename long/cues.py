# lists word cues of a story that match no spoken word:  cues.py <story> files...
import re,sys,json
S=sys.argv[1];W=json.load(open(f'{S}/build/timeline.json'));bad=0
ws=W['words'];lines={}
sys.path.insert(0,S);import script
for ch,L in script.CH:
    for i,(tx,_) in enumerate(L):lines[f'{ch}.{i}']=[re.sub(r"[^a-z0-9]",'',w.lower()) for w in tx.split()]
for f in sys.argv[2:]:
    for part in open(f'{S}/{f}').read().split("\nshot(")[1:]:
        at=re.match(r"'([^']+)'",part).group(1);b,_,q=at.partition(':')
        cs=re.findall(r"\bp\('((?:[^'\\]|\\.)+)'",part)+([q] if q else [])
        for c in cs:
            c=c.replace("\\",'');b2,w=(c.split(':') if ':' in c else (b,c))
            if b2 not in lines or not any(x.startswith(w) for x in lines[b2]):print(at,'->',c,'| ',' '.join(lines.get(b2,[]))[:160]);bad+=1
print(bad,'bad cues')
