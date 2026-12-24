# -*- coding: utf-8 -*-
import sys, os, re
sys.path.insert(0, '/workspace/naqaa-site/pg')
import kit as S
import b_home, b_home2, b_home3, b_sofa, b_sofa2, b_sofa3, b_tanks, b_tanks2, b_marble, b_marble2, b_mix, b_office, b_office2

MODS = [b_home, b_home2, b_home3, b_sofa, b_sofa2, b_sofa3, b_tanks, b_tanks2, b_marble, b_marble2, b_mix, b_office, b_office2]
ARTS = [A for m in MODS for A in getattr(m, 'ALL', [])]
BY = {}
for A in ARTS:
    BY.setdefault(A['service'], []).append(A)

R = '/workspace/naqaa-site'
MARK = '<!-- articles-block -->'

def block(svc):
    arts = BY.get(svc, [])
    if not arts:
        return ''
    cards = ''.join('<li><a href="/blog/%s/" class="flex items-start gap-3 rounded-xl border border-line bg-white p-3.5 transition hover:border-brand"><span class="mt-0.5 flex h-7 w-7 shrink-0 items-center justify-center rounded-lg bg-brandlight text-[12px] font-700 text-brand">%02d</span><span class="text-[13px] font-600 leading-6">%s</span></a></li>' % (A['slug'], i + 1, A['h1']) for i, A in enumerate(arts))
    return (MARK + S.sec('<div class="wrap grid gap-8 lg:grid-cols-[0.85fr_1.15fr] lg:items-start lg:gap-12"><div>%s%s</div><div><ul class="grid gap-2.5 sm:grid-cols-2">%s</ul>'
            '<a href="/blog/" class="btn-quiet btn-sm mt-4">كل المقالات</a></div></div>' % (
        S.head('مقالات', 'مقالات مرتبطة بهذه الخدمة', 'خمسة مقالات تشرح تفاصيل هذه الخدمة: الوقت، الطرق، البقع، الأسعار، وما يُنسى عادة.'),
        '<p class="mt-3 text-[12.5px] leading-7 text-ink2">كل مقال مرتبط ببقية المقالات وبصفحة الخدمة، حتى تجد الطريق من السؤال إلى التنفيذ.</p>', cards)))

for svc in BY:
    p = os.path.join(R, 'services', svc, 'index.html')
    if not os.path.exists(p):
        continue
    s = open(p, encoding='utf-8').read()
    if MARK in s:
        s = re.sub(re.escape(MARK) + r'.*?(?=<section id="faq")', '', s, flags=re.S)
    i = s.index('<section id="faq"')
    s = s[:i] + block(svc) + s[i:]
    open(p, 'w', encoding='utf-8').write(s)
    print('linked', svc, len(BY[svc]))
