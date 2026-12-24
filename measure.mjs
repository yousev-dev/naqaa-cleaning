import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox'] });
const p = await b.newPage();
for (const [w,h] of [[1440,900],[390,844],[390,680]]) {
  await p.setViewport({ width: w, height: h });
  await p.goto('file:///workspace/naqaa-site/index.html', { waitUntil: 'networkidle0' });
  await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => {
    const bar = document.querySelector('body > div'); // utility bar
    const hdr = document.getElementById('site-header');
    const hero = document.querySelector('section.bg-branddeep');
    return { bar: bar ? Math.round(bar.getBoundingClientRect().height) : null, hdr: Math.round(hdr.getBoundingClientRect().height), hero: Math.round(hero.getBoundingClientRect().height), vh: window.innerHeight };
  });
  console.log(w+'x'+h, JSON.stringify(r));
}
await b.close();
