import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none'] });
const p = await b.newPage();
const sleep = ms => new Promise(r => setTimeout(r, ms));
for (const [w,h,tag] of [[1440,900,'desktop-1440x900'],[390,844,'mobile-390x844'],[390,680,'mobile-390x680']]) {
  await p.setViewport({ width: w, height: h, deviceScaleFactor: 1 });
  await p.goto('file:///workspace/naqaa-site/index.html', { waitUntil: 'networkidle0' });
  await p.evaluate(() => document.fonts.ready);
  await sleep(600);
  await p.screenshot({ path: `/downloads/hero-first-${tag}.png` });
  const m = await p.evaluate(() => {
    const hero = document.querySelector('.hero-full');
    const form = document.querySelector('.hero-form');
    const tiles = document.querySelector('.hero-tiles');
    const r = el => { const b = el.getBoundingClientRect(); return { top: Math.round(b.top), bottom: Math.round(b.bottom), h: Math.round(b.height) }; };
    return { vh: window.innerHeight, hero: r(hero), form: r(form), tiles: r(tiles) };
  });
  console.log(tag, JSON.stringify(m));
}
await b.close();
