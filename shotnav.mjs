import puppeteer from 'puppeteer-core';
const browser = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--font-render-hinting=none','--force-device-scale-factor=1'] });
const page = await browser.newPage();
const url = 'file:///workspace/naqaa-site/index.html';
const sleep = ms => new Promise(r => setTimeout(r, ms));

// desktop
await page.setViewport({ width: 1440, height: 860, deviceScaleFactor: 1 });
await page.goto(url, { waitUntil: 'networkidle0' });
await page.evaluate(() => document.fonts.ready);
await sleep(400);
await page.screenshot({ path: '/downloads/nav-desktop-closed.png' });

// desktop: scrolled down (header hidden)
await page.evaluate(() => window.scrollTo(0, 1400));
await sleep(700);
await page.screenshot({ path: '/downloads/nav-desktop-scrolled-hidden.png' });
// scroll up a bit -> header back
await page.evaluate(() => window.scrollTo(0, 1150));
await sleep(700);
await page.screenshot({ path: '/downloads/nav-desktop-scrolled-reveal.png' });
await page.evaluate(() => window.scrollTo(0, 0));
await sleep(500);

// desktop: drawer open
await page.click('#nav-toggle');
await sleep(700);
await page.screenshot({ path: '/downloads/nav-desktop-open.png' });
await page.keyboard.press('Escape');
await sleep(500);

// mobile
await page.setViewport({ width: 390, height: 844, deviceScaleFactor: 1 });
await page.goto(url, { waitUntil: 'networkidle0' });
await page.evaluate(() => document.fonts.ready);
await sleep(400);
await page.screenshot({ path: '/downloads/nav-mobile-closed.png' });
await page.click('#nav-toggle');
await sleep(800);
await page.screenshot({ path: '/downloads/nav-mobile-open.png' });
// drawer state checks
const checks = await page.evaluate(() => ({
  htmlOverflow: document.documentElement.style.overflow,
  expanded: document.getElementById('nav-toggle').getAttribute('aria-expanded'),
  hiddenClass: document.getElementById('nav-drawer').classList.contains('hidden'),
  panelTransform: getComputedStyle(document.querySelector('[data-drawer-panel]')).transform,
}));
console.log('open-state', JSON.stringify(checks));
// click a link -> closes
await page.click('#nav-drawer a[href="#pricing"]');
await sleep(900);
const after = await page.evaluate(() => ({
  hiddenClass: document.getElementById('nav-drawer').classList.contains('hidden'),
  htmlOverflow: document.documentElement.style.overflow,
  scrollY: Math.round(window.scrollY),
  headerTop: Math.round(document.getElementById('site-header').getBoundingClientRect().top),
}));
console.log('after-click', JSON.stringify(after));
await browser.close();
