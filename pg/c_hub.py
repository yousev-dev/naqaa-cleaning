# -*- coding: utf-8 -*-
HERO = """
<section class="relative overflow-hidden bg-[#eef4f9]">
  <div class="wrap grid gap-6 py-9 lg:grid-cols-[1.15fr_0.85fr] lg:items-center lg:gap-12 lg:py-12">
    <div>
      <p class="eyebrow">دليل الأحياء</p>
      <h1 class="h1 mt-2">أحياء الرياض التي نخدمها</h1>
      <p class="sub">الرياض ليست حياً واحداً، ونوع العقار يختلف من منطقة إلى أخرى: فلل بمسابح في الشمال، شقق جديدة في الأحياء السكنية الحديثة، مكاتب على المحاور التجارية، وفلل قديمة تحتاج تنظيفاً أعمق في الجنوب. لهذا نقسّم المدينة إلى خمس مناطق، ولكل منطقة فريق ومعدات تناسب ما فيها.</p>
      <ul class="mt-5 flex flex-wrap gap-2 text-[12px]">
        <li class="badge"><svg class="ico text-[13px]"><use href="#i-pin"/></svg>أكثر من 25 حياً</li>
        <li class="badge"><svg class="ico text-[13px]"><use href="#i-users"/></svg>فريق لكل منطقة</li>
        <li class="badge"><svg class="ico text-[13px]"><use href="#i-clock"/></svg>مواعيد صباحية ومسائية</li>
        <li class="badge"><svg class="ico text-[13px]"><use href="#i-receipt"/></svg>سعر مكتوب قبل البدء</li>
      </ul>
      <div class="mt-6 flex flex-wrap gap-2.5">
        <a href="#request" class="btn">تأكد من تغطية حيّك</a>
        <a href="https://wa.me/9665XXXXXXXX" class="btn-wa"><svg class="ico text-[18px]"><use href="#i-wa"/></svg>اسأل على واتساب</a>
      </div>
    </div>
    <div class="rounded-2xl border border-line bg-white p-4 shadow-card">
      <p class="text-[12px] font-700 text-brand">دليل الحي الأول</p>
      <a href="/districts/al-malqa/" class="mt-2 flex items-start gap-3 rounded-xl border border-line bg-sand p-3.5 transition hover:border-brand/40">
        <span class="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-brandlight text-brand"><svg class="ico text-[20px]"><use href="#i-villa"/></svg></span>
        <span class="flex-1"><span class="block text-[14px] font-700">تنظيف منازل وفلل في حي الملقا</span><span class="mt-1 block text-[11.5px] leading-6 text-ink2">شمال الرياض · فلل وأبراج سكنية · دليل الخدمات والمواعيد والأسعار في الحي</span></span>
        <svg class="ico mt-1 text-[15px] text-ink2/50"><use href="#i-arrow"/></svg>
      </a>
      <p class="mt-3 text-[11px] leading-5 text-ink2">بقية أحياء الرياض تُضاف تباعاً. لو حيّك غير مذكور بعد، اسألنا عنه على واتساب ونؤكد التغطية والموعد.</p>
    </div>
  </div>
</section>
"""

MAPSEC = """
<section id="map" class="sec">
  <div class="wrap grid gap-8 lg:grid-cols-[0.85fr_1.15fr] lg:items-center lg:gap-12">
    <div>
      <p class="eyebrow">التغطية</p>
      <h2 class="h2 mt-2">خريطة المناطق الخمس</h2>
      <p class="sub">الشمال أكثر ما نعمل فيه، ثم الوسط والشرق. الجنوب والغرب يكثر فيهما طلب التنظيف العميق بعد سنوات من السكن، وهو نوع مختلف من العمل يحتاج وقتاً أطول لكل متر.</p>
      <p class="mt-4 flex items-start gap-2 rounded-xl border border-line bg-sand p-3 text-[12px] leading-6 text-ink2"><svg class="ico mt-0.5 text-[14px] text-brand"><use href="#i-pin"/></svg><span>كل منطقة لها فريق ومعدات تناسب نوع العقار فيها.</span></p>
    </div>
    <div>{MAP}</div>
  </div>
</section>
"""

