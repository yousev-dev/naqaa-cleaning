# حالة بناء موقع نقاء — الموقع مكتمل (24 ديسمبر 2026)

## مكتمل
- الرئيسية + /services/ + 5 صفحات خدمات + /districts/ + 25 صفحة أحياء + /blog/ + 25 مقالاً + about + contact + privacy + terms = 63 صفحة.
- robots.txt و sitemap.xml (63 رابطاً) على قاعدة https://example.com.
- كل صفحة خدمة فيها FAQ ظاهر + FAQPage schema + بلوك يربط مقالاتها الخمسة؛ كل مقال يربط إخوته + صفحة الخدمة (حلقة مغلقة).
- الهيدر: 7 عناصر + دروار فيه الخدمات الخمس والأحياء والمدونة ومن نحن واتصل بنا. الفوتر: خدمات + موقع + تواصل + روابط قانونية.
- البناء: python3 pg/buildall.py ثم staticbuild.py. الهوم: cat parts/... > index.html && npx tailwindcss ... && python3 pg/wire_home.py && إعادة cat.
- النشر: git push git@github.com:yousev-dev/naqaa-cleaning.git HEAD:refs/heads/main

## فجوة معروفة (للتحسين)
- طول المقالات: 927 – 1403 كلمة مرئية (متوسط 1071) بينما المطلوب 1200 – 1500. الحل: سكشن ثالث لكل مقال في pg/extras3.py بنفس نمط extras/extras2 (فقرتان ~70 كلمة + قائمة)، أو توسيع الفقرات الحالية.
- صفحات خدمات tanks (1249) و marble (1287) و office (1344) قريبة من الحد الأدنى، وصفحة /services/ (681) رقيقة.
- بعض صفحات الأحياء 930 – 1160 كلمة (القالب في distlib.py، البيانات في d_*.py).

## بدائل مؤقتة يجب استبدالها قبل الإطلاق
- البراند «نقاء» (rename-brand.sh)، رقم واتساب/هاتف 9665XXXXXXXX، الأسعار 350/450/600/900 أمثلة، الصور ستوك Pexels، التقييمات في الهوم نماذج، والنطاق example.com في canonical/robots/sitemap.
