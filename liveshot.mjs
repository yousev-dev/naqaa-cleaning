import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none'] });
const p = await b.newPage();
await p.setViewport({ width:1440, height:900, deviceScaleFactor:1 });
await p.goto('https://naqaa-cleaning-riyadh.vercel.app/', { waitUntil:'networkidle0' });
await new Promise(r=>setTimeout(r,600));
const r = await p.evaluate(() => {
  const g=s=>{const e=document.querySelector(s); if(!e) return null; const b=e.getBoundingClientRect(); return [Math.round(b.top),Math.round(b.bottom)];};
  return { hero:g('.hero-full'), font:getComputedStyle(document.querySelector('h1')).fontFamily };
});
console.log(JSON.stringify(r));
await p.screenshot({ path:'/downloads/live-hero-1440.png' });
await b.close();