REGIONS = """
<section id="regions" class="sec bg-sand">
  <div class="wrap">
    <div class="max-w-[680px]">
      <p class="eyebrow">المناطق</p>
      <h2 class="h2 mt-2">خمس مناطق، ولكل واحدة طبيعتها</h2>
      <p class="sub">نوع العقار في كل منطقة يحدد الخدمة الأكثر طلباً فيها. هذه قراءة سريعة قبل أن تطلب.</p>
    </div>
    <div class="mt-7 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
      <div class="card p-5">
        <div class="flex items-center justify-between gap-2"><h3 class="h3">شمال الرياض</h3><span class="rounded-md bg-brandlight px-1.5 py-0.5 text-[10px] font-700 text-brand">7 أحياء</span></div>
        <p class="mt-2 text-[12.5px] leading-7 text-ink2">فلل كبيرة وأبراج سكنية حديثة. الطلب الغالب: تنظيف شامل للفلل، تنظيف بعد تسليم الشقق الجديدة، وغسيل الكنب والمجالس بالبخار.</p>
        <p class="mt-2 text-[11.5px] leading-6 text-ink2">الملقا · النرجس · حطين · الصحافة · الياسمين · العقيق · الوادي</p>
      </div>
      <div class="card p-5">
        <div class="flex items-center justify-between gap-2"><h3 class="h3">شرق الرياض</h3><span class="rounded-md bg-brandlight px-1.5 py-0.5 text-[10px] font-700 text-brand">5 أحياء</span></div>
        <p class="mt-2 text-[12.5px] leading-7 text-ink2">شقق عائلية وفلل متوسطة، وأسواق ومحلات على المحاور. الطلب الغالب: تنظيف دوري، وتنظيف مطابخ وحمامات بمواد أقوى للدهون والكلس.</p>
        <p class="mt-2 text-[11.5px] leading-6 text-ink2">قرطبة · الحمراء · الرمال · النسيم · الخالدية</p>
      </div>
      <div class="card p-5">
        <div class="flex items-center justify-between gap-2"><h3 class="h3">غرب الرياض</h3><span class="rounded-md bg-brandlight px-1.5 py-0.5 text-[10px] font-700 text-brand">5 أحياء</span></div>
        <p class="mt-2 text-[12.5px] leading-7 text-ink2">شقق كثيرة ومساحات متوسطة، وطلب عالٍ على التنظيف بعد السكن الطويل وقبل الانتقال. غالباً تنظيف عميق لا شامل.</p>
        <p class="mt-2 text-[11.5px] leading-6 text-ink2">طويق · ظهرة لبن · المونسية · العريجاء · الدار البيضاء</p>
      </div>
      <div class="card p-5">
        <div class="flex items-center justify-between gap-2"><h3 class="h3">وسط الرياض</h3><span class="rounded-md bg-brandlight px-1.5 py-0.5 text-[10px] font-700 text-brand">4 أحياء</span></div>
        <p class="mt-2 text-[12.5px] leading-7 text-ink2">مبانٍ قديمة ومكاتب وعيادات على المحاور. الطلب الغالب: عقود مكاتب بعد الدوام، وتنظيف واجهات وجلي رخام للمداخل.</p>
        <p class="mt-2 text-[11.5px] leading-6 text-ink2">العليا · الملز · الفيصلية · المربع</p>
      </div>
      <div class="card p-5">
        <div class="flex items-center justify-between gap-2"><h3 class="h3">جنوب الرياض</h3><span class="rounded-md bg-brandlight px-1.5 py-0.5 text-[10px] font-700 text-brand">4 أحياء</span></div>
        <p class="mt-2 text-[12.5px] leading-7 text-ink2">فلل واستراحات ومساحات أكبر بسعر أقل للمتر. الطلب الغالب: تنظيف عميق بعد سنوات، وتنظيف خزانات ومسابح، وتنظيف بعد ترميم.</p>
        <p class="mt-2 text-[11.5px] leading-6 text-ink2">الشفا · المنار · العزيزية · بدر</p>
      </div>
      <div class="card flex flex-col justify-between bg-branddeep p-5 text-white">
        <div><h3 class="h3 text-white">حيّك غير مذكور؟</h3><p class="mt-2 text-[12.5px] leading-7 text-white/75">نغطي أحياء كثيرة داخل هذه المناطق وغيرها. أرسل اسم الحي على واتساب ونؤكد التغطية والموعد المتاح.</p></div>
        <a href="https://wa.me/9665XXXXXXXX" class="btn-wa btn-sm mt-4 self-start"><svg class="ico text-[16px]"><use href="#i-wa"/></svg>اسأل عن حيّك</a>
      </div>
    </div>
  </div>
</section>
"""

