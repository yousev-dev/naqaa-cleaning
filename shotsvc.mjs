import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none'] });
const meta = {};
for (const [w,h,tag] of [[1440,900,'desktop'],[390,844,'mobile']]) {
  const p = await b.newPage();
  await p.setViewport({ width:w, height:h, deviceScaleFactor:2, isMobile: tag==='mobile' });
  await p.goto('file:///workspace/naqaa-site/index.html', { waitUntil:'networkidle0' });
  await p.evaluate(() => document.querySelectorAll('img[loading="lazy"]').forEach(i=>i.loading='eager'));
  await new Promise(r=>setTimeout(r,600));
  meta[tag] = await p.evaluate(() => {
    const g=document.querySelector('#services .grid').getBoundingClientRect();
    const c=document.querySelector('.svc2').getBoundingClientRect();
    return { grid:{y:Math.round(g.y+window.scrollY), h:Math.round(g.height)}, card:{x:Math.round(c.x), y:Math.round(c.y+window.scrollY), w:Math.round(c.width), h:Math.round(c.height)},
             cards: document.querySelectorAll('#services .svc2').length };
  });
  await p.screenshot({ path:`/downloads/full-${tag}.png`, fullPage:true });
  await p.close();
}
console.log(JSON.stringify(meta));
await b.close();
