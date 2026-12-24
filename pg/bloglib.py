# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, '/workspace/naqaa-site/pg')
import kit as S

BUCKET = {
 'home-cleaning': 'cleaner', 'sofa-carpet-cleaning': 'sofa', 'water-tanks-pools': 'pool',
 'marble-facade-cleaning': 'glass', 'office-cleaning': 'office',
}
SVC_NAME = {
 'home-cleaning': 'تنظيف المنازل والفلل', 'sofa-carpet-cleaning': 'غسيل الكنب والمجالس والسجاد',
 'water-tanks-pools': 'تنظيف الخزانات والمسابح', 'marble-facade-cleaning': 'جلي الرخام والواجهات',
 'office-cleaning': 'تنظيف المكاتب والشركات',
}

def render(A):
    slug = 'blog/%s/' % A['slug']
    svc = A['service']
    body = S.crumb([('الرئيسية', '/'), ('المدونة', '/blog/'), (A['short'], None)])
    i1, i2 = S.take(BUCKET[svc], 2)
    body += ('<section class="relative overflow-hidden bg-[#eef4f9]"><div class="wrap grid gap-7 py-9 lg:grid-cols-[1.1fr_0.9fr] lg:items-center lg:gap-12 lg:py-12">'
             '<div><p class="eyebrow">مقالات %s</p><h1 class="h1 mt-2">%s</h1><p class="sub">%s</p>'
             '<p class="mt-4 text-[11.5px] text-ink2">دقيقة القراءة: %s · نقاء لخدمات النظافة · الرياض</p>'
             '<div class="mt-5 flex flex-wrap gap-2.5"><a href="#request" class="btn">اطلب عرض سعر</a>'
             '<a href="/services/%s/" class="btn-quiet">صفحة الخدمة</a></div></div>%s</div></section>'
             % (SVC_NAME[svc], A['h1'], A['lead'], A.get('read', '6'), svc,
                S.photo(slug, i1, A['img_alt'], A['img_cap'], h='h-[260px] sm:h-[340px]', eager=True)))
    for k, sec in enumerate(A['sections']):
        h2, paras = sec[0], sec[1]
        items = sec[2] if len(sec) > 2 else None
        block = '<div class="wrap">%s%s%s</div>' % ('<h2 class="h2 mt-2">%s</h2>' % h2, S.paras(paras, cls='mt-3 text-[13.5px] leading-8 text-ink2'), (S.plain_ul(items, cls='mt-4 space-y-2 text-[13px] leading-7 text-ink2') if items else ''))
        body += S.sec(block, bg=('bg-sand' if k % 2 == 1 else ''))
    body += S.sec('<div class="wrap grid gap-8 lg:grid-cols-[1fr_1fr] lg:items-center lg:gap-12"><div>%s%s</div>%s</div>' % (
        '<h2 class="h2 mt-2">%s</h2>' % A['mid_h2'], S.paras(A['mid_paras'], cls='mt-3 text-[13.5px] leading-8 text-ink2'),
        S.photo(slug, i2, A['img2_alt'], A['img2_cap'])))
    try:
        import extras
        ex = extras.EXTRAS.get(A['slug'])
    except Exception:
        ex = None
    if ex:
        body += S.sec('<div class="wrap">%s%s%s</div>' % ('<h2 class="h2 mt-2">%s</h2>' % ex[0], S.paras(ex[1], cls='mt-3 text-[13.5px] leading-8 text-ink2'), S.plain_ul(ex[2], cls='mt-4 space-y-2 text-[13px] leading-7 text-ink2')), bg='bg-sand')
    try:
        import extras2
        e2 = extras2.E2.get(A['slug'])
    except Exception:
        e2 = None
    if e2:
        body += S.sec('<div class="wrap">%s%s</div>' % ('<h2 class="h2 mt-2">%s</h2>' % e2[0], S.paras(e2[1], cls='mt-3 text-[13.5px] leading-8 text-ink2')))
    body += S.faq_section(A['faqs'], 'أسئلة هذا المقال', 'أسئلة تُسأل مع هذا الموضوع', 'لو سؤالك خارج الموضوع، اسألنا على واتساب.')
    rel = [(t, '/blog/%s/' % s, 'i-plus') for s, t in A['related']]
    rel.append((SVC_NAME[svc], '/services/%s/' % svc, 'i-villa'))
    body += S.sec('<div class="wrap grid gap-6 lg:grid-cols-[1fr_1fr] lg:gap-10"><div>%s%s</div><div>%s%s</div></div>' % (
        S.head('اقرأ أيضاً', 'مقالات مرتبطة بهذا الموضوع', ''),
        S.linkcards(rel),
        S.head('الخدمة', 'تحتاج تنفيذ الخدمة نفسها؟', ''),
        S.plain_ul(['معاينة قبل البدء وعرض مكتوب', 'فريق ثابت ومواد ومعدات ضمن السعر', 'مواعيد صباحية ومسائية في كل أحياء الرياض', 'فاتورة ضريبية عند الطلب'])))
    body += S.cta_block(A['cta'] or 'احجز الخدمة في الرياض', 'أرسل نوع المكان وصوراً سريعة، ويصلك عرض مكتوب وموعد متاح.')
    faqs = A['faqs']
    S.write(slug, A['title'], A['desc'], body, faqs,
            S.ld_json(faqs, S.url(slug), A['h1'], kind='Article',
                      crumbs=[('الرئيسية', S.DOM + '/'), ('المدونة', S.DOM + '/blog/'), (A['short'], S.url(slug))],
                      desc=A['desc'], published=A.get('date', '2026-12-24')))