SERV = """
<section id="services-in-areas" class="sec">
  <div class="wrap grid gap-8 lg:grid-cols-[1fr_1fr] lg:items-start lg:gap-12">
    <div>
      <p class="eyebrow">الخدمات</p>
      <h2 class="h2 mt-2">نفس الخدمات في كل حي، بأدوات تناسب العقار</h2>
      <p class="sub">الخدمة لا تتغير من حي لحي، لكن طريقة تنفيذها تتغير: فيلا بمساحة خارجية ليست كشقة في برج، ومكتب على محور تجاري ليس كمنزل مسكون.</p>
      <ul class="mt-5 space-y-2.5">
        <li><a href="/services/home-cleaning/" class="flex items-center justify-between gap-3 rounded-xl border border-line bg-white p-3.5 text-[13px] font-600 transition hover:border-brand hover:text-brand"><span class="flex items-center gap-2.5"><svg class="ico text-[17px] text-brand"><use href="#i-villa"/></svg>تنظيف المنازل والفلل</span><svg class="ico text-[15px] text-ink2/50"><use href="#i-arrow"/></svg></a></li>
        <li><a href="/#svc-fabric" class="flex items-center justify-between gap-3 rounded-xl border border-line bg-white p-3.5 text-[13px] font-600 transition hover:border-brand hover:text-brand"><span class="flex items-center gap-2.5"><svg class="ico text-[17px] text-brand"><use href="#i-sofa"/></svg>غسيل الكنب والمجالس والسجاد</span><svg class="ico text-[15px] text-ink2/50"><use href="#i-arrow"/></svg></a></li>
        <li><a href="/#svc-water" class="flex items-center justify-between gap-3 rounded-xl border border-line bg-white p-3.5 text-[13px] font-600 transition hover:border-brand hover:text-brand"><span class="flex items-center gap-2.5"><svg class="ico text-[17px] text-brand"><use href="#i-tank"/></svg>الخزانات والمسابح</span><svg class="ico text-[15px] text-ink2/50"><use href="#i-arrow"/></svg></a></li>
        <li><a href="/#svc-stone" class="flex items-center justify-between gap-3 rounded-xl border border-line bg-white p-3.5 text-[13px] font-600 transition hover:border-brand hover:text-brand"><span class="flex items-center gap-2.5"><svg class="ico text-[17px] text-brand"><use href="#i-marble"/></svg>جلي الرخام والواجهات</span><svg class="ico text-[15px] text-ink2/50"><use href="#i-arrow"/></svg></a></li>
        <li><a href="/#svc-office" class="flex items-center justify-between gap-3 rounded-xl border border-line bg-white p-3.5 text-[13px] font-600 transition hover:border-brand hover:text-brand"><span class="flex items-center gap-2.5"><svg class="ico text-[17px] text-brand"><use href="#i-office"/></svg>عقود المكاتب والشركات</span><svg class="ico text-[15px] text-ink2/50"><use href="#i-arrow"/></svg></a></li>
      </ul>
    </div>
    <div>
      <p class="eyebrow">قبل الحجز</p>
      <h2 class="h2 mt-2">ثلاثة أسئلة تحدد كل شيء</h2>
      <p class="sub">نجيب هذه الأسئلة الثلاثة في أول رسالة، ويصلك عرض مكتوب بعدها.</p>
      <div class="mt-5 space-y-3">
        <div class="rounded-xl border border-line bg-sand p-4"><p class="text-[13px] font-700">1. في أي حي و أي نوع عقار؟</p><p class="mt-1 text-[12px] leading-6 text-ink2">الحي يحدد الفريق والموعد، ونوع العقار يحدد حجم الفريق والمعدات.</p></div>
        <div class="rounded-xl border border-line bg-sand p-4"><p class="text-[13px] font-700">2. ما حالة المكان الآن؟</p><p class="mt-1 text-[12px] leading-6 text-ink2">مسكون ويُنظَّف دورياً، متروك، خارج من ترميم، أو جديد لم يُسكن بعد.</p></div>
        <div class="rounded-xl border border-line bg-sand p-4"><p class="text-[13px] font-700">3. هل هناك خدمات إضافية؟</p><p class="mt-1 text-[12px] leading-6 text-ink2">كنب ومجالس وسجاد، خزانات، مسبح، رخام، واجهات. تُضاف للعرض بسعر مستقل.</p></div>
      </div>
    </div>
  </div>
</section>
"""

FAQS = [
 ("هل تخدمون جميع أحياء الرياض؟",
  "نغطي أحياء الرياض الشمالية والشرقية والغربية والجنوبية والوسطى، وأكثر من 25 حياً بشكل منتظم. أرسل اسم الحي ونؤكد التغطية والموعد المتاح قبل الحجز."),
 ("كيف أعرف أي فريق سيصل إلى حيّي؟",
  "كل منطقة لها فريقها. الفريق الذي يخدم حيّك هو نفسه في كل زيارة، وهذا ما يجعل الزيارات التالية أسرع وأدق من الأولى."),
 ("هل تختلف الأسعار من حي إلى حي؟",
  "السعر يعتمد على المساحة وحالة المكان ونوع الخدمة والخدمات الإضافية، وليس على اسم الحي. البعد قد يؤثر على الموعد المتاح أكثر من السعر."),
 ("هل يمكن الحجز في نفس اليوم؟",
  "حسب جدول الفرق في منطقتك. المواعيد الصباحية الباكرة والمسائية هي الأكثر طلباً، والحجز قبل يوم يضمن لك الموعد الذي تريده."),
 ("هل تعملون في الأحياء الجديدة التي لم يُسكن فيها بعد؟",
  "نعم، وهذا من أكثر الطلبات. تنظيف ما بعد التسليم يحتاج أدوات كشط آمنة ومواد مخصصة لكل سطح، خصوصاً البلاط والزجاج وآثار الدهان."),
 ("هل يمكن طلب خدمة واحدة فقط مثل الكنب أو الخزانات؟",
  "نعم، كل خدمة تُطلب وحدها بسعرها. لا يشترط حجز تنظيف المنزل كاملاً لتطلب غسيل الكنب أو تنظيف الخزان أو المسبح."),
]
