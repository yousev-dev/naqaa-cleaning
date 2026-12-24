# -*- coding: utf-8 -*-
import os, re, json, sys
sys.path.insert(0, '/workspace/naqaa-site/pg')
import common as c

R = '/workspace/naqaa-site'
DOM = 'https://example.com'
WA = 'https://wa.me/9665XXXXXXXX'
TEL = 'tel:+9665XXXXXXXX'

def url(slug):
    return DOM + '/' + slug.strip('/') + '/' if slug.strip('/') else DOM + '/'

def up(slug):
    n = len([p for p in slug.strip('/').split('/') if p])
    return '../' * n

# ---------------- image allocator ----------------
import img as IM
_used = set()

def take(bucket, n=1):
    pool = IM.BUCKETS[bucket]
    out = []
    for f in pool:
        if f not in _used and f not in out:
            _used.add(f); out.append(f)
            if len(out) == n:
                return out
    for f in pool + IM.ALL:
        if f not in out:
            out.append(f)
            if len(out) == n:
                return out
    while len(out) < n:
        out.append(pool[0])
    return out

def photo(slug, f, alt, caption=None, h='h-[300px] sm:h-[400px]', eager=False):
    cap = ('<figcaption class="px-4 py-3 text-[11px] leading-5 text-ink2">%s</figcaption>' % caption) if caption else ''
    return ('<figure class="overflow-hidden rounded-2xl border border-line bg-white shadow-card">'
            '<img src="%sassets/photos/x/%s" alt="%s" class="%s w-full object-cover" loading="%s">%s</figure>'
            % (up(slug), f, alt, h, 'eager' if eager else 'lazy', cap))

# ---------------- section renderers ----------------
def sec(inner, bg='', sid=''):
    cls = 'sec' + (' ' + bg if bg else '')
    idattr = (' id="%s"' % sid) if sid else ''
    return '<section%s class="%s">%s</section>' % (idattr, cls, inner)

def head(eyebrow, h2, sub=None, wide=False):
    w = 'max-w-[680px]' if not wide else ''
    s = '<div class="%s">' % w if w else '<div>'
    out = s + ('<p class="eyebrow">%s</p>' % eyebrow if eyebrow else '') + '<h2 class="h2 mt-2">%s</h2>' % h2
    if sub:
        out += '<p class="sub">%s</p>' % sub
    return out + '</div>'

def ul(items, cols='sm:grid-cols-2'):
    li = ''.join('<li class="flex gap-2 rounded-lg border border-line bg-white p-2.5 text-[12px] leading-6 text-ink2"><svg class="ico mt-0.5 shrink-0 text-[15px] text-brand"><use href="#i-plus"/></svg><span>%s</span></li>' % i for i in items)
    return '<ul class="mt-4 grid gap-2 %s">%s</ul>' % (cols, li)

def plain_ul(items, cls='mt-4 space-y-2.5 text-[13px] leading-7 text-ink2'):
    return '<ul class="%s">%s</ul>' % (cls, ''.join('<li class="flex gap-2.5"><span class="ico-tick mt-1"><svg class="ico"><use href="#i-plus"/></svg></span><span>%s</span></li>' % i for i in items))

def paras(ps, cls='mt-3 text-[13px] leading-7 text-ink2'):
    return ''.join('<p class="%s">%s</p>' % (cls, p) for p in ps)

def cards(items, cols='sm:grid-cols-2 lg:grid-cols-3', icons=None):
    out = []
    for i, it in enumerate(items):
        t, b = it[0], it[1]
        ic = it[2] if len(it) > 2 else 'i-drop'
        out.append('<div class="card p-4"><div class="flex items-center gap-2.5"><span class="ico-badge"><svg class="ico"><use href="#%s"/></svg></span><h3 class="text-[14px] font-700">%s</h3></div><p class="mt-2 text-[12px] leading-6 text-ink2">%s</p></div>' % (ic, t, b))
    return '<div class="mt-6 grid gap-3 %s">%s</div>' % (cols, ''.join(out))

def steps(items, cols='sm:grid-cols-2 lg:grid-cols-4'):
    out = []
    for i, (t, b) in enumerate(items):
        out.append('<div class="tile p-4"><span class="text-[18px] font-800 leading-none text-amber">%02d</span><h3 class="mt-2 text-[14px] font-700">%s</h3><p class="mt-1 text-[12px] leading-6 text-ink2">%s</p></div>' % (i + 1, t, b))
    return '<div class="mt-6 grid gap-3 %s">%s</div>' % (cols, ''.join(out))

