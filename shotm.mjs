import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none'] });
for (const n of [2,3]) {
  const p = await b.newPage();
  await p.setViewport({ width:390, height:844, deviceScaleFactor:2, isMobile:true });
  await p.goto(`file:///workspace/naqaa-site/dist-${n}.html`, { waitUntil:'networkidle0' });
  await new Promise(r=>setTimeout(r,400));
  await (await p.$('#districts')).screenshot({ path:`/downloads/dist-${n}-mobile-a.png` });
  await (await p.$('#about')).screenshot({ path:`/downloads/dist-${n}-mobile-b.png` });
  console.log('mobile', n, 'done');
  await p.close();
}
await b.close();
