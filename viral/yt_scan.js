// Paste into the browser's javascript tool while on any youtube.com page.
// Reads the public YouTube search page (Shorts shelf) for each query and lists recent big Shorts.
// Edit QUERIES to rotate topics. Output: views | age | title | id. No login, no API.
const QUERIES=['history shorts','what if space shorts','scary space facts shorts','mystery finally solved shorts','ancient rome shorts','deep sea shorts','ocean mystery shorts','creepy sound recorded shorts','shipwreck found shorts','medieval life shorts','black hole shorts','what if earth shorts'];
function pv(t){const m=(t||'').match(/,\s*([\d.,]+)\s*(K|M|B|thousand|million|billion)?\s*views/i);if(!m)return 0;const n=parseFloat(m[1].replace(/,/g,''));const u=(m[2]||'').toLowerCase()[0];return n*({k:1e3,t:1e3,m:1e6,b:1e9}[u]||1);}
async function q(s){const h=await (await fetch('/results?search_query='+encodeURIComponent(s))).text();
 const m=h.match(/var ytInitialData = (\{.*?\});<\/script>/s); if(!m) return []; const d=JSON.parse(m[1]); const res=[];
 (function walk(o){if(!o||typeof o!=='object')return; if(o.shortsLockupViewModel){const v=o.shortsLockupViewModel;res.push({t:(v.accessibilityText||'').split(' – play')[0],v:pv(v.accessibilityText),id:v.onTap?.innertubeCommand?.reelWatchEndpoint?.videoId});return;} for(const k in o) walk(o[k]);})(d); return res;}
let all=[];for(const s of QUERIES){all=all.concat(await q(s));}
const seen={};all=all.filter(x=>x.id&&!seen[x.id]&&(seen[x.id]=1));
all.filter(x=>/(hour|day|week|wk|[1-3] months?) ago/.test(x.t)&&x.v>=200000).sort((a,b)=>b.v-a.v).map(x=>x.t+' | '+x.id).join('\n')
