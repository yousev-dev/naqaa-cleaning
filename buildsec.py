import re, io

REG = [
 ("شمال الرياض", 7, ["الملقا","النرجس","حطين","الصحافة","الياسمين","العقيق","الوادي"], "أكثر الطلبات: فلل بمسابح، تنظيف بعد التشطيب، وعقود تنظيف دورية."),
 ("شرق الرياض", 5, ["قرطبة","الحمراء","الرمال","النسيم","الخالدية"], "أكثر الطلبات: شقق ومجالس، غسيل كنب وسجاد، وتنظيف خزانات."),
 ("غرب الرياض", 5, ["طويق","ظهرة لبن","المونسية","العريجاء","الدار البيضاء"], "أكثر الطلبات: فلل عائلية، جلي رخام، وتنظيف واجهات."),
 ("جنوب الرياض", 4, ["الشفا","المنار","العزيزية","بدر"], "أكثر الطلبات: استراحات وفلل كبيرة، تنظيف شامل بعد البناء."),
 ("وسط الرياض", 4, ["العليا","الملز","الفيصلية","المربع"], "أكثر الطلبات: مكاتب وشركات بعقود شهرية، وشقق مفروشة بين المواسم."),
]
SVC = [
 ("svc-homes","i-villa","تنظيف المنازل والفلل في الرياض","تنظيف شامل أو عميق للشقق والفلل والقصور، يشمل الغرف والمناطق والحمامات والمداخل، مع تنظيم الأثاث وإعادة ترتيبه.","اطلب معاينة"),
 ("svc-fabric","i-sofa","غسيل الكنب والسجاد بالبخار","غسيل الكنب والمجالس والسجاد والموكيت بالبخار، وإزالة البقع والروائح، مع خيار الاستلام والتوصيل للسجاد.","اطلب معاينة"),
 ("svc-water","i-tank","تنظيف الخزانات والمسابح","غسيل وتعقيم خزانات المياه العلوية والأرضية وفحص العزل، وتنظيف المسابح ومعالجة المياه والطحالب وغسل الفلاتر.","اطلب معاينة"),
 ("svc-stone","i-marble","جلي الرخام وتنظيف الواجهات","جلي وتلميع الرخام وإزالة الخدوش وحماية السطح، وتنظيف واجهات الزجاج والكلادينج والحجر للفلل والأبراج.","اطلب معاينة"),
 ("svc-office","i-office","عقود تنظيف للمكاتب والشركات","زيارات دورية أسبوعية أو شهرية بعد ساعات الدوام، بفريق ثابت يعرف المكان، وفاتورة ضريبية شهرية.","اطلب عرض عقد"),
]
SUB_D = "من الشمال للجنوب: فلل ومسابح في الملقا وحطين، شقق جديدة في النرجس والعارض، مكاتب في العليا والملز، وفلل واستراحات في الشفا. فريق ومعدات حسب الحي ونوع العقار."
SUB_A = "نقاء شركة تنظيف بالرياض، متخصصة في تنظيف المنازل والفلل والشقق والمكاتب، وغسيل الكنب والمجالس والسجاد، وتنظيف وتعقيم خزانات المياه وصيانة المسابح، وجلي رخام وتنظيف واجهات."
SUB_A2 = "نبدأ بطلب معاينة أو وصف دقيق، وينحدد الخطة والمدة والسعر قبل ما يبدأ الفريق. ونرتب المكان بعد الانتهاء ونراجع الملاحظات معك قبل ما نمشي."
SPECS = [("نطاق الخدمة","الرياض، جميع الأحياء"),("المواعيد","صباحاً ومساءً"),("العقود","أسبوعية وشهرية"),("الدفع","يُحدَّد مع العرض")]
COVER = 'نغطي أكثر من <span class="font-700 text-ink">25 حياً</span> داخل الرياض، وخارجها بالتنسيق المسبق.'
PIN = '<svg class="ico text-[14px] text-brand"><use href="#i-pin"/></svg>'
CTAS = ('<a href="#request" class="btn-blue btn-sm">تأكد من تغطية حيّك</a>'
        '<a href="https://wa.me/9665XXXXXXXX" class="btn-quiet btn-sm"><svg class="ico text-[16px] text-wa"><use href="#i-wa"/></svg>اسأل على واتساب</a>')
ARROW = '<svg class="ico text-[13px]"><use href="#i-arrow"/></svg>'

