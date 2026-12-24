import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox'] });
const p = await b.newPage();
await p.setViewport({ width: 1440, height: 900 });
for (const n of [1,2,3]) {
  await p.goto(`file:///workspace/naqaa-site/font-${n}.html`, { waitUntil: 'networkidle0' });
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(async () => {
    const loaded = [...document.fonts].map(f => f.family + ':' + f.weight + ':' + f.status).slice(0,6);
    const h1 = document.querySelector('h1');
    const box = h1.getBoundingClientRect();
    return { loaded, h1w: Math.round(box.width), h1h: Math.round(box.height), check: document.fonts.check('700 46px Var') };
  });
  console.log(n, JSON.stringify(r));
}
await b.close();
