import re
REG = [
 ("شمال الرياض", 7, ["الملقا","النرجس","حطين","الصحافة","الياسمين","العقيق","الوادي"], "فلل بمسابح وتنظيف بعد التشطيب"),
 ("شرق الرياض", 5, ["قرطبة","الحمراء","الرمال","النسيم","الخالدية"], "شقق ومجالس وغسيل كنب"),
 ("غرب الرياض", 5, ["طويق","ظهرة لبن","المونسية","العريجاء","الدار البيضاء"], "فلل عائلية وجلي رخام"),
 ("جنوب الرياض", 4, ["الشفا","المنار","العزيزية","بدر"], "استراحات وتنظيف بعد البناء"),
 ("وسط الرياض", 4, ["العليا","الملز","الفيصلية","المربع"], "مكاتب وعقود شهرية"),
]
SVC = [("i-villa","تنظيف المنازل والفلل"),("i-sofa","غسيل الكنب والسجاد"),("i-tank","تنظيف الخزانات والمسابح"),("i-marble","جلي الرخام والواجهات"),("i-office","عقود للمكاتب والشركات")]
SUB_D = "من الشمال للجنوب: فلل ومسابح في الملقا وحطين، شقق جديدة في النرجس والعارض، مكاتب في العليا والملز، وفلل واستراحات في الشفا."
SUB_A = "نقاء شركة تنظيف بالرياض، متخصصة في تنظيف المنازل والفلل والشقق والمكاتب، وغسيل الكنب والمجالس والسجاد، وتنظيف وتعقيم خزانات المياه وصيانة المسابح، وجلي رخام وتنظيف واجهات."
SPECS = [("نطاق الخدمة","الرياض، جميع الأحياء"),("المواعيد","صباحاً ومساءً"),("العقود","أسبوعية وشهرية"),("الدفع","يُحدَّد مع العرض")]
STEPS = [("01","زيارة ومعاينة","نمر على المكان ونحدد النطاق"),("02","خطة وسعر","مدة وفريق وسعر قبل البدء"),("03","تنفيذ بفريق ثابت","معدات ومواد حسب السطح"),("04","تسليم ومراجعة","نرتب ونراجع الملاحظات معك")]
PIN = '<svg class="ico text-[14px] text-brand"><use href="#i-pin"/></svg>'
ARROW = '<svg class="ico text-[13px]"><use href="#i-arrow"/></svg>'
CTAS = ('<a href="#request" class="btn-blue btn-sm">تأكد من تغطية حيّك</a>'
        '<a href="https://wa.me/9665XXXXXXXX" class="btn-quiet btn-sm"><svg class="ico text-[16px] text-wa"><use href="#i-wa"/></svg>اسأل على واتساب</a>')

def eye(t, dark=False):
    return (f'<p class="flex items-center gap-2 text-[12px] font-700 tracking-[0.12em] {"text-white/60" if dark else "text-brand"}">'
            f'<span class="block h-[2px] w-6 rounded-full bg-amber"></span>{t}</p>')

# ============ CONCEPT 1: coverage map ============
def map_block(name, cnt, first, tone):
    bg = {"n":"bg-brandlight","c":"bg-[#fdf3e0]","s":"bg-brandlight"}[tone]
    pin = '<svg class="ico text-[12px] text-amber"><use href="#i-pin"/></svg>' if tone=="c" else ''
    return (f'<div class="{bg} p-3">'
            f'<div class="flex items-center justify-between gap-2"><h3 class="text-[13px] font-700">{name}</h3>'
            f'<span class="rounded-md bg-white px-1.5 py-0.5 text-[10px] font-700 text-brand">{cnt} أحياء</span></div>'
            f'<p class="mt-1.5 text-[10px] leading-5 text-ink2">{" · ".join(first)}</p></div>')