def build_index(all_articles):
    slug = 'blog/'
    groups = {}
    for A in all_articles:
        groups.setdefault(A['service'], []).append(A)
    cards = []
    for svc in ['home-cleaning', 'sofa-carpet-cleaning', 'water-tanks-pools', 'marble-facade-cleaning', 'office-cleaning']:
        arts = groups.get(svc, [])
        if not arts:
            continue
        rows = ''.join('<li><a href="/blog/%s/" class="flex items-start gap-3 rounded-xl border border-line bg-white p-3.5 transition hover:border-brand"><span class="mt-0.5 flex h-7 w-7 shrink-0 items-center justify-center rounded-lg bg-brandlight text-[12px] font-700 text-brand">%02d</span><span class="text-[13px] font-600 leading-6">%s</span></a></li>' % (A['slug'], i + 1, A['h1']) for i, A in enumerate(arts))
        cards.append('<div class="card p-5"><div class="flex items-center justify-between gap-2"><h2 class="text-[15px] font-700">%s</h2><a href="/services/%s/" class="text-[11.5px] font-600 text-brand">صفحة الخدمة</a></div><ul class="mt-3 space-y-2">%s</ul></div>' % (SVC_NAME[svc], svc, rows))
    body = S.crumb([('الرئيسية', '/'), ('المدونة', None)])
    body += S.hero('المدونة', 'مقالات عن التنظيف في الرياض',
        'مقالات مكتوبة على أسئلة تُسأل فعلاً قبل الحجز: كم يستغرق التنظيف، كيف تُزال بقعة، كم مرة يُنظف الخزان، وأي خدمة تناسب مكانك. كل مقال مرتبط بصفحة الخدمة التي ينتمي إليها.',
        chips=[('%d مقالاً' % len(all_articles), 'i-plus'), ('5 خدمات', 'i-home'), ('نصائح عملية', 'i-shield'), ('بدون حشو', 'i-clock')])
    body += S.sec('<div class="wrap">%s<div class="mt-6 grid gap-4 lg:grid-cols-2">%s</div></div>' % (
        S.head('الأقسام', 'مقالات حسب الخدمة', 'كل خدمة لها خمسة مقالات تخدمها، وكل مقال مرتبط بإخوته وبصفحة الخدمة.'), ''.join(cards)))
    body += S.cta_block('لم تجد ما تحتاجه؟', 'أرسل سؤالك على واتساب أو اطلب عرض سعر مباشرة.')
    faqs = [('هل المقالات مرتبطة بصفحات الخدمات؟', 'نعم، كل مقال مرتبط بصفحة الخدمة التي يخدمها وبقية مقالات الخدمة نفسها، حتى تجد الطريق من السؤال إلى التنفيذ.'),
            ('هل يمكن الاعتماد على المقال لتنظيف المكان بنفسي؟', 'نعم في كثير من الحالات، والمقالات مكتوبة لتكون عملية. الحالات التي تحتاج معدات أو مواد خاصة مذكورة صريحة.'),
            ('كم مرة تُنشر مقالات جديدة؟', 'تُضاف مقالات جديدة حسب أسئلة العملاء المتكررة، وتُحدّث المقالات القديمة عند تغيّر الأسعار أو الطرق.')]
    S.write(slug, 'مقالات التنظيف في الرياض | مدونة نقاء',
            'مقالات عن تنظيف المنازل والكنب والخزانات والمسابح والرخام والمكاتب في الرياض: إجابات عملية على أسئلة تُسأل قبل الحجز.',
            body, faqs, S.ld_json(faqs, S.url(slug), 'مدونة نقاء', crumbs=[('الرئيسية', S.DOM + '/'), ('المدونة', S.url(slug))]))
