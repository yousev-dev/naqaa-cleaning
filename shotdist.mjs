import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none'] });
for (const n of [1,2,3]) {
  const p = await b.newPage();
  await p.setViewport({ width:1440, height:1000, deviceScaleFactor:1 });
  await p.goto(`file:///workspace/naqaa-site/dist-${n}.html`, { waitUntil:'networkidle0' });
  await new Promise(r=>setTimeout(r,400));
  const d = await p.$('#districts'); await d.screenshot({ path:`/downloads/dist-${n}-a.png` });
  const a = await p.$('#about');     await a.screenshot({ path:`/downloads/dist-${n}-b.png` });
  const s1 = await p.evaluate(() => { const e=document.querySelector('#districts'); const r=e.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; });
  const s2 = await p.evaluate(() => { const e=document.querySelector('#about'); const r=e.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; });
  console.log(n, 'districts', s1, 'about', s2);
  await p.close();
}
// mobile of option 1
const p = await b.newPage();
await p.setViewport({ width:390, height:844, deviceScaleFactor:2, isMobile:true });
await p.goto('file:///workspace/naqaa-site/dist-1.html', { waitUntil:'networkidle0' });
await new Promise(r=>setTimeout(r,400));
const d = await p.$('#districts'); await d.screenshot({ path:'/downloads/dist-1-mobile-a.png' });
const a = await p.$('#about'); await a.screenshot({ path:'/downloads/dist-1-mobile-b.png' });
console.log('mobile done');
await b.close();