def c1():
    d = "".join(
        f'<div class="rounded-xl border border-line bg-white p-3"><div class="flex items-center justify-between gap-2">'
        f'<h3 class="text-[13px] font-700">{n}</h3><span class="rounded-md bg-brandlight px-1.5 py-0.5 text-[10px] font-700 text-brand">{c} أحياء</span></div>'
        f'<p class="mt-1.5 flex flex-wrap gap-1 text-[10.5px] text-ink2">' + "".join(f'<span class="rounded border border-line px-1.5 py-0.5">{x}</span>' for x in cs[:4]) + '</p></div>' for n,c,cs,ds in REG)
    m = (f'<div class="rounded-2xl border border-line bg-sand p-3">'
         f'<div class="grid gap-2 sm:grid-cols-3">'
         f'<div class="sm:col-span-3">{map_block(REG[0][0],REG[0][1],REG[0][2],"n")}</div>'
         f'<div class="sm:col-start-1">{map_block(REG[1][0],REG[1][1],REG[1][2],"s")}</div>'
         f'<div class="sm:col-start-2">{map_block(REG[4][0],REG[4][1],REG[4][2],"c")}</div>'
         f'<div class="sm:col-start-3">{map_block(REG[2][0],REG[2][1],REG[2][2],"s")}</div>'
         f'<div class="sm:col-span-3">{map_block(REG[3][0],REG[3][1],REG[3][2],"n")}</div>'
         f'</div><p class="mt-2 flex items-center justify-center gap-1.5 text-[10.5px] text-ink2">{PIN}مخطط تغطية: أكثر من 25 حياً داخل الرياض — كل منطقة بفريقها ومعداتها</p></div>')
    return f'''<section id="districts" class="sec bg-sand"><div class="wrap">
  <div class="grid gap-8 lg:grid-cols-[0.85fr_1.15fr] lg:items-center lg:gap-12">
    <div>{eye("الأحياء")}<h2 class="h2 mt-2">نخدم جميع أحياء الرياض</h2>
      <p class="sub">{SUB_D}</p>
      <p class="mt-4 rounded-xl border border-line bg-white p-3 text-[12px] leading-6 text-ink2">{PIN}<span> كل منطقة لها فريق ومعدات تناسب نوع العقار فيها.</span></p>
      <div class="mt-5 flex flex-wrap items-center gap-2">{CTAS}</div></div>
    <div>{m}</div>
  </div></div></section>'''

def c1_about():
    steps = "".join(
        f'<div class="flex items-start gap-3 rounded-xl border border-line bg-white p-3">'
        f'<span class="text-[18px] font-800 leading-none text-amber">{n}</span>'
        f'<div><h3 class="text-[13px] font-700">{t}</h3><p class="mt-1 text-[11px] leading-5 text-ink2">{d}</p></div></div>' for n,t,d in STEPS)
    svc = "".join(f'<span class="flex items-center gap-1.5 rounded-lg border border-line bg-white px-2.5 py-1.5 text-[11.5px] text-ink2"><svg class="ico text-[14px] text-brand"><use href="#{i}"/></svg>{t}</span>' for i,t in SVC)
    specs = "".join(f'<div class="text-center"><dt class="text-[10.5px] text-ink2">{k}</dt><dd class="mt-0.5 text-[12px] font-700">{v}</dd></div>' for k,v in SPECS)
    return f'''<section id="about" class="sec"><div class="wrap">
  <div class="max-w-[680px]">{eye("من نحن")}<h2 class="h2 mt-2">فريق واحد يغطي الرياض من أول زيارة</h2>
    <p class="sub">{SUB_A}</p>
    <a href="#request" class="btn-blue btn-sm mt-4 inline-flex">اطلب معاينة</a></div>
  <div class="mt-7 grid gap-3 sm:grid-cols-2 lg:grid-cols-4">{steps}</div>
  <div class="mt-6 flex flex-wrap items-center gap-2">{svc}</div>
  <dl class="mt-6 grid grid-cols-2 gap-4 border-t border-line pt-5 sm:grid-cols-4">{specs}</dl>
</div></section>'''

