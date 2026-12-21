// Render every */slideN.html to JPG (1080x1440). Usage: node render.js
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});
for(const d of fs.readdirSync(__dirname).filter(f=>/^\d-/.test(f)).sort()){
 for(const f of fs.readdirSync(path.join(__dirname,d)).filter(f=>f.endsWith('.html'))){
  const fp=path.join(__dirname,d,f);await p.goto('file://'+fp);await p.waitForSelector('body[data-ready]');
  await p.screenshot({path:fp.replace('.html','.jpg'),type:'jpeg',quality:95});}}
await b.close();})();
