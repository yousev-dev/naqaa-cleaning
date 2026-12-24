import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox'] });
const p = await b.newPage();
await p.setViewport({ width: 1440, height: 900 });
await p.goto('file:///workspace/naqaa-site/hero-b.html', { waitUntil: 'networkidle0' });
const r = await p.evaluate(() => {
  const bd = document.body.getBoundingClientRect();
  return { scrollX: window.scrollX, body: [bd.x, bd.y, bd.width, bd.height], html: document.documentElement.getBoundingClientRect().width, iw: window.innerWidth, dpr: window.devicePixelRatio };
});
console.log(JSON.stringify(r));
await p.screenshot({ path: '/downloads/hero-b-viewport.png' });
await b.close();