def chips(cs, cls="grid grid-cols-2 gap-1 text-[11px]", pad="px-2 py-1"):
    return f'<div class="mt-2 {cls}">' + "".join(f'<span class="chip {pad} text-center">{c}</span>' for c in cs) + '</div>'

def pill(n):
    return f'<span class="rounded-md bg-brandlight px-1.5 py-0.5 text-[10px] font-700 text-brand">{n} أحياء</span>'

# ---------- option 1: centered header, one full-width row ----------
def d1():
    cards = "".join(
        f'<div class="tile flex flex-col p-4"><div class="flex flex-wrap items-center gap-1.5"><h3 class="text-[14px] font-700">{n}</h3>{pill(c)}</div>'
        + chips(cs, "grid grid-cols-2 gap-1 text-[11px] min-h-[126px] content-start") + f'<p class="mt-2 text-[11px] leading-5 text-ink2">{ds}</p></div>' for n, c, cs, ds in REG)
    return f'''<section id="districts" class="sec bg-sand">
  <div class="wrap">
    <div class="mx-auto max-w-[760px] text-center">
      <p class="eyebrow eyebrow-c">الأحياء</p>
      <h2 class="h2 mt-2">نخدم جميع أحياء الرياض</h2>
      <p class="sub">{SUB_D}</p>
      <div class="mt-5 flex flex-wrap items-center justify-center gap-2">{CTAS}</div>
      <p class="mx-auto mt-4 inline-flex items-center gap-2 rounded-full border border-line bg-white px-3.5 py-2 text-[12px] text-ink2">{PIN}<span>{COVER}</span></p>
    </div>
    <div class="mt-9 grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-5">{cards}</div>
  </div>
</section>'''

def a1():
    tiles = "".join(
        f'<div id="{i}" class="tile flex flex-col p-4"><span class="ico-badge h-10 w-10 text-[18px]"><svg class="ico"><use href="#{ic}"/></svg></span>'
        f'<h3 class="mt-2.5 text-[14px] font-700 leading-6">{t}</h3><p class="mt-1.5 text-[11px] leading-5 text-ink2">{d}</p>'
        f'<a href="#request" class="mt-auto pt-3 inline-flex items-center gap-1 text-[11px] font-700 text-brand">{c}{ARROW}</a></div>' for i, ic, t, d, c in SVC)
    specs = "".join(f'<div><dt class="text-[11px] text-ink2">{k}</dt><dd class="mt-0.5 text-[12px] font-700">{v}</dd></div>' for k, v in SPECS)
    return f'''<section id="about" class="sec">
  <div class="wrap">
    <div class="mx-auto max-w-[760px] text-center">
      <p class="eyebrow eyebrow-c">من نحن</p>
      <h2 class="h2 mt-2">شركة تنظيف في الرياض تعمل على التفاصيل</h2>
      <p class="sub">{SUB_A}</p>
      <p class="mt-2 text-[13px] leading-7 text-ink2">{SUB_A2}</p>
    </div>
    <dl class="mx-auto mt-7 grid max-w-[860px] grid-cols-2 gap-4 rounded-2xl border border-line bg-white px-5 py-4 text-center sm:grid-cols-4">{specs}</dl>
    <div class="mt-8 grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-5">{tiles}</div>
  </div>
</section>'''

# ---------- option 2: interlocked header + one framed panel ----------
def d2():
    cells = "".join(
        f'<div class="bg-white p-4"><h3 class="text-[14px] font-700">{n}</h3>'
        f'<span class="mt-0.5 block text-[11px] font-700 text-brand">{c} أحياء</span>'
        f'<div class="mt-2.5 flex flex-wrap gap-1 text-[11px]">' + "".join(f'<span class="chip px-2 py-1">{x}</span>' for x in cs) + '</div>'
        f'<p class="mt-2.5 text-[11px] leading-5 text-ink2">{ds}</p></div>' for n, c, cs, ds in REG)
    return f'''<section id="districts" class="sec bg-sand">
  <div class="wrap">
    <div class="flex flex-col gap-5 lg:flex-row lg:items-end lg:justify-between">
      <div class="max-w-[620px]">
        <p class="eyebrow">الأحياء</p>
        <h2 class="h2 mt-2">نخدم جميع أحياء الرياض</h2>
        <p class="sub">{SUB_D}</p>
      </div>
      <div class="flex flex-wrap items-center gap-2 lg:shrink-0 lg:pb-1">{CTAS}</div>
    </div>
    <div class="mt-7 overflow-hidden rounded-2xl border border-line bg-white">
      <div class="flex items-center justify-between gap-3 border-b border-line bg-sand px-5 py-3">
        <p class="flex items-center gap-2 text-[12px] text-ink2">{PIN}<span>{COVER}</span></p>
        <span class="hidden shrink-0 text-[11px] font-700 text-brand sm:block">تغطية حسب الحي ونوع العقار</span>
      </div>
      <div class="grid gap-px bg-line sm:grid-cols-2 lg:grid-cols-5">{cells}</div>
    </div>
  </div>
</section>'''

