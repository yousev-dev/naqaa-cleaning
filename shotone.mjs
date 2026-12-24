import puppeteer from 'puppeteer-core';
const url = process.argv[2], tag = process.argv[3];
const b = await puppeteer.launch({executablePath:'/usr/bin/google-chrome-stable',headless:'new',args:['--no-sandbox','--font-render-hinting=none']});
for (const [w,h,sfx] of [[1440,900,'d'],[390,844,'m']]) {
  const p = await b.newPage();
  await p.setViewport({width:w,height:h,deviceScaleFactor:1});
  await p.goto(url,{waitUntil:'load'});
  await p.evaluate(()=>document.fonts.ready);
  await p.evaluate(()=>{const s=document.createElement('style');s.textContent='.float-pair,.mbar{display:none!important}';document.head.appendChild(s);
    document.querySelectorAll('img[loading]').forEach(i=>{i.loading='eager';i.src=i.src;});});
  await p.evaluate(()=>Promise.all(Array.from(document.images).map(i=>i.complete?0:new Promise(r=>{i.onload=i.onerror=r;}))));
  await new Promise(r=>setTimeout(r,300));
  const info = await p.evaluate(()=>({h:document.documentElement.scrollHeight,ov:document.documentElement.scrollWidth>window.innerWidth+2,bad:Array.from(document.images).filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.src)}));
  await p.screenshot({path:`/downloads/pg-${tag}-${sfx}.png`,fullPage:true});
  console.log(tag,sfx,'h='+info.h,'overflowX='+info.ov,'bad='+info.bad.length,info.bad.join(','));
  await p.close();
}
await b.close();
