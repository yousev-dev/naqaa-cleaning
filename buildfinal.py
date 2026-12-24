import re, buildconcept as B

REG, SVC, STEPS, SPECS, CTAS, SUB_D = B.REG, B.SVC, B.STEPS, B.SPECS, B.CTAS, B.SUB_D
eye, PIN = B.eye, B.PIN

def map_block(name, cnt, districts, tone):
    bg = {"n":"bg-brandlight","c":"bg-[#fdf3e0]","s":"bg-brandlight"}[tone]
    pin = '<svg class="ico text-[12px] text-amber"><use href="#i-pin"/></svg>' if tone=="c" else ''
    return (f'<div class="{bg} p-2.5 sm:p-3">'
            f'<div class="flex items-center justify-between gap-2"><h3 class="flex items-center gap-1 text-[12.5px] font-700 sm:text-[13px]">{name}{pin}</h3>'
            f'<span class="shrink-0 rounded-md bg-white px-1.5 py-0.5 text-[10px] font-700 text-brand">{cnt} أحياء</span></div>'
            f'<p class="mt-1.5 text-[10px] leading-5 text-ink2">{" · ".join(districts)}</p></div>')

def districts():
    m = (f'<div class="rounded-2xl border border-line bg-sand p-3">'
         f'<div class="grid grid-cols-2 gap-px overflow-hidden rounded-xl border border-line bg-line sm:grid-cols-3">'
         f'<div class="col-span-2 sm:col-span-3">{map_block(REG[0][0],REG[0][1],REG[0][2],"n")}</div>'
         f'<div class="sm:col-start-1 sm:row-start-2">{map_block(REG[1][0],REG[1][1],REG[1][2],"s")}</div>'
         f'<div class="sm:col-start-3 sm:row-start-2">{map_block(REG[2][0],REG[2][1],REG[2][2],"s")}</div>'
         f'<div class="col-span-2 sm:col-span-1 sm:col-start-2 sm:row-start-2">{map_block(REG[4][0],REG[4][1],REG[4][2],"c")}</div>'
         f'<div class="col-span-2 sm:col-span-3">{map_block(REG[3][0],REG[3][1],REG[3][2],"n")}</div>'
         f'</div><p class="mt-2 flex items-start justify-center gap-1.5 text-center text-[10.5px] leading-5 text-ink2">{PIN}<span>مخطط تغطية: أكثر من 25 حياً داخل الرياض — كل منطقة بفريقها ومعداتها</span></p></div>')
    return f'''<section id="districts" class="sec bg-sand"><div class="wrap">
  <div class="grid gap-8 lg:grid-cols-[0.85fr_1.15fr] lg:items-center lg:gap-12">
    <div>{eye("الأحياء")}<h2 class="h2 mt-2">نخدم جميع أحياء الرياض</h2>
      <p class="sub">{SUB_D}</p>
      <p class="mt-4 flex items-start gap-2 rounded-xl border border-line bg-white p-3 text-[12px] leading-6 text-ink2">{PIN}<span>كل منطقة لها فريق ومعدات تناسب نوع العقار فيها.</span></p>
      <div class="mt-5 flex flex-wrap items-center gap-2">{CTAS}</div></div>
    <div>{m}</div>
  </div></div></section>'''

IDS = {"i-villa":"svc-homes","i-sofa":"svc-fabric","i-tank":"svc-water","i-marble":"svc-stone","i-office":"svc-office"}

def about():
    steps = "".join(
        f'<div class="flex items-start gap-3 rounded-xl border border-line bg-white p-3">'
        f'<span class="text-[18px] font-800 leading-none text-amber">{n}</span>'
        f'<div><h3 class="text-[13px] font-700">{t}</h3><p class="mt-1 text-[11px] leading-5 text-ink2">{d}</p></div></div>' for n,t,d in STEPS)
    svc = "".join(f'<span id="{IDS[i]}" class="flex items-center gap-1.5 rounded-lg border border-line bg-white px-2.5 py-1.5 text-[11.5px] text-ink2"><svg class="ico text-[14px] text-brand"><use href="#{i}"/></svg>{t}</span>' for i,t in SVC)
    specs = "".join(f'<div class="text-center"><dt class="text-[10.5px] text-ink2">{k}</dt><dd class="mt-0.5 text-[12px] font-700">{v}</dd></div>' for k,v in SPECS)
    return f'''<section id="about" class="sec"><div class="wrap">
  <div class="max-w-[680px]">{eye("من نحن")}<h2 class="h2 mt-2">فريق واحد يغطي الرياض من أول زيارة</h2>
    <p class="sub">{B.SUB_A}</p>
    <a href="#request" class="btn-blue btn-sm mt-4 inline-flex">اطلب معاينة</a></div>
  <div class="mt-7 grid gap-3 sm:grid-cols-2 lg:grid-cols-4">{steps}</div>
  <div class="mt-6 flex flex-wrap items-center gap-2">{svc}</div>
  <dl class="mt-6 grid grid-cols-2 gap-4 border-t border-line pt-5 sm:grid-cols-4">{specs}</dl>
</div></section>'''

p='parts/40-social.html'; h=open(p).read()
h2 = re.sub(r'<section id="districts".*?</section>', lambda m: districts(), h, count=1, flags=re.S)
h2 = re.sub(r'<section id="about".*?</section>', lambda m: about(), h2, count=1, flags=re.S)
open(p,'w').write(h2)
print('districts' , h2.count('id="districts"'), 'about', h2.count('id="about"'), 'svc ids', sum(h2.count(f'id="{v}"') for v in IDS.values()))
