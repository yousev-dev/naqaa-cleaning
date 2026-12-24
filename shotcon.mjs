import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none'] });
for (const n of [1,2,3]) {
  const p = await b.newPage();
  await p.setViewport({ width:1440, height:1000, deviceScaleFactor:1 });
  await p.goto(`file:///workspace/naqaa-site/con-${n}.html`, { waitUntil:'networkidle0' });
  await p.addStyleTag({content:'header,.float-pair,.mbar{display:none!important}'});
  await new Promise(r=>setTimeout(r,350));
  if (n===2) { await p.type('#dz','الملقا'); await new Promise(r=>setTimeout(r,250)); }
  await (await p.$('#districts')).screenshot({ path:`/downloads/con-${n}-a.png` });
  await (await p.$('#about')).screenshot({ path:`/downloads/con-${n}-b.png` });
  console.log(n, await p.evaluate(()=>['#districts','#about'].map(q=>{const r=document.querySelector(q).getBoundingClientRect();return q+' '+Math.round(r.width)+'x'+Math.round(r.height);}).join(' | ')));
  await p.close();
}
for (const n of [1,2,3]) {
  const p = await b.newPage();
  await p.setViewport({ width:390, height:844, deviceScaleFactor:2, isMobile:true });
  await p.goto(`file:///workspace/naqaa-site/con-${n}.html`, { waitUntil:'networkidle0' });
  await p.addStyleTag({content:'header,.float-pair,.mbar{display:none!important}'});
  await new Promise(r=>setTimeout(r,350));
  if (n===2) { await p.type('#dz','الملقا'); await new Promise(r=>setTimeout(r,250)); }
  await (await p.$('#districts')).screenshot({ path:`/downloads/con-${n}-mobile-a.png` });
  await (await p.$('#about')).screenshot({ path:`/downloads/con-${n}-mobile-b.png` });
  console.log('mobile', n);
  await p.close();
}
await b.close();
