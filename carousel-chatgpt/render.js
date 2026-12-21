// Render weeks/<date>/*/slideN.html -> JPG, plus preview.png per carousel, covers.png and a zip.
// Usage: node render.js weeks/YYYY-MM-DD
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const {execSync}=require('child_process');
(async()=>{const wk=path.resolve(process.argv[2]);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1440}});
const dirs=fs.readdirSync(wk).filter(f=>/^\d-/.test(f)&&fs.statSync(path.join(wk,f)).isDirectory()).sort();
for(const d of dirs){for(const f of fs.readdirSync(path.join(wk,d)).filter(f=>f.endsWith('.html'))){
 const fp=path.join(wk,d,f);await p.goto('file://'+fp);await p.waitForSelector('body[data-ready]');
 await p.screenshot({path:fp.replace('.html','.jpg'),type:'jpeg',quality:95});}}
// previews: strip of 5 per carousel, and all covers
const img=(f)=>'data:image/jpeg;base64,'+fs.readFileSync(f).toString('base64');
const strip=async(files,w,h,out)=>{await p.setViewportSize({width:(w+10)*files.length,height:h});
 await p.setContent(`<body style="margin:0;background:#fff;display:flex;gap:10px">${files.map(f=>`<img src="${img(f)}" width=${w} height=${h}>`).join('')}</body>`);
 await p.screenshot({path:out});};
for(const d of dirs)await strip([1,2,3,4,5].map(i=>path.join(wk,d,`slide${i}.jpg`)),300,400,path.join(wk,d,'preview.png'));
await strip(dirs.map(d=>path.join(wk,d,'slide1.jpg')),240,320,path.join(wk,'covers.png'));
await b.close();
const zip=path.join(wk,`carousel-${path.basename(wk)}.zip`);if(fs.existsSync(zip))fs.unlinkSync(zip);
execSync(`zip -q "${zip}" ${dirs.map(d=>`"${d}"/slide*.jpg`).join(' ')}`,{cwd:wk});console.log('zip',zip);})();
