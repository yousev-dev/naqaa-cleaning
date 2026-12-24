import puppeteer from 'puppeteer-core';
const browser = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none','--force-device-scale-factor=1'] });
const page = await browser.newPage();
const url = 'file:///workspace/naqaa-site/index.html';
for (const [w,h,out] of [[1440,900,'/downloads/naqaa-home-desktop-1440.png'],[390,844,'/downloads/naqaa-home-mobile-390.png']]) {
  await page.setViewport({ width: w, height: h, deviceScaleFactor: 1 });
  await page.goto(url, { waitUntil: 'networkidle0' });
  await page.evaluate(() => document.fonts.ready);
  await page.addStyleTag({ content: '.fixed,.mbar,.float-pair{position:static !important;}' });
  await page.evaluate(() => document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; }));
  await page.evaluate(async () => {
    const step = window.innerHeight * 0.8;
    for (let y = 0; y < document.body.scrollHeight; y += step) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 90)); }
    window.scrollTo(0, 0);
  });
  await new Promise(r => setTimeout(r, 1500));
  await new Promise(r => setTimeout(r, 300));
  const height = await page.evaluate(() => document.documentElement.scrollHeight);
  await page.screenshot({ path: out, fullPage: true });
  console.log(out, w, height);
}
await browser.close();
