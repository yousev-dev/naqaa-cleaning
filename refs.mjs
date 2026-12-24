import puppeteer from 'puppeteer-core';
import fs from 'node:fs';
const targets = [
  { key: 'lamsa', url: 'https://lamsa-clean.com/' },
  { key: 'lamaa', url: 'https://lama-clean.com/' },
];
const browser = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox','--lang=ar-SA'] });
const out = {};
for (const t of targets) {
  out[t.key] = { url: t.url, sizes: {} };
  for (const [w,h] of [[1440,900],[390,844]]) {
    const page = await browser.newPage();
    await page.setViewport({ width: w, height: h, deviceScaleFactor: 1 });
    try { await page.goto(t.url, { waitUntil: 'networkidle2', timeout: 60000 }); } catch (e) { out[t.key].sizes[w] = { error: String(e).slice(0,120) }; await page.close(); continue; }
    await new Promise(r => setTimeout(r, 1500));
    // scroll through to trigger lazy content
    await page.evaluate(async () => {
      const step = window.innerHeight * 0.8;
      for (let y = 0; y < document.body.scrollHeight; y += step) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); }
      window.scrollTo(0, 0);
    });
    await new Promise(r => setTimeout(r, 1200));
    const file = `/downloads/ref-${t.key}-${w}.png`;
    await page.screenshot({ path: file, fullPage: true });
    const data = await page.evaluate(() => {
      const txt = (el) => (el.textContent || '').replace(/\s+/g, ' ').trim();
      const heads = [...document.querySelectorAll('h1,h2,h3')].map(e => ({ tag: e.tagName, t: txt(e).slice(0, 110) })).filter(x => x.t);
      const links = [...document.querySelectorAll('a')].map(a => a.getAttribute('href') || '');
      const tel = links.filter(h => h.startsWith('tel:')).length;
      const wa = links.filter(h => h.includes('wa.me') || h.includes('whatsapp')).length;
      const imgs = [...document.images].filter(i => i.currentSrc || i.src).length;
      const cs = (sel) => { const el = document.querySelector(sel); if (!el) return null; const s = getComputedStyle(el); return { bg: s.backgroundColor, color: s.color, font: s.fontFamily, size: s.fontSize, weight: s.fontWeight }; };
      const colors = {};
      document.querySelectorAll('*').forEach(el => { const b = getComputedStyle(el).backgroundColor; if (b && b !== 'rgba(0, 0, 0, 0)' && b !== 'transparent') colors[b] = (colors[b]||0)+1; });
      const top = Object.entries(colors).sort((a,b)=>b[1]-a[1]).slice(0,10);
      const fixed = [...document.querySelectorAll('*')].filter(el => { const s = getComputedStyle(el); return (s.position === 'fixed' || s.position === 'sticky') && el.getBoundingClientRect().height > 20; }).slice(0,6).map(el => ({ tag: el.tagName, cls: (el.className||'').toString().slice(0,60), h: Math.round(el.getBoundingClientRect().height), text: txt(el).slice(0,60) }));
      return { title: document.title, h1: heads.filter(x=>x.tag==='H1').map(x=>x.t), heads: heads.slice(0, 45), tel, wa, imgs, body: cs('body'), header: cs('header'), btn: cs('a[class*=btn],button,a[class*=button]'), colors: top, fixed, docHeight: document.body.scrollHeight, textLen: document.body.innerText.length };
    });
    out[t.key].sizes[w] = data;
    await page.close();
  }
}
fs.writeFileSync('/tmp/refs.json', JSON.stringify(out, null, 1));
console.log('done');
await browser.close();
