# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '/workspace/naqaa-site/pg')
import kit as S

SERVICES_LINKS = [
    ('تنظيف المنازل والفلل', '/services/home-cleaning/', 'i-villa'),
    ('غسيل الكنب والمجالس والسجاد', '/services/sofa-carpet-cleaning/', 'i-sofa'),
    ('الخزانات والمسابح', '/services/water-tanks-pools/', 'i-tank'),
    ('جلي الرخام والواجهات', '/services/marble-facade-cleaning/', 'i-marble'),
    ('عقود المكاتب والشركات', '/services/office-cleaning/', 'i-office'),
]

def render(D, photo2=None):
    slug = 'districts/%s/' % D['slug']
    i1 = S.take('villa', 1)[0]
    i2 = photo2 or S.take('interior', 1)[0]
    body = S.crumb([('الرئيسية', '/'), ('أحياء الرياض', '/districts/'), (D['name'], None)])
    body += S.hero('دليل الحي · ' + D['region'], D['kw'], D['lead'],
        chips=[('فريق ' + D['region'], 'i-pin'), (D['ptype'], 'i-villa'), ('مواعيد صباحية ومسائية', 'i-clock'), ('سعر مكتوب', 'i-receipt')],
        img=S.photo(slug, i1, D['img_alt'], D['img_cap'], eager=True),
        facts=[('نوع العقار', D['ptype']), ('المدة', D['dur']), ('المواعيد', 'يومياً 8 ص – 11 م'), ('التغطية', D['region'])])
    secs = D['sections']
    for k, sec in enumerate(secs):
        eyebrow, h2, paras, items = sec[0], sec[1], sec[2], (sec[3] if len(sec) > 3 else None)
        plist = S.ul(items) if items else ''
        if k == 1:
            body += S.sec('<div class="wrap grid gap-8 lg:grid-cols-[1fr_1fr] lg:items-center lg:gap-12"><div>%s%s%s</div>%s</div>'
                          % (S.head(eyebrow, h2), S.paras(paras), plist, S.photo(slug, i2, D['img2_alt'], D['img2_cap'])))
        elif k == 3:
            body += S.sec('<div class="wrap">%s%s%s</div>' % (S.head(eyebrow, h2), S.paras(paras), plist), bg='bg-sand')
        else:
            body += S.sec('<div class="wrap">%s%s%s</div>' % (S.head(eyebrow, h2), S.paras(paras), plist))
    body += S.sec('<div class="wrap grid gap-8 lg:grid-cols-[1fr_1fr] lg:items-start lg:gap-12"><div>%s%s%s</div><div>%s</div></div>' % (
        S.head('السعر', 'أسعار تنظيف المنازل في حي ' + D['name'], D['price_lead']),
        S.paras([D['price_para']]),
        '',
        S.table(['نوع المكان', 'المدة', 'يبدأ من'], D['price_rows'], caption='أمثلة سعرية في ' + D['name'],
                note='الأرقام أمثلة توضيحية على طريقة التسعير وتُستبدل بأسعار محدثة عند تأكيد العرض.')))
    body += S.sec('<div class="wrap">%s%s</div>' % (
        S.head('الحجز', 'كيف تحجز في ' + D['name'], 'أربع خطوات، ونفس الفريق في كل زيارة.'),
        S.steps([('أرسل التفاصيل', 'الحي ونوع المكان وعدد الغرف وصوراً سريعة.'), ('عرض مكتوب', 'النطاق والمدة والسعر قبل البدء.'),
                 ('تنفيذ', 'الفريق يصل في الموعد بالمواد والمعدات.'), ('مراجعة', 'نراجع الملاحظات معك قبل المغادرة.')])))
    body += S.sec('<div class="wrap grid gap-6 lg:grid-cols-[1fr_1fr] lg:gap-10"><div>%s%s</div><div>%s%s</div></div>' % (
        S.head('أحياء مجاورة', 'نخدم هذه الأحياء بنفس الفريق', ''),
        S.linkcards(D['nearby']),
        S.head('الخدمات', 'ما يُطلب في ' + D['name'], ''),
        S.linkcards(SERVICES_LINKS)))
    body += S.cta_block('اطلب عرض سعر في حي ' + D['name'], 'أرسل نوع المكان وصوراً سريعة، ويصلك عرض مكتوب وموعد متاح.')
    faqs = D['faqs']
    S.write(slug, D['title'], D['desc'], body, faqs,
            S.ld_json(faqs, S.url(slug), D['kw'], kind=None,
                      crumbs=[('الرئيسية', S.DOM + '/'), ('أحياء الرياض', S.DOM + '/districts/'), (D['name'], S.url(slug))]))
