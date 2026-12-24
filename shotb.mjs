import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox'] });
for (const [w,name] of [[1440,'/downloads/hero-option-b-1440.png'],[390,'/downloads/hero-option-b-390.png']]) {
  const p = await b.newPage();
  await p.setViewport({ width: w, height: 900 });
  await p.goto('file:///workspace/naqaa-site/hero-b.html', { waitUntil: 'networkidle0' });
  await p.evaluate(() => document.querySelectorAll('img').forEach(i => { i.loading='eager'; }));
  await new Promise(r=>setTimeout(r,500));
  const h = await p.evaluate(() => document.documentElement.scrollHeight);
  await p.setViewport({ width: w, height: h });
  await new Promise(r=>setTimeout(r,400));
  await p.screenshot({ path: name });
  console.log(name, w, h);
  await p.close();
}
await b.close();
