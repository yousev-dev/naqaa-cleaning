import puppeteer from 'puppeteer-core';
const url = process.argv[2] || 'file:///workspace/naqaa-site/index.html';
const tag = process.argv[3] || 'local';
const b = await puppeteer.launch({executablePath:'/usr/bin/google-chrome-stable',headless:'new',args:['--no-sandbox','--font-render-hinting=none']});
for (const [w,h,sfx] of [[1440,1000,'d'],[390,844,'m']]) {
  const p = await b.newPage();
  await p.setViewport({width:w,height:h,deviceScaleFactor:sfx==='m'?2:1});
  await p.goto(url,{waitUntil:'networkidle0'});
  await p.evaluate(()=>document.fonts.ready);
  await p.evaluate(()=>{const s=document.createElement('style');s.textContent='header,.float-pair,.mbar{display:none!important}';document.head.appendChild(s);});
  await new Promise(r=>setTimeout(r,400));
  for (const id of ['districts','about']) {
    const el = await p.$('#'+id);
    await el.screenshot({path:`/downloads/fin-${tag}-${sfx}-${id}.png`});
    const bb = await el.boundingBox();
    console.log(tag,sfx,id,Math.round(bb.width)+'x'+Math.round(bb.height));
  }
  await p.close();
}
await b.close();
