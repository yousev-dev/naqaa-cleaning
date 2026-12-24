import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox'] });
const read = (p) => p.evaluate(() => { const h=document.getElementById('site-header'); const r=h.getBoundingClientRect(); return {y:Math.round(window.scrollY), top:Math.round(r.top)}; });
const wheel = async (p, dy, n) => { for(let i=0;i<n;i++){ await p.mouse.wheel({deltaY:dy}); await new Promise(r=>setTimeout(r,16)); } await new Promise(r=>setTimeout(r,350)); };
for (const [w,h,tag,mobile] of [[1440,900,'desktop',false],[390,844,'mobile',true]]) {
  const p = await b.newPage();
  await p.setViewport({ width:w, height:h, isMobile: mobile, hasTouch: mobile });
  await p.goto('https://naqaa-cleaning-riyadh.vercel.app/', { waitUntil:'networkidle0' });
  await new Promise(r=>setTimeout(r,500));
  await wheel(p, 4, 60);  console.log(tag,'down 240 ->', JSON.stringify(await read(p)));
  await wheel(p, -4, 25); console.log(tag,'up 100 ->', JSON.stringify(await read(p)));
  await p.close();
}
await b.close();
