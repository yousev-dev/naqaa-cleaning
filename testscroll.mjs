import puppeteer from 'puppeteer-core';
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome-stable', headless: 'new', args: ['--no-sandbox'] });
const read = (p) => p.evaluate(() => { const h=document.getElementById('site-header'); const r=h.getBoundingClientRect(); return {y:Math.round(window.scrollY), top:Math.round(r.top), t:getComputedStyle(h).transform}; });
const wheel = async (p, dy, n) => { for(let i=0;i<n;i++){ await p.mouse.wheel({deltaY:dy}); await new Promise(r=>setTimeout(r,16)); } await new Promise(r=>setTimeout(r,300)); };
for (const [w,h,tag,mobile] of [[1440,900,'desktop',false],[390,844,'mobile',true]]) {
  const p = await b.newPage();
  await p.setViewport({ width:w, height:h, isMobile: mobile, hasTouch: mobile });
  await p.goto('file:///workspace/naqaa-site/index.html', { waitUntil:'networkidle0' });
  await new Promise(r=>setTimeout(r,300));
  console.log('---',tag);
  await wheel(p, 3, 60);   console.log(tag,'fine down 180 ->', JSON.stringify(await read(p)));
  await wheel(p, 3, 15);   console.log(tag,'fine down +45 ->', JSON.stringify(await read(p)));
  await wheel(p, -3, 20);  console.log(tag,'fine up 60 ->', JSON.stringify(await read(p)));
  await wheel(p, -3, 40);  console.log(tag,'fine up 120 ->', JSON.stringify(await read(p)));
  await wheel(p, 200, 4);  console.log(tag,'coarse down ->', JSON.stringify(await read(p)));
  await wheel(p, -8, 3);   console.log(tag,'bounce up 24 (should stay hidden) ->', JSON.stringify(await read(p)));
  await wheel(p, -200, 2); console.log(tag,'coarse up ->', JSON.stringify(await read(p)));
  await p.close();
}
await b.close();
