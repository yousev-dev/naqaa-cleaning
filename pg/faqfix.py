# -*- coding: utf-8 -*-
import sys, os, re, json
sys.path.insert(0, '/workspace/naqaa-site/pg')
import kit as S

R = '/workspace/naqaa-site'

def faqs_from_ld(path):
    s = open(path, encoding='utf-8').read()
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        d = json.loads(m.group(1))
        if d.get('@type') == 'FAQPage':
            return [(q['name'], q['acceptedAnswer']['text']) for q in d['mainEntity']]
    return []

def main():
    for svc in ('sofa-carpet-cleaning', 'water-tanks-pools', 'marble-facade-cleaning', 'office-cleaning'):
        p = os.path.join(R, 'services', svc, 'index.html')
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        if 'id="faq"' in s:
            continue
        faqs = faqs_from_ld(p)
        sec = S.faq_section(faqs, 'الأسئلة الشائعة', 'أسئلة يطرحها العملاء قبل الحجز', 'لو سؤالك مش موجود، اسألنا على واتساب ونجاوبك قبل الحجز.')
        i = s.index('<section id="request"')
        open(p, 'w', encoding='utf-8').write(s[:i] + sec + s[i:])
        print('faq added', svc)
