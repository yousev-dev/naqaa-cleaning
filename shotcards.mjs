import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none'] });
for (const n of [1,2,3]) {
  for (const [w,h,tag] of [[1440,900,'desktop'],[390,844,'mobile']]) {
    const p = await b.newPage();
    await p.setViewport({ width:w, height:h, deviceScaleFactor:2, isMobile: tag==='mobile' });
    await p.goto(`file:///workspace/naqaa-site/card-${n}.html`, { waitUntil:'networkidle0' });
    await new Promise(r=>setTimeout(r,250));
    const el = await p.$('article');
    const box = await el.boundingBox();
    const pad = 16;
    await p.screenshot({ path: `/downloads/card-${n}-${tag}.png`, clip: { x: Math.max(0,box.x-pad), y: Math.max(0,box.y-pad), width: box.width+pad*2, height: box.height+pad*2 } });
    console.log(n, tag, Math.round(box.width)+'x'+Math.round(box.height));
    await p.close();
  }
}
await b.close();
