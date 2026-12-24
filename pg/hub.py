# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, '/workspace/naqaa-site/pg')
import kit as S
import registry as R

R_DIR = '/workspace/naqaa-site/districts'

def built(slug):
    return os.path.exists(os.path.join(R_DIR, slug, 'index.html'))

def build_hub():
    slug = 'districts/'
    rows = []
    for reg in R.REGIONS:
        items = [(s, n) for s, n, r in R.DISTRICTS if r == reg]
        chips = []
        for s, n in items:
            if built(s):
                chips.append('<a href="/districts/%s/" class="chip font-600 text-brand">%s</a>' % (s, n))
            else:
                chips.append('<span class="chip opacity-60">%s</span>' % n)
        rows.append('<div class="card p-5"><div class="flex items-center justify-between gap-2"><h3 class="h3">%s</h3><span class="rounded-md bg-brandlight px-1.5 py-0.5 text-[10px] font-700 text-brand">%d أحياء</span></div><div class="mt-3 flex flex-wrap gap-1.5">%s</div></div>' % (reg, len(items), ''.join(chips)))
    body = S.crumb([('الرئيسية', '/'), ('أحياء الرياض', None)])
    body += S.hero('دليل الأحياء', 'أحياء الرياض التي نخدمها',
        'الرياض ليست حياً واحداً، ونوع العقار يختلف من منطقة إلى أخرى: فلل بمسابح في الشمال، شقق جديدة في الأحياء السكنية الحديثة، مكاتب على المحاور التجارية، وفلل قديمة تحتاج تنظيفاً أعمق في الجنوب. لكل حي صفحة تشرح ما يُطلب فيه وكيف يُحسب السعر.',
        chips=[('24 حياً', 'i-pin'), ('فريق لكل منطقة', 'i-users'), ('مواعيد صباحية ومسائية', 'i-clock'), ('سعر مكتوب', 'i-receipt')],
        ctas=True)
    body += S.sec('<div class="wrap">%s<div class="mt-6 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">%s</div></div>' % (
        S.head('الأحياء', 'اختر حيّك', 'كل حي له صفحة مكتوبة على طبيعة عقاره لا على إحصاءات سكانه.'), ''.join(rows)))
    body += S.sec('<div class="wrap">%s<div class="mt-6">%s</div></div>' % (
        S.head('التغطية', 'خريطة المناطق الخمس', 'الشمال أكثر ما نعمل فيه، ثم الوسط والشرق. الجنوب والغرب يكثر فيهما طلب التنظيف العميق بعد سنوات من السكن.'),
        c_map()), bg='bg-sand')
    body += S.sec('<div class="wrap grid gap-6 lg:grid-cols-[1fr_1fr] lg:gap-10"><div>%s%s</div><div>%s%s</div></div>' % (
        S.head('الخدمات', 'نفس الخدمات في كل حي', 'الخدمة لا تتغير من حي لحي، لكن طريقة تنفيذها تتغير.'),
        S.linkcards([('تنظيف المنازل والفلل', '/services/home-cleaning/', 'i-villa'), ('غسيل الكنب والمجالس والسجاد', '/services/sofa-carpet-cleaning/', 'i-sofa'), ('الخزانات والمسابح', '/services/water-tanks-pools/', 'i-tank'), ('جلي الرخام والواجهات', '/services/marble-facade-cleaning/', 'i-marble'), ('عقود المكاتب والشركات', '/services/office-cleaning/', 'i-office')]),
        S.head('قبل الحجز', 'ثلاثة أسئلة تحدد كل شيء', ''),
        S.plain_ul(['في أي حي وأي نوع عقار؟', 'ما حالة المكان الآن؟', 'هل هناك خدمات إضافية مثل كنب أو مسبح أو خزان؟'])))
    body += S.cta_block('تأكد من تغطية حيّك', 'أرسل اسم الحي ونوع المكان، ونؤكد التغطية والموعد المتاح.')
    faqs = [
        ('هل تخدمون جميع أحياء الرياض؟', 'نغطي أكثر من 25 حياً في شمال الرياض وشرقها وغربها وجنوبها ووسطها، ولكل منطقة فريق يعمل فيها بانتظام.'),
        ('كيف أعرف أي فريق سيصل إلى حيّي؟', 'كل منطقة لها فريقها، والفريق نفسه يخدم حيّك في كل زيارة، وهذا ما يجعل الزيارات التالية أسرع.'),
        ('هل تختلف الأسعار من حي إلى حي؟', 'السعر يعتمد على المساحة وحالة المكان ونوع الخدمة، وليس على اسم الحي. البعد قد يؤثر على الموعد أكثر من السعر.'),
        ('هل يمكن الحجز في نفس اليوم؟', 'حسب جدول الفرق في منطقتك. المواعيد الصباحية الباكرة والمسائية هي الأكثر طلباً، والحجز قبل يوم يضمن الموعد.'),
        ('هل تعملون في الأحياء الجديدة؟', 'نعم، وتنظيف ما بعد التسليم من أكثر الطلبات فيها لأنه يحتاج أدوات ومواد مختلفة.'),
        ('هل يمكن طلب خدمة واحدة فقط مثل الكنب أو الخزانات؟', 'نعم، كل خدمة تُطلب وحدها بسعرها دون حجز تنظيف المنزل كاملاً.'),
    ]
    S.write(slug, 'أحياء الرياض التي نخدمها | دليل الأحياء',
            'دليل أحياء الرياض لخدمات التنظيف: 24 حياً في خمس مناطق، ولكل حي صفحة تشرح ما يُطلب فيه وأسعاره ومواعيده.',
            body, faqs, S.ld_json(faqs, S.url(slug), 'أحياء الرياض', crumbs=[('الرئيسية', S.DOM + '/'), ('أحياء الرياض', S.url(slug))]))

def c_map():
    import common as c
    return c.MAP
