import puppeteer from 'puppeteer-core';
const browser = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none','--force-device-scale-factor=2'] });
const page = await browser.newPage();
const url = 'file:///workspace/naqaa-site/index.html';
const sleep = ms => new Promise(r => setTimeout(r, ms));
for (const [w,h,tag] of [[1440,900,'desktop'],[390,844,'mobile']]) {
  await page.setViewport({ width: w, height: h, deviceScaleFactor: 2 });
  await page.goto(url, { waitUntil: 'networkidle0' });
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => document.querySelectorAll('img').forEach(i => { i.loading='eager'; }));
  await sleep(800);
  const card = await page.$('article.svc');
  const box = await card.boundingBox();
  await card.screenshot({ path: `/downloads/card1-${tag}.png` });
  console.log(tag, Math.round(box.width), Math.round(box.height));
}
await browser.close();
