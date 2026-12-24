import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none'] });
const p = await b.newPage();
await p.setViewport({ width:390, height:844, deviceScaleFactor:2, isMobile:true });
await p.goto('file:///workspace/naqaa-site/index.html', { waitUntil:'networkidle0' });
await new Promise(r=>setTimeout(r,300));
const r = await p.evaluate(() => {
  const out = [];
  document.querySelectorAll('.hero-full *').forEach(e => {
    const b = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    if (b.bottom > 240 && b.top < 300) out.push({tag:e.tagName, cls:(e.className||'').toString().slice(0,70), t:Math.round(b.top), b:Math.round(b.bottom), bf:cs.backdropFilter, bg:cs.backgroundColor, bi:cs.backgroundImage.slice(0,60), z:cs.zIndex, pos:cs.position});
  });
  const stack = [20, 260, 272, 280, 300].map(y => { const el = document.elementFromPoint(20,y); return y + ': ' + (el? el.tagName+'.'+(el.className||'').toString().slice(0,50) : 'null'); });
  return {out, stack};
});
console.log(JSON.stringify(r,null,1));
await b.close();