# ============ CONCEPT 2: district picker ============
def c2():
    JS = "".join(f'M["{x}"]="{n}";' for n,c,cs,ds in REG for x in cs)
    opts = "".join(f'<option value="{x}"></option>' for n,c,cs,ds in REG for x in cs)
    groups = "".join(
        f'<div class="flex items-start gap-3 border-b border-line py-2 last:border-0">'
        f'<span class="w-[92px] shrink-0 pt-1 text-[11.5px] font-700">{n}<span class="block text-[10px] font-400 text-ink2">{c} أحياء</span></span>'
        f'<div class="flex flex-wrap gap-1">' + "".join(f'<button type="button" class="dzq chip px-2 py-1 text-[11px]" data-d="{x}">{x}</button>' for x in cs) + '</div></div>'
        for n,c,cs,ds in REG)
    return f'''<section id="districts" class="sec bg-sand"><div class="wrap">
  <div class="max-w-[700px]">{eye("الأحياء")}<h2 class="h2 mt-2">هل نغطي حيّك؟ اكتبه واعرف</h2>
    <p class="sub">{SUB_D}</p></div>
  <div class="mt-6 grid gap-4 lg:grid-cols-[1.02fr_0.98fr] lg:items-start">
    <div class="rounded-2xl border border-line bg-white p-4">
      <label for="dz" class="text-[12px] font-700 text-ink2">اسم الحي</label>
      <input id="dz" list="dzlist" autocomplete="off" placeholder="مثال: الملقا"
        class="mt-1.5 w-full appearance-none rounded-xl border border-line bg-sand px-3.5 py-2.5 text-[14px] outline-none focus:border-brand [&::-webkit-calendar-picker-indicator]:hidden [&::-webkit-list-button]:hidden">
      <datalist id="dzlist">{opts}</datalist>
      <style>#dz::-webkit-calendar-picker-indicator,#dz::-webkit-list-button{{display:none!important;opacity:0;width:0}}</style>
      <div id="dzout" class="mt-3 rounded-xl border border-dashed border-line bg-sand px-3.5 py-3 text-[12.5px] leading-6 text-ink2">اكتب حيّك أو اختر من الأحياء على اليسار.</div>
      <div class="mt-3 flex flex-wrap items-center gap-2">{CTAS}</div>
    </div>
    <div class="rounded-2xl border border-line bg-white p-4">
      <p class="text-[11px] font-700 tracking-[0.1em] text-ink2">أحياء نخدمها كثيراً حسب المنطقة</p>
      <div class="mt-1">{groups}</div>
    </div>
  </div></div>
<script>
(function(){{
  var M={{}};
  {JS}
  var el=document.getElementById('dz'), out=document.getElementById('dzout');
  function show(v){{
    v=(v||'').trim();
    if(!v){{ out.className='mt-3 rounded-xl border border-dashed border-line bg-sand px-3.5 py-3 text-[12.5px] leading-6 text-ink2';
      out.innerHTML='اكتب حيّك أو اختر من الأحياء على اليسار.'; return; }}
    var r=M[v];
    out.className='mt-3 rounded-xl border border-brand/30 bg-brandlight px-3.5 py-3 text-[12.5px] leading-6';
    out.innerHTML = r
      ? '<span class="font-700 text-ink">'+v+'</span> داخل <span class="font-700 text-brand">'+r+'</span> — نغطيه. زيارة معاينة مجانية، وفريق المنطقة هو اللي يجيك.<div class="mt-1 text-[11.5px] text-ink2">أقرب موعد: صباحاً أو مساءً · عقود أسبوعية وشهرية</div>'
      : 'ما لقينا <span class="font-700 text-ink">'+v+'</span> في قائمتنا. أرسل الاسم على واتساب ونأكد لك التغطية قبل أي حجز.';
  }}
  el.addEventListener('input',function(){{show(el.value);}});
  Array.prototype.forEach.call(document.querySelectorAll('.dzq'),function(b){{
    b.addEventListener('click',function(){{el.value=b.dataset.d;show(b.dataset.d);}});
  }});
}})();
</script></section>'''

def c2_about():
    SP2 = "".join(f'<div><dt class="text-[11px] text-ink2">{k}</dt><dd class="mt-0.5 text-[13px] font-700">{v}</dd></div>' for k,v in SPECS)
    rows = "".join(
        f'<div class="flex items-center justify-between gap-3 border-b border-line py-2.5 last:border-0">'
        f'<span class="flex items-center gap-2 text-[13px] font-700"><svg class="ico text-[16px] text-brand"><use href="#{i}"/></svg>{t}</span>'
        f'<span class="text-[11px] text-ink2">{REG[k%5][0]}</span></div>' for k,(i,t) in enumerate(SVC))
    return f'''<section id="about" class="sec"><div class="wrap">
  <div class="grid gap-8 lg:grid-cols-[0.9fr_1.1fr] lg:items-start lg:gap-12">
    <div>{eye("من نحن")}<h2 class="h2 mt-2">اللي يوصلك بعد ما تعرف حيّك</h2>
      <p class="sub">{SUB_A}</p>
      <dl class="mt-5 grid grid-cols-2 gap-4 border-t border-line pt-4">
        {SP2}</dl></div>
    <div class="rounded-2xl border border-line bg-white p-4">
      <p class="text-[11px] font-700 tracking-[0.1em] text-ink2">خمس خدمات تصل لنفس الحي</p>
      <div class="mt-1">{rows}</div>
      <a href="#request" class="btn-blue btn-sm mt-3 w-full">احجز زيارة لحيّك</a>
    </div>
  </div></div></section>'''

