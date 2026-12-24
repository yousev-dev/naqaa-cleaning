import puppeteer from 'puppeteer-core';
const base = process.argv[2];
const tag = process.argv[3];
const pages = [['svc','/services/home-cleaning/'],['hub','/districts/'],['malqa','/districts/al-malqa/']];
const b = await puppeteer.launch({executablePath:'/usr/bin/google-chrome-stable',headless:'new',args:['--no-sandbox','--font-render-hinting=none']});
for (const [name,path] of pages) {
  for (const [w,h,sfx] of [[1440,900,'d'],[390,844,'m']]) {
    const p = await b.newPage();
    await p.setViewport({width:w,height:h,deviceScaleFactor:1});
    await p.goto(base+path,{waitUntil:'networkidle0'});
    await p.evaluate(()=>document.fonts.ready);
    await p.evaluate(()=>{const s=document.createElement('style');s.textContent='.float-pair,.mbar{display:none!important}';document.head.appendChild(s);});
    await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=400){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,60));}window.scrollTo(0,0);});
    await p.evaluate(async()=>{await Promise.all(Array.from(document.images).map(i=>i.complete?0:new Promise(r=>{i.onload=i.onerror=r;})));});
    await new Promise(r=>setTimeout(r,600));
    const bad = await p.evaluate(()=>Array.from(document.images).filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.src));
    const hgt = await p.evaluate(()=>document.documentElement.scrollHeight);
    const ov = await p.evaluate(()=>document.documentElement.scrollWidth>window.innerWidth+2);
    await p.screenshot({path:`/downloads/pg-${tag}-${name}-${sfx}.png`,fullPage:true});
    console.log(tag,name,sfx,'h='+hgt,'overflowX='+ov,'badImgs='+bad.length,bad.join(','));
    await p.close();
  }
}
await b.close();
