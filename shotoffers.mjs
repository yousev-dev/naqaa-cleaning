import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none'] });
for (const [w,h,tag] of [[1440,900,'desktop'],[390,844,'mobile']]) {
  const p = await b.newPage();
  await p.setViewport({ width:w, height:h, deviceScaleFactor:2, isMobile: tag==='mobile' });
  await p.goto('file:///workspace/naqaa-site/index.html', { waitUntil:'networkidle0' });
  await p.evaluate(() => {
    document.querySelectorAll('img[loading="lazy"]').forEach(i=>i.loading='eager');
    ['.mbar','.float-pair','#site-header','#nav-drawer'].forEach(s=>document.querySelectorAll(s).forEach(e=>e.style.display='none'));
  });
  await new Promise(r=>setTimeout(r,500));
  const sec = await p.$('#offers');
  await sec.screenshot({ path:`/downloads/offers-${tag}.png` });
  await p.close();
}
console.log('ok');
await b.close();