def a2():
    cells = "".join(
        f'<div id="{i}" class="flex flex-col bg-white p-4"><span class="ico-badge h-10 w-10 text-[18px]"><svg class="ico"><use href="#{ic}"/></svg></span>'
        f'<h3 class="mt-2.5 text-[14px] font-700 leading-6">{t}</h3><p class="mt-1.5 text-[11px] leading-5 text-ink2">{d}</p>'
        f'<a href="#request" class="mt-auto pt-3 inline-flex items-center gap-1 text-[11px] font-700 text-brand">{c}{ARROW}</a></div>' for i, ic, t, d, c in SVC[:4])
    specs = "".join(f'<div class="bg-white px-4 py-2.5"><dt class="text-[10.5px] text-ink2">{k}</dt><dd class="mt-0.5 text-[12px] font-700">{v}</dd></div>' for k, v in SPECS)
    return f'''<section id="about" class="sec">
  <div class="wrap">
    <div class="flex flex-col gap-5 lg:flex-row lg:items-end lg:justify-between">
      <div class="max-w-[620px]">
        <p class="eyebrow">من نحن</p>
        <h2 class="h2 mt-2">شركة تنظيف في الرياض تعمل على التفاصيل</h2>
        <p class="sub">{SUB_A}</p>
      </div>
      <a href="#request" class="btn-blue btn-sm shrink-0 lg:mb-1">اطلب معاينة</a>
    </div>
    <div class="mt-7 overflow-hidden rounded-2xl border border-line bg-white">
      <div class="grid gap-px border-b border-line bg-line sm:grid-cols-2 lg:grid-cols-4">{specs}</div>
      <div class="grid gap-px bg-line sm:grid-cols-2 lg:grid-cols-4">{cells}</div>
      <div class="flex flex-col gap-3 border-t border-line p-4 sm:flex-row sm:items-center sm:justify-between">
        <div class="flex items-start gap-3"><span class="ico-badge h-10 w-10 shrink-0 text-[18px]"><svg class="ico"><use href="#i-office"/></svg></span>
          <div><h3 class="text-[14px] font-700">{SVC[4][2]}</h3><p class="mt-1 text-[11px] leading-5 text-ink2">{SVC[4][3]}</p></div></div>
        <a href="#request" class="btn-blue btn-sm shrink-0">{SVC[4][4]}</a>
      </div>
    </div>
  </div>
</section>'''

# ---------- option 3: editorial rail spanning 2 rows + mosaic + wide strip ----------
RAIL_CSS = 'flex flex-col rounded-2xl bg-branddeep p-5 text-white lg:row-span-2'
EYE_DARK = '<p class="flex items-center gap-2 text-[12px] font-700 tracking-[0.12em] text-white/60"><span class="block h-[2px] w-6 rounded-full bg-amber"></span>'
BTN_AMBER = 'inline-flex items-center justify-center gap-2 rounded-xl bg-amber px-4 py-2.5 text-[13px] font-700 text-white'
BTN_GHOST = 'inline-flex items-center justify-center gap-2 rounded-xl border border-white/25 px-4 py-2.5 text-[13px] font-700 text-white'