def table(headers, rows, caption=None, note=None):
    th = ''.join('<th class="p-3 font-600">%s</th>' % h for h in headers)
    tr = ''.join('<tr>%s</tr>' % ''.join('<td class="p-3%s">%s</td>' % (' font-700' if j == len(r) - 1 else (' text-ink2' if j == 1 else ''), cell) for j, cell in enumerate(r)) for r in rows)
    cap = ('<p class="border-b border-line bg-brandlight px-4 py-3 text-[12.5px] font-700 text-brand">%s</p>' % caption) if caption else ''
    nt = ('<p class="border-t border-line px-4 py-3 text-[11px] leading-5 text-ink2">%s</p>' % note) if note else ''
    return ('<div class="overflow-hidden rounded-2xl border border-line bg-white">%s'
            '<table class="w-full text-right text-[12.5px]"><thead class="text-[11.5px] text-ink2"><tr>%s</tr></thead>'
            '<tbody class="divide-y divide-line">%s</tbody></table>%s</div>' % (cap, th, tr, nt))

def linkcards(items):
    li = ''.join('<li><a href="%s" class="flex items-center justify-between gap-3 rounded-xl border border-line bg-white p-3.5 text-[13px] font-600 transition hover:border-brand hover:text-brand"><span class="flex items-center gap-2.5"><svg class="ico text-[17px] text-brand"><use href="#%s"/></svg>%s</span><svg class="ico text-[15px] text-ink2/50"><use href="#i-arrow"/></svg></a></li>' % (u, ic, t) for t, u, ic in items)
    return '<ul class="mt-4 space-y-2.5">%s</ul>' % li

def faq_section(faqs, eyebrow='الأسئلة الشائعة', h2='أسئلة يطرحها العملاء قبل الحجز', sub='لو سؤالك مش موجود، اسألنا على واتساب ونجاوبك قبل الحجز.', sid='faq'):
    items = []
    for i, (q, a) in enumerate(faqs):
        op = ' open' if i == 0 else ''
        items.append('<details class="group py-4"%s><summary class="flex cursor-pointer items-center justify-between gap-4 text-[14px] font-700">%s<span class="flex h-7 w-7 shrink-0 items-center justify-center rounded-md bg-brandlight text-brand transition group-open:rotate-45"><svg class="ico text-[14px]"><use href="#i-plus"/></svg></span></summary><p class="mt-2.5 text-[13px] leading-7 text-ink2">%s</p></details>' % (op, q, a))
    return ('<section id="%s" class="sec bg-sand"><div class="wrap grid gap-9 lg:grid-cols-[0.8fr_1.2fr] lg:gap-14">'
            '<div class="lg:sticky lg:top-24 lg:self-start"><p class="eyebrow">%s</p><h2 class="h2 mt-2">%s</h2><p class="sub">%s</p>'
            '<a href="%s" class="btn-wa btn-sm mt-5"><svg class="ico text-[16px]"><use href="#i-wa"/></svg>اسأل على واتساب</a></div>'
            '<div class="divide-y divide-line border-y border-line">%s</div></div></section>' % (sid, eyebrow, h2, sub, WA, ''.join(items)))

def cta_block(title, text, primary=('#request', 'اطلب عرض سعر')):
    return ('<section class="sec"><div class="wrap"><div class="rounded-2xl bg-branddeep p-6 text-white sm:p-8">'
            '<div class="flex flex-wrap items-center justify-between gap-5"><div class="max-w-[560px]"><h2 class="text-[22px] font-700 leading-snug">%s</h2><p class="mt-2 text-[13px] leading-7 text-white/75">%s</p></div>'
            '<div class="flex flex-wrap gap-2.5"><a href="%s" class="btn">%s</a><a href="%s" class="btn-out"><svg class="ico text-[17px]"><use href="#i-wa"/></svg>واتساب</a></div></div></div></div></section>'
            % (title, text, primary[0], primary[1], WA))

# ---------------- page ----------------
def hero(eyebrow, h1, lead, chips=None, img=None, ctas=True, facts=None):
    ch = ''.join('<li class="badge"><svg class="ico text-[13px]"><use href="#%s"/></svg>%s</li>' % (ic, t) for t, ic in (chips or []))
    btns = ('<div class="mt-6 flex flex-wrap gap-2.5"><a href="#request" class="btn">اطلب عرض سعر</a>'
            '<a href="%s" class="btn-wa"><svg class="ico text-[18px]"><use href="#i-wa"/></svg>أرسل صورة المكان</a>'
            '<a href="%s" class="btn-quiet"><svg class="ico text-[16px] text-brand"><use href="#i-phone"/></svg><span dir="ltr">+966 5X XXX XXXX</span></a></div>' % (WA, TEL)) if ctas else ''
    fa = ''
    if facts:
        fa = '<dl class="mt-7 grid grid-cols-2 gap-x-4 gap-y-3 border-t border-line pt-5 text-[12px] sm:grid-cols-4">%s</dl>' % ''.join('<div><dt class="text-[10.5px] text-ink2">%s</dt><dd class="mt-0.5 font-700">%s</dd></div>' % (k, v) for k, v in facts)
    right = ('<div class="lg:col-span-1">%s</div>' % img) if img else ''
    grid = 'lg:grid-cols-[1.1fr_0.9fr]' if img else 'lg:grid-cols-1'
    return ('<section class="relative overflow-hidden bg-[#eef4f9]"><div class="wrap grid gap-7 py-9 %s lg:items-center lg:gap-12 lg:py-12">'
            '<div><p class="eyebrow">%s</p><h1 class="h1 mt-2">%s</h1><p class="sub">%s</p>'
            '<ul class="mt-5 flex flex-wrap gap-2 text-[12px]">%s</ul>%s%s</div>%s</div></section>'
            % (grid, eyebrow, h1, lead, ch, btns, fa, right))

