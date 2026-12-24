import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none'] });
for (const [w,h] of [[390,680],[390,844]]) {
  const p = await b.newPage();
  await p.setViewport({ width:w, height:h, deviceScaleFactor:2, isMobile:true });
  await p.goto('file:///workspace/naqaa-site/index.html', { waitUntil:'networkidle0' });
  await new Promise(r=>setTimeout(r,300));
  const r = await p.evaluate(() => {
    const g = s => { const e = document.querySelector(s); if(!e) return null; const b=e.getBoundingClientRect(); return {t:Math.round(b.top),b:Math.round(b.bottom),h:Math.round(b.height)}; };
    return { stage:g('.hero-stage'), wrap:g('.hero-stage .wrap'), badge:g('.hero-badge'), h1:g('.hero-title'), bullets:g('.hero-bullets'), form:g('.hero-form'), tiles:g('.hero-tiles'), hero:g('.hero-full'), mbar:g('.mbar') };
  });
  console.log(w+'x'+h, JSON.stringify(r));
  await p.close();
}
await b.close();
