const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const root='/mnt/project-files/memes';
for(const d of fs.readdirSync(root).filter(x=>/^m\d/.test(x)).sort()){
 for(const f of fs.readdirSync(path.join(root,d)).filter(x=>/^v\d+\.html$/.test(x)).sort()){
  await p.setContent(fs.readFileSync(path.join(root,d,f),'utf8'));await p.waitForTimeout(200);
  await p.screenshot({path:path.join(root,d,f.replace('.html','.png')),type:'png'});}
 console.log(d);}
await b.close();})();
