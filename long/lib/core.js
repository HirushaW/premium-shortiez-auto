// Shared by every long story: canvas 1920x1080, timeline, shots, transitions, caption band
const W=1920,H=1080,TAU=Math.PI*2;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k,seg=(t,a,b)=>cl((t-a)/(b-a)),io=k=>k*k*(3-2*k),eo=k=>1-(1-cl(k))**3;
const back=k=>{const c=1.5;k=cl(k);return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)};
const R=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const hash=i=>R(i*7919+13)();
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
function spl(p,n=14){const o=[];for(let i=0;i<p.length-1;i++){const a=p[i-1]||p[i],b=p[i],c=p[i+1],d=p[i+2]||c;for(let j=0;j<n;j++){const t=j/n,t2=t*t,t3=t2*t;o.push([0,1].map(k=>.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t2+(3*b[k]-a[k]-3*c[k]+d[k])*t3)))}}o.push(p[p.length-1]);return o}
function ribbon(s,wf){const L=[],Q=[];s.forEach((p,i)=>{const a=s[Math.max(0,i-1)],b=s[Math.min(s.length-1,i+1)];let dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1;const w=wf(i/(s.length-1));L.push([p[0]-dy/l*w,p[1]+dx/l*w]);Q.push([p[0]+dy/l*w,p[1]-dx/l*w])});return{L,Q}}
function poly(c,p,close=true){c.beginPath();p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));if(close)c.closePath()}
const cache={};const once=(k,f)=>cache[k]||(cache[k]=f());
const at=(c,x,y,s,f,r=0,sx=1)=>{c.save();c.translate(x,y);if(r)c.rotate(r);c.scale(s*sx,s);f(c);c.restore()};
let TL,CAPS,F={};
F.at=(k)=>{const m=k.match(/^(\w+)\.(\d+)(?::([a-z0-9]+))?([+-][\d.]+)?$/);const b=TL.chapters.find(x=>x[0]==m[1])[2]+ +m[2];const q=m[3]?TL.words.find(x=>x.line==b&&x.w.toLowerCase().replace(/[^a-z0-9]/g,'').startsWith(m[3])):{t0:TL.lines[b][0]};if(!q)throw Error('no word '+k);return q.t0+(+m[4]||0)};
async function story({fonts,shots,caption,wipe,wipeD=.45}){
 for(const[n,u]of fonts){const x=new FontFace(n,`url(${u})`);await x.load();document.fonts.add(x)}
 TL=await(await fetch('build/timeline.json')).json();CAPS=await(await fetch('build/caps.json')).json();
 const S=shots.map(s=>F.at(s.at)+(s.dt||0));S[0]=0;for(let i=1;i<S.length;i++)if(S[i]<=S[i-1])throw Error('shot order '+shots[i].at);
 const cv=document.getElementById('c'),c=cv.getContext('2d',{willReadFrequently:true});
 const one=(i,t,g=c)=>{g.save();const s=shots[i];s.draw(g,t-S[i],(S[i+1]??TL.duration)-S[i],t,k=>F.at(k)-S[i]);g.restore()};
 F.S=S;F.dur=TL.duration;
 window.renderFrame=(t,nocap)=>{let i=0;while(i<S.length-1&&t>=S[i+1])i++;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';
  const d=shots[i].wd??wipeD;if(i&&t-S[i]<d&&shots[i].wipe!=='cut'){wipe(c,(t-S[i])/d,g=>one(i-1,t,g),g=>one(i,t,g),i,shots[i].wipe)}else one(i,t);
  if(!nocap)caption(c,t)};
 return S}
const capAt=t=>{for(const q of CAPS)if(t>=q[0]-.05&&t<q[1]+.28)return q;return null};