def crumb(items):
    parts = []
    for i, (label, u) in enumerate(items):
        parts.append(('<a href="%s" class="transition hover:text-brand">%s</a>' % (u, label)) if u else ('<span class="font-600 text-ink">%s</span>' % label))
        if i < len(items) - 1:
            parts.append('<span class="text-ink2/40">/</span>')
    return '<div class="border-b border-line bg-white"><div class="wrap flex flex-wrap items-center gap-2 py-3 text-[12px] text-ink2">%s</div></div>' % ''.join(parts)

def ld_json(faqs, canonical, name, kind=None, crumbs=None, desc=None, published=None):
    blocks = []
    if crumbs:
        blocks.append({"@context": "https://schema.org", "@type": "BreadcrumbList",
                       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                           for i, (n, u) in enumerate(crumbs)]})
    if kind == 'Service':
        blocks.append({"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": name,
                       "description": desc, "areaServed": {"@type": "City", "name": "الرياض"},
                       "provider": {"@type": "HomeAndConstructionBusiness", "name": "نقاء لخدمات النظافة",
                                    "telephone": "+9665XXXXXXXX", "url": DOM + "/"},
                       "url": canonical})
    if kind == 'Article':
        blocks.append({"@context": "https://schema.org", "@type": "BlogPosting", "headline": name,
                       "description": desc, "datePublished": published or "2026-12-24",
                       "dateModified": published or "2026-12-24", "inLanguage": "ar",
                       "author": {"@type": "Organization", "name": "نقاء لخدمات النظافة"},
                       "publisher": {"@type": "Organization", "name": "نقاء لخدمات النظافة"},
                       "mainEntityOfPage": canonical})
    if faqs:
        blocks.append({"@context": "https://schema.org", "@type": "FAQPage",
                       "mainEntity": [{"@type": "Question", "name": q,
                                       "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    return '\n'.join('<script type="application/ld+json">%s</script>' % json.dumps(b, ensure_ascii=False) for b in blocks)

def write(slug, title, desc, body, faqs, ldjson, body_class='pb-16 lg:pb-0'):
    path = os.path.join(R, slug.strip('/'), 'index.html') if slug.strip('/') else os.path.join(R, 'index.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    html = ('<!doctype html>\n<html lang="ar" dir="rtl">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n'
            '<link rel="canonical" href="%s">\n'
            '<meta property="og:type" content="article">\n<meta property="og:locale" content="ar_SA">\n'
            '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n'
            '<meta property="og:url" content="%s">\n'
            '<link rel="preload" href="%sassets/fonts/tajawal-arabic-700.woff2" as="font" type="font/woff2" crossorigin>\n'
            '<link rel="preload" href="%sassets/fonts/tajawal-arabic-400.woff2" as="font" type="font/woff2" crossorigin>\n'
            '<link rel="stylesheet" href="%sassets/css/tailwind.css">\n%s\n</head>\n<body class="%s">\n\n'
            '%s\n\n%s\n\n%s\n\n%s\n\n%s\n\n%s\n\n%s\n</body>\n</html>\n'
            % (title, desc, url(slug), title, desc, url(slug), up(slug), up(slug), up(slug), ldjson, body_class,
               c.SPRITE, c.abs_links(c.SHELL), body, c.abs_links(c.REQ), c.abs_links(c.FOOT), c.abs_links(c.FLOAT), c.SCRIPT))
    open(path, 'w', encoding='utf-8').write(html)
    return path

def words(path):
    t = open(path, encoding='utf-8').read()
    b = t.split('<body', 1)[1]
    b = re.sub(r'<script.*?</script>', ' ', b, flags=re.S)
    b = re.sub(r'<[^>]+>', ' ', b)
    return len(re.sub(r'\s+', ' ', b).split())
