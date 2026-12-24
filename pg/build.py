# -*- coding: utf-8 -*-
import os, re, sys
sys.path.insert(0, '/workspace/naqaa-site/pg')
import common as c
import c_service as sv
import c_service2 as sv2
import c_hub as hub
import c_malqa as mq

R = '/workspace/naqaa-site'
def w(path, html):
    full = os.path.join(R, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(html)

# ---------- service page ----------
SVC = 'https://example.com/services/home-cleaning/'
s_body = (c.crumb([('الرئيسية', '/'), ('الخدمات', '/#services'), ('تنظيف المنازل والفلل', None)])
          + sv.HERO + sv.S1 + sv.S2 + sv.S3 + sv2.S4 + sv2.S5 + sv2.S6 + sv2.S7
          + c.faq_section(sv2.FAQS, 'الأسئلة الشائعة', 'أسئلة عن تنظيف المنازل والفلل',
                          'كل ما يُسأل قبل حجز تنظيف منزل أو فيلا في الرياض، في مكان واحد.'))
s_ld = c.ld(sv2.FAQS, SVC, 'تنظيف منازل وفلل بالرياض', service=True,
            crumbs=[('الرئيسية', 'https://example.com/'), ('الخدمات', 'https://example.com/#services'), ('تنظيف المنازل والفلل', SVC)])
w('services/home-cleaning/index.html', c.page(
    'تنظيف منازل وفلل بالرياض | أسعار وخدمات نقاء',
    'تنظيف منازل وفلل بالرياض: شامل وعميق وبعد التشييد، غرف ومطبخ وحمامات ونوافذ، بفريق ثابت ومواد ومعدات ضمن السعر. معاينة مجانية وعرض سعر مكتوب قبل البدء.',
    SVC, '../../', s_body, sv2.FAQS, s_ld))

# ---------- districts hub ----------
HUB = 'https://example.com/districts/'
h_body = (c.crumb([('الرئيسية', '/'), ('أحياء الرياض', None)])
          + hub.HERO + hub.MAPSEC.replace('{MAP}', c.MAP) + hub.REGIONS + hub.SERV
          + c.faq_section(hub.FAQS, 'الأسئلة الشائعة', 'أسئلة عن التغطية والأحياء',
                          'لو حيّك غير مذكور، اسألنا عليه على واتساب ونؤكد التغطية والموعد.'))
h_ld = c.ld(hub.FAQS, HUB, 'أحياء الرياض', crumbs=[('الرئيسية', 'https://example.com/'), ('أحياء الرياض', HUB)])
w('districts/index.html', c.page(
    'أحياء الرياض التي نخدمها | دليل الأحياء',
    'دليل أحياء الرياض لخدمات التنظيف: خمس مناطق وأكثر من 25 حياً، ولكل منطقة فريق ومعدات تناسب نوع العقار فيها. تنظيف منازل وفلل في كل حي.',
    HUB, '../', h_body, hub.FAQS, h_ld))

# ---------- al-malqa ----------
MQ = 'https://example.com/districts/al-malqa/'
m_body = (c.crumb([('الرئيسية', '/'), ('أحياء الرياض', '/districts/'), ('الملقا', None)])
          + mq.HERO + mq.S1 + mq.S2 + mq.S3 + mq.S4 + mq.S5 + mq.S6
          + c.faq_section(mq.FAQS, 'الأسئلة الشائعة', 'أسئلة عن التنظيف في حي الملقا',
                          'أسئلة يطرحها سكان الملقا قبل الحجز، وإجاباتها مختصرة.'))
m_ld = c.ld(mq.FAQS, MQ, 'تنظيف منازل وفلل في حي الملقا',
            crumbs=[('الرئيسية', 'https://example.com/'), ('أحياء الرياض', 'https://example.com/districts/'), ('الملقا', MQ)])
w('districts/al-malqa/index.html', c.page(
    'تنظيف منازل وفلل في حي الملقا بالرياض | نقاء',
    'تنظيف منازل وفلل في حي الملقا: فلل وأبراج وشقق جديدة، تنظيف بعد التسليم، كنب ومسابح وخزانات، أسعار ومواعيد وطريقة الحجز في الحي.',
    MQ, '../../', m_body, mq.FAQS, m_ld))

# ---------- checks ----------
def words(path):
    t = open(os.path.join(R, path), encoding='utf-8').read()
    body = t.split('<body', 1)[1]
    body = re.sub(r'<script.*?</script>', ' ', body, flags=re.S)
    body = re.sub(r'<[^>]+>', ' ', body)
    body = re.sub(r'\s+', ' ', body)
    return len(body.split())

for p in ('services/home-cleaning/index.html', 'districts/index.html', 'districts/al-malqa/index.html'):
    t = open(os.path.join(R, p), encoding='utf-8').read()
    print(p, '| words', words(p), '| bytes', len(t), '| h1', t.count('<h1'), '| faq-ld', t.count('"FAQPage"'), '| details', t.count('<details'))
