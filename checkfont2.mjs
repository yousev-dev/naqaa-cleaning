import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox'] });
const p = await b.newPage();
await p.setViewport({ width: 1440, height: 900 });
for (const n of [1,2,3]) {
  await p.goto(`file:///workspace/naqaa-site/font-${n}.html`, { waitUntil: 'networkidle0' });
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => {
    const fams = [...document.fonts].filter(f => f.family.includes('Var')).map(f => f.family+':'+f.weight+':'+f.status);
    const t = document.querySelector('article.svc .svc-title');
    const range = document.createRange(); range.selectNodeContents(t);
    const w = range.getBoundingClientRect().width;
    const cs = getComputedStyle(t);
    return { fams, titleW: Math.round(w), titleH: Math.round(t.getBoundingClientRect().height), font: cs.fontFamily, weight: cs.fontWeight };
  });
  console.log(n, JSON.stringify(r));
}
await b.close();
