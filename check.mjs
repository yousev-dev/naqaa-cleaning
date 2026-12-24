import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox'] });
for (const f of ['index.html','hero-b.html']) {
  for (const w of [1440,390]) {
    const p = await b.newPage();
    await p.setViewport({ width: w, height: 900 });
    await p.goto('file:///workspace/naqaa-site/'+f, { waitUntil: 'networkidle0' });
    const r = await p.evaluate(() => {
      const bad = [];
      document.querySelectorAll('*').forEach(el => { const r = el.getBoundingClientRect(); if (r.right > document.documentElement.clientWidth + 2) bad.push(el.tagName + '.' + (el.className||'').toString().slice(0,40) + ' right=' + Math.round(r.right)); });
      return { body: document.body.scrollWidth, doc: document.documentElement.scrollWidth, bad: bad.slice(0,6) };
    });
    console.log(f, w, JSON.stringify(r));
    await p.close();
  }
}
await b.close();
