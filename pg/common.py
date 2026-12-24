import re, json, os
R = '/workspace/naqaa-site'
def rd(p):
    return open(os.path.join(R, p), encoding='utf-8').read()

HEAD = rd('parts/00-head.html')
CLOSE = rd('parts/50-close.html')
SOCIAL = rd('parts/40-social.html')

def extract_div(html, start_marker):
    i = html.index(start_marker)
    depth = 0
    for m in re.finditer(r'<div\b|</div>', html[i:]):
        depth += 1 if m.group(0) == '<div' else -1
        if depth == 0:
            return html[i:i + m.end()]
    raise ValueError('unbalanced')

SPRITE = re.search(r'<svg width="0".*?</svg>', HEAD, re.S).group(0)
SHELL = HEAD[HEAD.index('<!-- ===== Utility bar ====='):]           # utility + header + drawer
REQ = re.search(r'<section id="request".*?</section>', CLOSE, re.S).group(0)
FOOT = re.search(r'<footer.*?</footer>', CLOSE, re.S).group(0)
FLOAT = CLOSE[CLOSE.index('<!-- ===== أزرار التواصل الثابتة'):CLOSE.index('<script>')].strip()
SCRIPT = CLOSE[CLOSE.index('<script>'):].strip()
MAP = extract_div(SOCIAL, '<div class="rounded-2xl border border-line bg-sand p-3">')

SVC_URL = '/services/home-cleaning/'
HUB_URL = '/districts/'
MALQA_URL = '/districts/al-malqa/'

def abs_links(h):
    for a in ('services', 'offers', 'pricing', 'proof', 'about'):
        h = h.replace('href="#%s"' % a, 'href="/#%s"' % a)
    h = h.replace('href="#svc-homes"', 'href="%s"' % SVC_URL)
    h = h.replace('href="#svc-fabric"', 'href="/#svc-fabric"')
    h = h.replace('href="#svc-water"', 'href="/#svc-water"')
    h = h.replace('href="#svc-stone"', 'href="/#svc-stone"')
    h = h.replace('href="#svc-office"', 'href="/#svc-office"')
    return h

def faq_html(faqs, cols=True):
    items = []
    for i, (q, a) in enumerate(faqs):
        op = ' open' if i == 0 else ''
        items.append(
            '<details class="group py-4"%s>\n'
            '        <summary class="flex cursor-pointer items-center justify-between gap-4 text-[14px] font-700">%s'
            '<span class="flex h-7 w-7 shrink-0 items-center justify-center rounded-md bg-brandlight text-brand transition group-open:rotate-45">'
            '<svg class="ico text-[14px]"><use href="#i-plus"/></svg></span></summary>\n'
            '        <p class="mt-2.5 text-[13px] leading-7 text-ink2">%s</p>\n'
            '      </details>' % (op, q, a))
    return ('\n      '.join(items))

def faq_section(faqs, eyebrow, h2, sub):
    return ('<section id="faq" class="sec bg-sand">\n  <div class="wrap grid gap-9 lg:grid-cols-[0.8fr_1.2fr] lg:gap-14">\n'
            '    <div class="lg:sticky lg:top-24 lg:self-start">\n'
            '      <p class="eyebrow">%s</p>\n      <h2 class="h2 mt-2">%s</h2>\n      <p class="sub">%s</p>\n'
            '      <a href="https://wa.me/9665XXXXXXXX" class="btn-wa btn-sm mt-5"><svg class="ico text-[16px]"><use href="#i-wa"/></svg>اسأل على واتساب</a>\n'
            '    </div>\n    <div class="divide-y divide-line border-y border-line">\n      %s\n    </div>\n  </div>\n</section>' % (eyebrow, h2, sub, faq_html(faqs)))

def crumb(items):
    parts = []
    for i, (label, url) in enumerate(items):
        if url:
            parts.append('<a href="%s" class="transition hover:text-brand">%s</a>' % (url, label))
        else:
            parts.append('<span class="font-600 text-ink">%s</span>' % label)
        if i < len(items) - 1:
            parts.append('<span class="text-ink2/40">/</span>')
    return ('<div class="border-b border-line bg-white"><div class="wrap flex flex-wrap items-center gap-2 py-3 text-[12px] text-ink2">'
            + ''.join(parts) + '</div></div>')

def ld(faqs, url, name, service=False, crumbs=None):
    blocks = []
    if crumbs:
        blocks.append({"@context": "https://schema.org", "@type": "BreadcrumbList",
                       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                           for i, (n, u) in enumerate(crumbs)]})
    if service:
        blocks.append({"@context": "https://schema.org", "@type": "Service", "name": name,
                       "serviceType": "تنظيف منازل وفلل", "areaServed": {"@type": "City", "name": "الرياض"},
                       "provider": {"@type": "HomeAndConstructionBusiness", "name": "نقاء لخدمات النظافة",
                                    "telephone": "+9665XXXXXXXX", "url": "https://example.com/"},
                       "url": url})
    blocks.append({"@context": "https://schema.org", "@type": "FAQPage",
                   "mainEntity": [{"@type": "Question", "name": q,
                                   "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    return '\n'.join('<script type="application/ld+json">%s</script>' % json.dumps(b, ensure_ascii=False) for b in blocks)

def page(title, desc, canonical, up, body, faqs, ldjson, hero_img=None):
    shell = abs_links(SHELL)
    return ('<!doctype html>\n<html lang="ar" dir="rtl">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n'
            '<link rel="canonical" href="%s">\n'
            '<meta property="og:type" content="article">\n<meta property="og:locale" content="ar_SA">\n'
            '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n'
            '<meta property="og:url" content="%s">\n'
            '<link rel="preload" href="%sassets/fonts/tajawal-arabic-700.woff2" as="font" type="font/woff2" crossorigin>\n'
            '<link rel="preload" href="%sassets/fonts/tajawal-arabic-400.woff2" as="font" type="font/woff2" crossorigin>\n'
            '<link rel="stylesheet" href="%sassets/css/tailwind.css">\n%s\n</head>\n<body class="pb-16 lg:pb-0">\n\n'
            '%s\n\n%s\n\n%s\n\n%s\n\n%s\n\n%s\n\n%s\n</body>\n</html>\n'
            % (title, desc, canonical, title, desc, canonical, up, up, up, ldjson,
               SPRITE, shell, body, abs_links(REQ), abs_links(FOOT), abs_links(FLOAT), SCRIPT))
