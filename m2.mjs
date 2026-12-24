import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none'] });
const p = await b.newPage();
await p.setViewport({ width:390, height:680, deviceScaleFactor:2, isMobile:true });
await p.goto('file:///workspace/naqaa-site/index.html', { waitUntil:'networkidle0' });
await new Promise(r=>setTimeout(r,300));
const r = await p.evaluate(() => {
  const h1 = document.querySelector('.hero-title');
  const cs = getComputedStyle(h1);
  const el = document.elementFromPoint(195, 252);
  return {
    h1: { html: h1.innerHTML, fontSize: cs.fontSize, lineHeight: cs.lineHeight, overflow: cs.overflow, maxHeight: cs.maxHeight, padding: cs.padding, height: h1.getBoundingClientRect().height },
    at252: el ? el.className + ' | ' + el.tagName : null,
    stageAfter: getComputedStyle(document.querySelector('.hero-stage'), '::after').backgroundImage,
    dockBg: getComputedStyle(document.querySelector('.hero-dock')).backgroundColor
  };
});
console.log(JSON.stringify(r,null,1));
await b.close();
