// Paste into the browser's javascript tool on https://www.instagram.com/<account>/reels/ (public grid, signed in as Premium Shortiez only).
// Computes the account median from the visible grid and prints reels at >= 2x median with their caption start.
await new Promise(r=>setTimeout(r,4000));window.scrollBy(0,2500);await new Promise(r=>setTimeout(r,2500));
async function meta(u){const h=await (await fetch(u)).text();const m=h.match(/<meta name="description" content="([^"]*)"/);return m?m[1].replace(/&quot;/g,'"').replace(/&#x2019;/g,"'").replace(/&#039;/g,"'").replace(/&#x[0-9a-f]+;/g,'').slice(0,170):'?';}
function n(s){const m=s.match(/([\d.,]+)\s*([KM]?)/);if(!m)return 0;return parseFloat(m[1].replace(/,/g,''))*({K:1e3,M:1e6}[m[2]]||1);}
const rows=[...document.querySelectorAll('a[href*="/reel/"]')].map(a=>({u:a.getAttribute('href'),v:n(a.innerText)}));
const s=rows.map(r=>r.v).sort((a,b)=>a-b);const med=s[Math.floor(s.length/2)];
const top=rows.filter(r=>r.v>=2*med).sort((a,b)=>b.v-a.v).slice(0,5);
const out=[];for(const t of top){out.push((t.v/med).toFixed(1)+'x '+Math.round(t.v/1000)+'k :: '+await meta(t.u));}
location.pathname+' n='+rows.length+' median='+med+'\n'+out.join('\n')