def d3():
    cards = "".join(
        f'<div class="tile flex flex-col p-4"><div class="flex flex-wrap items-center gap-1.5"><h3 class="text-[14px] font-700">{n}</h3>{pill(c)}</div>'
        + chips(cs, "grid grid-cols-3 gap-1 text-[11px]") + f'<p class="mt-2 text-[11px] leading-5 text-ink2">{ds}</p></div>' for n, c, cs, ds in REG[:4])
    n, c, cs, ds = REG[4]
    strip = (f'<div class="mt-4 flex flex-col gap-3 rounded-2xl border border-line bg-white p-4 lg:flex-row lg:items-center lg:gap-8">'
             f'<div class="lg:w-[300px] lg:shrink-0"><div class="flex flex-wrap items-center gap-2"><h3 class="text-[14px] font-700">{n}</h3>{pill(c)}</div>'
             f'<p class="mt-1 text-[11px] leading-5 text-ink2">{ds}</p></div>'
             f'<div class="grid flex-1 grid-cols-2 gap-1.5 text-[11px] lg:grid-cols-4">' + "".join(f'<span class="chip px-2 py-1 text-center">{x}</span>' for x in cs) + '</div></div>')
    return f'''<section id="districts" class="sec bg-sand">
  <div class="wrap">
    <div class="grid gap-4 lg:grid-cols-3">
      <div class="{RAIL_CSS}">
        {EYE_DARK}الأحياء</p>
        <h2 class="mt-2 text-[24px] font-700 leading-[1.35]">نخدم جميع أحياء الرياض</h2>
        <p class="mt-3 text-[13px] leading-7 text-white/70">{SUB_D}</p>
        <div class="mt-5 flex flex-col gap-2"><a href="#request" class="{BTN_AMBER}">تأكد من تغطية حيّك</a>
        <a href="https://wa.me/9665XXXXXXXX" class="{BTN_GHOST}"><svg class="ico text-[16px]"><use href="#i-wa"/></svg>اسأل على واتساب</a></div>
        <div class="mt-auto flex items-center gap-2 border-t border-white/15 pt-4 text-[11.5px] leading-6 text-white/70"><svg class="ico text-[14px] text-amber"><use href="#i-pin"/></svg><span>أكثر من <span class="font-700 text-white">25 حياً</span> داخل الرياض، وخارجها بالتنسيق المسبق.</span></div>
      </div>
      {cards}
    </div>
    {strip}
  </div>
</section>'''

def a3():
    cards = "".join(
        f'<div id="{i}" class="tile flex flex-col p-4"><span class="ico-badge h-10 w-10 text-[18px]"><svg class="ico"><use href="#{ic}"/></svg></span>'
        f'<h3 class="mt-2.5 text-[14px] font-700 leading-6">{t}</h3><p class="mt-1.5 text-[11px] leading-5 text-ink2">{d}</p>'
        f'<a href="#request" class="mt-auto pt-3 inline-flex items-center gap-1 text-[11px] font-700 text-brand">{c}{ARROW}</a></div>' for i, ic, t, d, c in SVC[:4])
    specs = "".join(f'<div class="flex items-center justify-between gap-3 border-t border-white/15 py-2 text-[11.5px]"><span class="text-white/60">{k}</span><span class="font-700">{v}</span></div>' for k, v in SPECS)
    i, ic, t, d, c = SVC[4]
    strip = (f'<div class="mt-4 flex flex-col gap-3 rounded-2xl border border-line bg-white p-4 sm:flex-row sm:items-center sm:justify-between">'
             f'<div class="flex items-start gap-3"><span class="ico-badge h-10 w-10 shrink-0 text-[18px]"><svg class="ico"><use href="#i-office"/></svg></span>'
             f'<div><h3 class="text-[14px] font-700">{t}</h3><p class="mt-1 text-[11px] leading-5 text-ink2">{d}</p></div></div>'
             f'<a href="#request" class="btn-blue btn-sm shrink-0">{c}</a></div>')
    return f'''<section id="about" class="sec">
  <div class="wrap">
    <div class="grid gap-4 lg:grid-cols-3">
      <div class="{RAIL_CSS}">
        {EYE_DARK}من نحن</p>
        <h2 class="mt-2 text-[24px] font-700 leading-[1.35]">شركة تنظيف في الرياض تعمل على التفاصيل</h2>
        <p class="mt-3 text-[12.5px] leading-7 text-white/70">{SUB_A}</p>
        <div class="mt-auto pt-4">{specs}</div>
      </div>
      {cards}
    </div>
    {strip}
  </div>
</section>'''

html = open('index.html').read()
for n, (d, a) in {1: (d1(), a1()), 2: (d2(), a2()), 3: (d3(), a3())}.items():
    s = re.sub(r'<section id="districts".*?</section>', lambda m: d, html, count=1, flags=re.S)
    s = re.sub(r'<section id="about".*?</section>', lambda m: a, s, count=1, flags=re.S)
    s = s.replace('<meta name="robots" content="noindex">', '')
    s = s.replace('</head>', '<meta name="robots" content="noindex">\n</head>')
    open(f'sec-{n}.html', 'w').write(s)
    print(n, 'written', len(s))
