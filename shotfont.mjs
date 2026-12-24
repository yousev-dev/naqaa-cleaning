import puppeteer from 'puppeteer-core';
const browser = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none'] });
const page = await browser.newPage();
const sleep = ms => new Promise(r => setTimeout(r, ms));
for (const n of [1,2,3]) {
  await page.setViewport({ width: 1440, height: 900, deviceScaleFactor: 1 });
  await page.goto(`file:///workspace/naqaa-site/font-${n}.html`, { waitUntil: 'networkidle0' });
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => document.querySelectorAll('img').forEach(i => { i.loading='eager'; }));
  await sleep(700);
  const hero = await page.$('section.bg-branddeep');
  await hero.screenshot({ path: `/tmp/font-${n}-hero.png` });
  const card = await page.$('article.svc');
  const card2 = await page.$('article.svc');
  await page.setViewport({ width: 1440, height: 900, deviceScaleFactor: 2 });
  await sleep(300);
  await (await page.$('article.svc')).screenshot({ path: `/tmp/font-${n}-card.png` });
  const f = await page.evaluate(() => getComputedStyle(document.querySelector('h1')).fontFamily);
  console.log(n, f);
}
await browser.close();
