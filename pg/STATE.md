# حالة بناء موقع نقاء (للاستكمال بعد أي انقطاع)

## معماريّة
- كل صفحة تُبنى من موديول بايثون في `pg/` عبر `kit.py` (الهيكل والهيدر والفوتر والفورم) + `distlib.py` (صفحات الأحياء) + `hub.py` (فهرس الأحياء) + `registry.py` (قائمة 24 حياً).
- صور: `pg/img.py` فيها دلاء (buckets) للصور في `assets/photos/x/` (102 صورة Pexels). `kit.take(bucket,n)` يوزّع بلا تكرار — التوزيع يعتمد على ترتيب البناء، فابنِ دايماً بنفس الترتيب في `pg/buildall.py`.
- الهوم: `cat parts/00-head.html parts/10-hero.html parts/20-services.html parts/30-proof.html parts/40-social.html parts/50-close.html > index.html` ثم `npx tailwindcss -i src/input.css -o assets/css/tailwind.css --minify` ثم `python3 pg/wire_home.py` (يحوّل أسماء الأحياء في خريطة الهوم لروابط) ثم إعادة `cat` للهوم.
- النشر: `git push git@github.com:yousev-dev/naqaa-cleaning.git HEAD:refs/heads/main` (الريموت غير مضبوط، لازم الرابط الكامل). Vercel ينشر تلقائياً بعد ~45 ثانية.

## تم
- الرئيسية (مقفلة التصميم) + 6 صفحات خدمات (`/services/` + 5 خدمات) + `/districts/` hub + 8 صفحات أحياء: al-malqa, al-narjis, hittin, al-sahafah, al-yasmin, al-aqiq, al-wadi, qurtubah.
- نافيجيشن: الهيدر 6 عناصر (الخدمات → /services/)، الدروار فيه الخدمات الخمس، الفوتر يشير لصفحات الخدمات. كروت الهوم الثمانية تشير لصفحات الخدمات.

## تم أيضاً
- 25 صفحة أحياء كاملة (كل registry.py) + hub بيربطها كلها + خريطة الهوم بتربط كل الأحياء.
- المدونة: `/blog/` + 5 مقالات لخدمة تنظيف المنازل (b_home.py, b_home2.py, b_home3.py). النافيجيشن والفوتر فيهم رابط المدونة.

## المتبقي
0. مقالات (11 متبقي): marble (5) + office (5) + آخر مقال في tanks (water-taste-smell). المنجز 14: 5 home + 5 sofa + 4 tanks. 5 لكل خدمة من الخدمات الأربع الباقية. القالب في `pg/bloglib.py`، والأمثلة في `pg/b_home*.py` (dict فيه slug/short/service/h1/title/desc/lead/read/img_alt/img_cap/sections/mid_h2/mid_paras/img2_alt/img2_cap/faqs/related/cta). كل مقال 7 أقسام + 11 سؤالاً، لأن 6 أقسام تعطي ~950-1050 كلمة فقط — لازم سكشن سابع وأجوبة أسئلة أطول (3 جمل) للوصول إلى 1200-1400، وياريت سكشن زيادة للمقالات القصيرة الموجودة (كل المقالات المنشورة الآن بين 925 و 1231 كلمة — تحتاج سكشن إضافي في كل مقال للوصول إلى 1200+).
1. أحياء (0 متبقي) — خلصت. al-rammal, al-naseem, al-khalidiyyah, tuwaiq, dhahrat-labn, al-munsiyah, al-uraija, al-dar-al-baida, al-shifa, al-manar, al-aziziyah, badr, al-olaya, al-malaz, al-faisaliyah, al-murabba (19 فعلياً — راجع registry.py مقابل الموجود).
   - القالب: 6 أقسام × 3 فقرات (~60 كلمة للفقرة) + 11-12 سؤالاً → 1200-1400 كلمة.
2. مدونة: `/blog/` + 25 مقالاً (5 لكل خدمة) 1200-1500 كلمة + 10-15 سؤالاً + صورتان، وحلقة روابط مغلقة: المقالات ↔ صفحة الخدمة ↔ المقالات.
3. صفحات: `/about/`, `/contact/`, `/privacy/`, `/terms/` + `robots.txt` + `sitemap.xml` + ربط كل صفحة خدمة بمقالاتها الخمسة (حلقة مغلقة) + إعادة بناء `pg/buildall.py` بعد إضافة موديولات المقالات.
4. حذف صفحات التجارب (con-*.html, dist-*.html, sec-*.html, card-*.html, font-*.html, hero-b.html) من الجذر.
5. ضبط الطول: صفحات الخدمات tanks (1249) و marble (1287) و office (1344) و index الخدمات (681) تحتاج توسيعاً.
6. تقرير للأب بالعدد النهائي.

## ملاحظات
- النصوص المبدئية: براند «نقاء»، رقم واتساب `9665XXXXXXXX`، أسعار الأمثلة (350/450/600/900) موضوعة كأمثلة ومكتوب على الصفحة أنها توضيحية.
- الصور ستوك Pexels (رخصة تسمح الاستخدام التجاري) — تُستبدل بجلسة تصوير حقيقية.
- لا شيء يُرفع إلى Drive.
