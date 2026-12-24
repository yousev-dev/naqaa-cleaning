import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none'] });
for (const n of [1,2,3]) {
  const p = await b.newPage();
  await p.setViewport({ width:1440, height:1000, deviceScaleFactor:1 });
  await p.goto(`file:///workspace/naqaa-site/sec-${n}.html`, { waitUntil:'networkidle0' });
  await p.addStyleTag({content:'header,.float-pair,.mbar{display:none!important}'});await new Promise(r=>setTimeout(r,300));
  await (await p.$('#districts')).screenshot({ path:`/downloads/sec-${n}-a.png` });
  await (await p.$('#about')).screenshot({ path:`/downloads/sec-${n}-b.png` });
  const s = await p.evaluate(()=>['#districts','#about'].map(q=>{const r=document.querySelector(q).getBoundingClientRect();return q+' '+Math.round(r.width)+'x'+Math.round(r.height);}).join(' | '));
  console.log(n, s);
  await p.close();
}
for (const n of [1,2,3]) {
  const p = await b.newPage();
  await p.setViewport({ width:390, height:844, deviceScaleFactor:2, isMobile:true });
  await p.goto(`file:///workspace/naqaa-site/sec-${n}.html`, { waitUntil:'networkidle0' });
  await p.addStyleTag({content:'header,.float-pair,.mbar{display:none!important}'});await new Promise(r=>setTimeout(r,300));
  await (await p.$('#districts')).screenshot({ path:`/downloads/sec-${n}-mobile-a.png` });
  await (await p.$('#about')).screenshot({ path:`/downloads/sec-${n}-mobile-b.png` });
  console.log('mobile', n);
  await p.close();
}
await b.close();
