import puppeteer from 'puppeteer-core';
import fs from 'node:fs';
const [url, key, w, h] = process.argv.slice(2);
const browser = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--lang=ar-SA','--disable-dev-shm-usage'] });
const page = await browser.newPage();
await page.setViewport({ width: +w, height: +h, deviceScaleFactor: 1 });
await page.setDefaultNavigationTimeout(30000);
try { await page.goto(url, { waitUntil: 'domcontentloaded' }); } catch (e) { console.log('NAV ' + String(e).slice(0,100)); }
await new Promise(r => setTimeout(r, 2500));
await page.evaluate(async () => { const s = window.innerHeight*0.9; for (let y=0;y<document.body.scrollHeight;y+=s){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,60));} window.scrollTo(0,0); });
await new Promise(r => setTimeout(r, 1500));
const file = `/downloads/ref-${key}-${w}.png`;
await page.screenshot({ path: file, fullPage: true });
const data = await page.evaluate(() => {
  const txt = (el) => (el.textContent||'').replace(/\s+/g,' ').trim();
  const heads = [...document.querySelectorAll('h1,h2,h3')].map(e=>({tag:e.tagName,t:txt(e).slice(0,110)})).filter(x=>x.t);
  const links=[...document.querySelectorAll('a')].map(a=>a.getAttribute('href')||'');
  const colors={}; document.querySelectorAll('*').forEach(el=>{const b=getComputedStyle(el).backgroundColor; if(b&&b!=='rgba(0, 0, 0, 0)'&&b!=='transparent')colors[b]=(colors[b]||0)+1;});
  return { title: document.title, heads: heads.slice(0,50), tel: links.filter(x=>x.startsWith('tel:')).length, wa: links.filter(x=>x.includes('wa.me')).length, imgs: document.images.length, colors: Object.entries(colors).sort((a,b)=>b[1]-a[1]).slice(0,8), docHeight: document.body.scrollHeight, textLen: document.body.innerText.length, bodyFont: getComputedStyle(document.body).fontFamily, bodyBg: getComputedStyle(document.body).backgroundColor };
});
fs.writeFileSync(`/tmp/ref-${key}-${w}.json`, JSON.stringify(data,null,1));
console.log('OK', file, data.docHeight, data.imgs, data.tel, data.wa);
await browser.close();