# ============ CONCEPT 3: numbers + process ============
def c3():
    stats = [("25+","حي مغطى"),("5","مناطق في الرياض"),("5","خطوط خدمات"),("48","ساعة للرد على العقد")]
    sb = "".join(f'<div class="rounded-xl border border-line bg-white px-4 py-3 text-center"><div class="text-[28px] font-800 leading-none text-brand">{n}</div><div class="mt-1 text-[11px] text-ink2">{l}</div></div>' for n,l in stats)
    names = " · ".join(x for n,c,cs,ds in REG for x in cs)
    steps = "".join(
        f'<div class="relative rounded-xl border border-line bg-white p-3">'
        f'<span class="text-[11px] font-800 text-amber">{n}</span>'
        f'<h3 class="mt-1 text-[13px] font-700">{t}</h3><p class="mt-1 text-[11px] leading-5 text-ink2">{d}</p></div>' for n,t,d in STEPS)
    return f'''<section id="districts" class="sec bg-sand"><div class="wrap">
  <div class="max-w-[680px]">{eye("الأحياء")}<h2 class="h2 mt-2">تغطية نقيسها بالأرقام لا بالوعود</h2>
    <p class="sub">{SUB_D}</p></div>
  <div class="mt-6 grid grid-cols-2 gap-3 lg:grid-cols-4">{sb}</div>
  <div class="mt-4 grid gap-3 sm:grid-cols-2 lg:grid-cols-4">{steps}</div>
  <div class="mt-4 flex flex-col gap-3 rounded-2xl border border-line bg-white p-4 lg:flex-row lg:items-center lg:justify-between">
    <p class="text-[11.5px] leading-6 text-ink2"><span class="font-700 text-ink">الأحياء:</span> {names}</p>
    <div class="flex shrink-0 flex-wrap gap-2">{CTAS}</div>
  </div>
</div></section>'''

def c3_about():
    stats = [("25+","حي داخل الرياض"),("5","خطوط خدمات"),("صباحاً ومساءً","مواعيد الزيارة"),("أسبوعية وشهرية","عقود المكاتب")]
    sb = "".join(f'<div class="border-t border-line pt-3"><div class="text-[24px] font-800 leading-none text-brand">{n}</div><div class="mt-1.5 text-[11px] text-ink2">{l}</div></div>' for n,l in stats)
    rows = "".join(f'<li class="flex items-center gap-2 border-b border-line py-2 text-[12px] last:border-0"><svg class="ico text-[15px] text-brand"><use href="#{i}"/></svg>{t}</li>' for i,t in SVC)
    return f'''<section id="about" class="sec"><div class="wrap">
  <div class="grid gap-8 lg:grid-cols-[1.1fr_0.9fr] lg:items-start lg:gap-12">
    <div>{eye("من نحن")}<h2 class="h2 mt-2">تنظيف الرياض بتفاصيل كاملة</h2>
      <p class="sub">{SUB_A}</p>
      <div class="mt-6 grid grid-cols-2 gap-x-5 gap-y-5">{sb}</div></div>
    <div class="rounded-2xl border border-line bg-white p-4">
      <p class="text-[11px] font-700 tracking-[0.1em] text-ink2">ما نغطيه في نفس الزيارة</p>
      <ul class="mt-1">{rows}</ul>
      <a href="#request" class="btn-blue btn-sm mt-3 w-full">اطلب معاينة</a>
    </div>
  </div></div></section>'''

html = open('index.html').read()
for n,(d,a) in {1:(c1(),c1_about()),2:(c2(),c2_about()),3:(c3(),c3_about())}.items():
    s = re.sub(r'<section id="districts".*?</section>', lambda m: d, html, count=1, flags=re.S)
    s = re.sub(r'<section id="about".*?</section>', lambda m: a, s, count=1, flags=re.S)
    s = s.replace('</head>', '<meta name="robots" content="noindex">\n</head>')
    open(f'con-{n}.html','w').write(s)
    print(n, len(s))
