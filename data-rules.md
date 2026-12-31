# Data rules

Standing steps for this repo, each one added after a defect that reached the site.
Read together with `README.md` (file formats, index files, struck prices, crops, srcBox)
and `STATE.md` (durable notes and open build queue).

## Zoom pass before a catalogue counts as finished (required)

Added 24 Dec 2026, after the year-end-clearance (Alexandria) review found two rows whose
name, size, price and old price all belonged to the other's card, and three rows whose
printed piece count was a digit short (٥٥ / ٥٠ / ٤٨ printed as ٥٥٠ / ٥٠٠ / ٤٨٠, which made
the unit price ten times the real one). Main, 24 Dec 2026: «اعملها خطوة قياسية مش جولة
استثنائية ... ضيفها في data-rules.md كخطوة».

Every new catalogue, after its rows are built and before it is treated as done:

- Crop the card's name band from the page image at 2–4× and compare it with the stored row
  field by field: name, size, price, oldPrice, packCount. One sheet per page or per few
  cards is enough; the whole page at page width is too small to read a digit.
- Not every card. Priority: any card whose name carries a number, a size, a piece count, or
  a Latin brand word.
- Digits first. A dropped or added digit is the most expensive class of error:
  ٥٥↔٥٥٠, ٤٨↔٤٨٠, ٢٢↔٢٢٠, ٤٠↔٤٨, ٣↔٤. Check it against the product photo when the photo
  prints the count too (550×3 on the pack, 3 PACKS on the box).
- Then swapped cards: two rows on one page whose name, size and price all sit on the other
  row's card. Compare the row id with the card it actually points at, not with its name.
- Then Latin brand words, which the Arabic reader flattens: شامبو/سامبو، بيتى/نبتى،
  هورس/حورس، توبا/تويا، معلم/ملمع، فريد/فريند.
- A word that is not readable at 4× is dropped from the name, never guessed (Main: «سعر وحدة
  غلط أسوأ من فاضي», and no invented words).
- A correction confirmed from the print is published at once, without asking, and named in
  the report (Main, 24 Dec 2026: «أي تصحيح إنت متأكد منه من الطباعة، اعمله على طول وقولي
  في التقرير»).
- The pass runs after the rows are built and before the catalogue is reported finished; it
  is not a one-off review of a single flyer.

### Proof sheet: `tools/size-proof.py` (required since 27 Dec 2026)

Added after the Kazyon Price Smash audit (24–28 Dec edition): four of the 23 sizes were
wrong, all of them hand-typed into the build script's `CARDS` table, none of them a price
error. Every one was the **last line of a multi-line Arabic name block** at the smallest
print size on the card, and three of the four had a second reason on top:

- ٧٠ جم → ٦٠ جم (Eva hand cream): ٦ read as ٧.
- ١٠٠ مل → ١٥٠ مل (Eva face wash): ٥ read as ٠ (this font's ٥ is a closed circle).
- ١٢٠ مل → ١٥٠ مل (Fogg Real Man): the ١٢٠ مل belonged to the **neighbouring card** on the
  same page (Fogg men's spray), carried over by eye.
- ١٠ فوطة → ١٦ فوطة ٢ ق أو ١٤ فوطة ٢ ق (Molped): the standard pack size was assumed instead
  of reading the printed two-variant line.

So: **no catalogue is committed before its proof sheet is read.** One command renders every
card of the catalogue at 900 px with the size the data claims printed above it, so the claim
and the printed line sit side by side and a mismatch has nowhere to hide:

    python3 tools/size-proof.py kazyon/price-smash-offers-1 --out /downloads/sp-all.png

A row with no numeric size prints `NO UNIT SIZE` — check those against the print by hand
(two-variant packs keep `unitPrice` empty; see rule 7 of the unit-anomaly guard).
Sizes and prices only: names still need the word-level pass above.

## الغلاف بيتقري كامل: التواريخ + الفروع + حتى نفاد الكمية (27 ديسمبر ٢٠٢٦)

اتنين من كتالوجات باسم ماركت (٧٢٣ صف) قعدوا من غير `branchNote` رغم إن شرط الفرع مطبوع
على الغلاف بالحرف. السبب مش إن الغلاف ماتقريش — السبب إن الشرط اللي اتقري اتحفظ في مكان
غلط أو اترمي:

1. **شرم الشيخ** (`winter-offers-sharm-el-sheikh-10-december`، ٢٣٧ صف): الغلاف مطبوع عليه
   «This Offer is valid from 10 until 27 December 2026 / **Sharm El Sheikh Branches**»،
   والشرط موجود في `dateText` لكل الصفوف: «من 10 حتى 27 ديسمبر 2026 — فروع شرم الشيخ».
   ومع ذلك `branchNote` كان فاضي. السبب: `tools/add-availability-note.py` كان بيستخرج
   الفرع **جوّه** شرط وجود «نفاد الكمية» في النص، فلما الفلاير مافيهوش «حتى نفاد الكمية»
   (وده صح — الصفحات مش مطبوع فيها) رجع `(None, None)` ورمى الفرع اللي كان مقروء أصلًا.
2. **القاهرة** (`new-year-offers-cairo-branches`، ٤٨٦ صف): الغلاف مطبوع عليه
   «هذا العرض ساري من 24 ديسمبر 2026 الى 10 يناير 2027 **أو حتى نفاد الكمية**» وتحته
   «**بفروع القاهرة**»، و`dateText` كان فيه التواريخ بس — يعني الغلاف اتقري للتواريخ ووقف.

**القاعدة:** الغلاف جزء من القراءة زي أي صفحة. قبل ما الكتالوج يتكمّت، اتأكد من تلاتة على
الغلاف: التواريخ، شرط الفرع/المدينة (لو مطبوع)، و«حتى نفاد الكمية» (لو مطبوع).
شرط الفرع بيتحفظ في `branchNote`، و«حتى نفاد الكمية» في `availabilityNote`، والاتنين مستقلين:
واحد منهم ممكن يكون مطبوع والتاني لأ. الشرط اللي على الغلاف بيسري على الكتالوج كله إلا لو
صفحة مطبوع عليها شرط تاني (ساعتها شرط الصفحة هو اللي يتحفظ للصفوف بتاعتها).
`tools/add-availability-note.py` بقى بيستخرج الفرع والشرط كل واحد لوحده، وبيحترم `branchNote`
المكتوب بالإيد (مش بيستبدله إلا بـ`--force`).
مفيش حقل فرع على مستوى الكتالوج في `magazines/index.json` — الحقل الوحيد اللي بيظهر على
مستوى الكتالوج هو `title`، فشرط الفرع بيتكتب فيه كمان: «عروض … — فروع شرم الشيخ».

## كتالوج جديد: احسب السريان قبل ما تبدأ (main، ٢٥ ديسمبر ٢٠٢٦ — **اتعدلت ٢٦ ديسمبر ٢٠٢٦، ٧:٤٦ م**)

قبل أي كتالوج جديد من البول، احسب الأيام الباقية له من تاريخ اليوم **قبل** بناء أي صف:

- **`endDate >= النهاردة`** → يتبني كامل (صور + صفوف + فهرس)، **حتى لو بينتهي النهاردة**.
- **`endDate < النهاردة`** (منتهي فعلًا) → يتخطى، وسطر واحد في التقرير بسبب التخطي.

**استثناء واحد:** كتالوج **ساعات** (flash / hourly) بينتهي خلال أقل من **ساعتين** من لحظة
اكتشافه → يتخطى، لأن البناء بيخلص بعد ما العرض يخلص.

التعديل (main، ٢٦ ديسمبر ٢٠٢٦، ٧:٤٦ م): القاعدة السابقة كانت «باقي له يومين سريان أو أكتر يتبني،
المنتهي أو اللي باقي له يوم واحد يتخطى» (٢٥ ديسمبر ٤:٣٤ م)، وقبلها «أكتر من ٣ أيام يتبني».
السبب في التعديل: القاعدة القديمة كانت موجودة وقت ما النشر كان مفتوح بالعافية، والسبب اللي خلاها
موجودة (توفير وقت البناء) مش موجود دلوقتي — النشر تلقائي وسريع. والقاعدة القديمة كانت بتمنع
عروض **سارية** إنها تظهر للعميل: كتالوج بينتهي النهاردة أو بكرة لسه شغال في الفرع، والعميل بيدخل
الموقع ويلاقيه مش موجود. الدرس: قاعدة اتعملت لظرف تشغيلي لازم تتشال أول ما الظرف يتغيّر، وإلا
بتفضل تمنع بيانات صح من غير سبب.


## Two live flyers, one product (decided 24 Dec 2026)

Two rows with the same product name and different prices stay as two rows when they come
from two different live flyers with different end dates: hiding one hides a real price.
Main, 24 Dec 2026, on the two mohair shawls: `raneen-rcf-p11` (شال موهير, 129 EGP, ends
26 Dec) and `raneen-ny-p41-07` (شال موهير, 149 EGP, ends 31 Dec) — «سيبهم الاتنين ...
سجلهم في البيزلاين بسبب مكتوب وخلاص».

- When a guard groups such a pair, record the pair in the guard's baseline with the reason
  written out (different flyer, different end date, both live).
- Never merge the two rows or delete one to silence a guard.

## باكدج مخلوط (mixed package) — main، ٢٥ ديسمبر ٢٠٢٦
صف واحد فيه منتجين مختلفين بسعر واحد (مثال: `hyper1-cny-p01-01` — ١٠ كجم رومي + ٢ كجم أرز بـ٣٦٠٠).
- `unitPrice` و`unitBasis` و`unitType` فاضيين — أي سعر وحدة على مكوّن واحد أو على مجموع الوزن رقم مش حقيقي.
- `sizeNote` يبدأ بـ«باكدج:» وبعده مكونات الطبعة، مثال: «باكدج: ١٠ كجم رومي + ٢ كجم أرز بالخلطة والمكسرات».
- مش باكدج مخلوط: نفس المنتج بوزن أكبر (اوكسي ٨+١ كجم)، أو هدية من نفس المنتج (٥+١ رول)، أو عبوة بعدد قطع.
- القايمة في `tools/mixed-packages.txt` والحارس `tools/check-mixed-packages.py` داخل `tools/push.sh`.

## عنوان النسخة في الفهرس — main، ٢٥ ديسمبر ٢٠٢٦
`title` في `magazines/index.json` و`EDITION_AR` في `site/js/app.js` لازم يكونوا متطابقين دايمًا.
- العنوان هو اسم النسخة اللي بيظهر على الكارت — قصير وواضح، **≤ ٣٠ حرف**.
- الجملة الإعلانية الطويلة اللي على الغلاف (مثال: «جهزوا للشتا واستمتعوا بعروض تستاهل») مش اسم نسخة.
  بدالها الوصفي: «عروض <البداية> – <النهاية>» (البداية بس لو مفيش نهاية).
- **الـ٣٠ حرف إرشاد للجمل الإعلانية، مش قاعدة تتقص بيها اسم مكان أو فرع.**
  «نهاية العام — القاهرة وشبين الكوم» يفضل كامل حتى لو زاد عن ٣٠.
- مفيش حقل وصف منفصل في الـschema دلوقتي؛ لو احتجناه نضيف `description` (main، ٢٥ ديسمبر).

## startDate قديم من المصدر — main، ٢٥ ديسمبر ٢٠٢٦

أي `startDate` جاي من المصدر وأقدم من سنة من تاريخ السحب يتسجل **فاضي**، مش يتنقل زي ما هو.

السبب: عرض مستمر من سنين مش «عرض بدأ ٢٠٢٠»، و`site/js/app.js` (حوالي سطر ٤٦٤) بياخد أقل
`startDate` بين صفوف النسخة كبداية للنسخة كلها — فتاريخ ٢٠١١/٢٠٢٠ في صف واحد بيسحب
بداية النسخة لورا ويظهر «عرض من ٢٠٢٠» على الموقع.

اتطبق أول مرة على ٣٥ صف في مزامنة سعودي (`81cae9e`): المتجر بيبعت `special_from_date`
بتواريخ ٢٠١١–٢٠٢٤ لعروض مستمرة. الصفوف دي اتسجلت من غير `startDate` و`dateText` بتاعها
بقى «حتى <النهاية>».

## قاعدة السريان: ٣ أيام أو أقل = يتخطى — **مؤقتة، تُراجع عند فتح النشر الكامل** — main، ٢٥ ديسمبر ٢٠٢٦

قبل بناء أي كتالوج جديد، احسب الأيام من `startDate` لـ`endDate` من الطبعة نفسها:
- **أكتر من ٣ أيام** → يتبني عادي.
- **٣ أيام أو أقل** → يتخطى بسطر سبب في التقرير، ومفيش صفوف ولا استخراج.

السبب (main، ٢٥ ديسمبر ٩:٥١): الكتالوج لازم يبقى فيه عمر بعد ما ينشر، والنشر الكامل واقف
على قرار السقف. كتالوج ٢٤–٢٦ ديسمبر لو اتبني وهو النشر مقفول يبقى ميت قبل ما يشوف النور.
القاعدة بترجع للمراجعة لو النشر اتفتح: كتالوج يومين ينشر في نفس يومه بيبقى مفيد.

**الصور تفضل مرفوعة.** الكتالوج اللي اتخطى بعد ما صوره اترفعت (بيت الجملة `weekend-offers`،
`8d9bbbb`) صوره وفهرسته بتفضل في الريبو — مش بتتشال.

**مؤقتة مش سياسة.** سببها إن النشر الكامل مقفول، وأول ما النشر يتفتح بترجع للمراجعة: كتالوج يومين
بينشر في نفس يومه بيبقى مفيد، ومتجر بفلايرات ويك إند بس مش بيضيع — بيستنى فتح النشر. مفيش قرار دائم
بيتاخد من قاعدة مؤقتة (main، ٢٥ ديسمبر ٩:٥٤).

**قاعدة التقرير:** تقرير المونيتور بيحط عمود «أيام السريان» جنب كل إصدار معلّق، ويقول صريح
أي واحد هيتخطى بسبب القاعدة — عشان مفيش طلب يتناقض مع القاعدة تاني (main، ٢٥ ديسمبر ٩:٥١).

## `srcPage` بييجي بشكلين — طبّع البادئة قبل أي عدّ — main، ٢٥ ديسمبر ٢٠٢٦

`srcPage` في `offers.json` مكتوب بشكلين:
- `magazines/<store>/<slug>/pNN` — الأغلبية (سكربتات البناء بتكتب `DIR` كامل).
- `<store>/<slug>/pNN` — صفوف قديمة أو سكربتات بتكتب `SLUG` من غير البادئة (رويال هاوس ٧٢٠ صف، بيت الجملة شوكولاتة…).

**قاعدة:** أي عدّ أو ربط بمفاتيح `magazines/index.json` يمرّ من `tools/srckey.py`
(`edition_key()` / `page_no()` / `norm_src_page()`) قبل المقارنة. من غير التطبيع، إصدار صفوفه
بالشكل الأول بيطلع «صفر صفوف» — حصل في جرد ٢٥ ديسمبر وطلّع ٧٦ مفتاح فاضي بدل ٢٨.

**الصفوف نفسها مبتتلمسش.** توحيد الـ٧٢٠ صف مش مستاهل المخاطرة على داتا شغالة (main، ٢٥ ديسمبر ١٠:٠٢).
لو أي أداة تانية بتقارن `srcPage` (زرار المصدر، بناء الموقع، حراس) اتأثرت، تتقال لـmain قبل التصليح.
الجرد الجاهز: `python3 tools/catalog-gap.py [--live]`.

## أوفر بلس: إدخال بنك مصر MA20 — الصلاحية غير مؤكدة عن قصد — main، ٢٥ ديسمبر ٢٠٢٦

`banquemisr.com/.../Platinum-Visa---Master-Credit-Card` بيرجّع 200 وفيه نص العرض («…20% off … promo code MA20»)،
**بس مفيش تاريخ انتهاء مطبوع على الصفحة**. فالـ`validTo` الفاضي صح ومقصود: الصلاحية غير مؤكدة لأن المصدر
مبيطبعش تاريخ — مش حقل ناقص. متتملاش بتاريخ من عندنا.

بنك القاهرة MA15/MA20: `sourceUrl` المخزّن (`bdc.com.eg/dam/.../Mastercard-Carrefour-TC.pdf`) متأكد شغال
(200 · application/pdf · ١.٥٨ ميجا · مفيش تحويل للصفحة الرئيسية) — **الرابط سليم وميتغيّرش** (main، ٢٥ ديسمبر ١٠:٠٦).

## العروض بالساعة: `endType: "datetime"` + `endTime` — main، ٢٦ ديسمبر ٢٠٢٦

`site/js/model.js` بيدعم الانتهاء بالساعة من زمان: `isExpired` بيقرا `endType === 'datetime'`
و`endTime` (HH:MM بتوقيت القاهرة) ويرمي الصف لو الساعة عدّت. المشكلة إن الداتا فيها **صفر صف**
من النوع ده (٢٦ ديسمبر: ١٠٧٧٠ صف كلهم `date` أو `until_stock` أو فاضي، ومفيش `endTime` ولا مرة).

**القاعدة:** أي عرض النص المطبوع عليه فيه ساعة (نافذة زي «من ٣ إلى ٤ العصر»، أو «٣ نوافذ حتى
١٠ مساءً») يتسجّل:
- `endType: "datetime"`
- `endTime: "HH:MM"` بتوقيت القاهرة، من الطباعة نفسها — **ممنوع** نألّف ساعة.
- `endDate` يفضل تاريخ اليوم المطبوع.

الموقع مش بيخترع ساعة؛ لو الفلاير مطبوعش ساعة، الصف يفضل `date` زي ما هو.

**ملاحظة قراءة:** «الساعة ارز» / «Al Sa'a Rice» في الراية وبنده والعثيم وسبينس **اسم براند أرز**
مش عرض بالساعة — ميتحوّلش لـ`datetime`.

## تاريخ السريان لما الفلاير مش مطبوع فيه تاريخ — main، ٢٦ ديسمبر ٢٠٢٦

بعض كتالوجات رنين الفلاير مفيهوش سطر سريان مطبوع خالص: الغلاف مفيش، وصفحات العروض مفيش (اتفحصت
بالعين: أغلفة + الصفحات اللي فيها الصفوف + شرايط فوق وتحت). الحاجة الوحيدة اللي ممكن يكون فيها تاريخ
هي كارت أو بادج على كارت واحد (زي «4 DAYS ONLY — 23-26 December» في لولو، أو «قسيمة هدية ساري حتى
٣١ ديسمبر» في رنين) — وده بيحكم **الكارت نفسه**، مش الكتالوج.

**القاعدة:** لو الفلاير مش مطبوع فيه تاريخ سريان، **تاريخ الكتالوج في `magazines/index.json` هو المرجع،
وممنوع أي صف يعدّيه**: كل صف `endDate <= endDate` بتاع الفهرس. الصف الأطول من الفهرس يتقصّر على تاريخ
الفهرس، والصف الأقصر (نافذة أقصر مطبوعة على الكارت نفسه) يفضل زي ما هو. ممنوع نخمّن تاريخ من برة الفلاير،
وممنوع نمدّد الفهرس عشان نغطي صف.

**مين اللي بيحكم الظهور على الموقع** (اتقري في `site/js/model.js` و`site/js/app.js`، ٢٦ ديسمبر):
- ظهور **الصف** = `isExpired(offer, today)` في `model.js`: بيقارن `endDate` بتاع **الصف** بتاريخ النهاردة
  في القاهرة، و`isUpcoming` بيقارن `startDate`. `splitOffers` بيرمي المنتهي واللي لسه ما بدأش.
- **الفهرس مش بيفلتر الصفوف.** الفهرس بيفلتر **الإصدار نفسه**: `magazinesIndex()` في `app.js` بيرمي أي
  إصدار `endDate` بتاعه فات اليوم (الكارت + لينك الكتالوج + مدخل الـsitemap)، وقايمة /magazines بتاخد
  تواريخها من الصفوف (`magazineEditions`: أقل `startDate` وأكبر `endDate` من الصفوف) مش من الفهرس.
- يعني: إصدار فهرسه فات وعروضه لسه شغالة = العروض ظاهرة في الجريد، والكتالوج نفسه مش موجود في /magazines
  وزرار الفلاير بتاع الصف بيرجع لصفحات الصفوف بس (الإصدار مش متعرّف). ده تناقض يتصلّح لصالح الصفوف.

## المتاجر اللي مصدرها خارج wowdeals (main، ٢٦ ديسمبر ٢٠٢٦)

قائمة فحص الكتالوجات (`tools/poll-store-pages.py`) بتتبني من حاجتين: `srcWeb` بتاع الصفوف،
ومفاتيح `magazines/index.json`، وكلها بتفترض `wowdeals.me`. يعني أي متجر مصدره موقع تاني
**بيغيب عن الفحص بصمت**: صفوفه الحالية تخلص، وكتالوجه الجديد محدش يشوفه. ده حصل مع العثيم
(٣٤٨ صف من غير أي فحص دوري).

**القاعدة:** كل متجر مصدره مش wowdeals يتسجل هنا، وفي `stores.json` (بـ`sourceKind` /
`sourceUrl` / `check`)، وإلا مش هيتفحص. المتاجر الحالية:

| المتجر | المصدر | الفحص | التردد |
| --- | --- | --- | --- |
| سعودي ماركت | `seoudisupermarket.com` — GraphQL المتجر | `tools/sync-seoudi.py` | أسبوعي، الاتنين ٩:٠٠ صباحًا |
| العثيم | `3orood.info` — WordPress REST API، category 90 «عروض العثيم مصر» | `tools/poll-othaim.py` | يومي، ٩:٠٠ صباحًا |

**العثيم — تفاصيل المصدر** (اتأكد إنه بيتقرا، ٢٦ ديسمبر ٢٠٢٦):
- البوستات: `/wp-json/wp/v2/posts?categories=90&per_page=12&orderby=date&order=desc`
  (category 202 هي العثيم السعودية، مش بتاعتنا).
- صور الصفحات جوّه `content.rendered` كروابط كاملة `IMAGE-####-###.webp`؛ اللي في آخر اسمها
  `-768x1066` مصغّرات. **الصور webp** فلازم تتحول jpg قبل ما تدخل `magazines/`.
- سريان الكتالوج في عنوان البوست («٢١ ديسمبر – ٢ يناير ٢٠٢٧»)، والسنة بتتأخد من تاريخ البوست
  لو ناقصة.
- مش بنزّل ولا بنبني صفوف من العثيم إلا بأمر main؛ الفحص بيرصد ويبلّغ بس.

## srcBox cropping rule (27 Dec 2026)
Flyer pages are not a fixed grid. Never assign a page a shared box template (`1x1`, `2x2`, `3v`, …) and never derive a card's box from a page type. Measure each card's box from its own page image with a percentage ruler: the box must contain the card's printed caption (name + size) and its own price badge, and must not reach into a neighbouring card's badge. Caption height varies per page, so a template that fits one page cuts the badge on the next (Kazyon WPS p21, p03, p10, p14, and every single-card page were all cut this way). After re-boxing, render every crop on the page into one contact sheet and look at it before pushing.

## Discovery source: the feed, read with a cache-buster (27 Dec 2026, main's order)

**المصدر الأساسي للاكتشاف هو الفيد `https://www.wowdeals.me/eg/feedCatalogs` — مش صفحة المتجر لوحدها.**
صفحة المتجر على wowdeals بتعرض جزء من الكتالوجات بس، والفيد هو اللي بيغطي كل المتاجر.

**قاعدة الكاش (مهمة):** الفيد من غير باراميتر بيرجّع نسخة كاش قديمة — اتشافت ٢٧ ديسمبر بترجّع
آخر بناء ١١ ديسمبر (أسبوعين قديمة). لازم يتقرا بـcache-buster:

    https://www.wowdeals.me/eg/feedCatalogs?v=<أي رقم متغير>

اتأكد دايمًا من `lastBuildDate` في الرد إنه تاريخ النهاردة قبل ما تعتمد على المحتوى.

**المقارنة اليومية:** كل فحص يومي يقارن مفاتيح الفيد (`<store>/<slug>`) بمفاتيح
`magazines/index.json`، ويبلّغ main بالفرق: كتالوجات في الفيد مش مسجلين، ومتاجر في الفيد
عندنا صفر كتالوجات منها. المقارنة الأولى (٢٧ ديسمبر): ٢٠ كتالوج في ١٤ متجر، ١٢ مسجلين،
٨ ناقصين من ٧ متاجر (مكاوي · الفراعنة ×٢ · أبو صالح · حسن وأولاده · الضحى · أوسكار جراند · الملاوي).

**حدود المصدر:** الفيد بياخد أول ٢٠ كتالوج بس (صفحة واحدة)، فهو «آخر الإصدارات» مش أرشيف كامل.

## صور صفحات كتالوج wowdeals — من الـHTML الخام (٢٧ ديسمبر ٢٠٢٦)

نمط الروابط: `https://cdn.wowdeals.me/uploads/catalogues/issues/<issue>/<catalogid>/pages/<base>-N.jpg`
(N من ١ لآخر صفحة). الغلاف: `.../cover/551x752/<اسم>.jpg`. الكتالوج اللي صفحة واحدة
اسم ملفه `<base>.jpg` من غير `-1`. آخر صفحة ٢٠٠ واللي بعدها ٤٠٣.

**إزاي تجيب الـbase:** `tools/fetch-catalogue-pages.py <store> <slug>` بيقرا الـHTML الخام
لصفحة الكتالوج (مش نسخة amp، ومش صفحة الكتالوج اللي بيقراها web_fetch) ويستخرج
`issues/<a>/<b>/pages/<base>-<N>.jpg` من JSON مضفّر جوه الصفحة، وينزّل الصور في
`magazines/<store>/<slug>/pNN.jpg`. ده أسرع وأوثق من نسخ الـbase بإيدك: الرقم عشوائي
١٠ أرقام ومش توقيت الغلاف (الفرق ثانية/ثانيتين عن توقيت الغلاف بيدّي ٤٠٣).
**ما تحاولش تخمّن الـbase** من توقيت الغلاف — جرّبتها على الملاوي ورجعت ٤٠٣ على كل التوقيتات.

## حارسَي التكرار: واحد في الريبو وواحد في البيلد (main، ٣١ ديسمبر ٢٠٢٦)

اتكتبت بعد صف بيم `bim-whw-p02-03` (قميص شتوي رجالي ٢٥٩): اتسجل في `tools/duplicate-baseline.json`
عندنا وعدّى الدفع، والبليد رفضه بـ`duplicate_twin` فاللايف بقى ٩٬٨١٩ بدل ٩٬٨٢٠.

- `tools/duplicate-baseline.json` هو اللي `tools/push.sh` بيقراه. سطر فيه = المجموعة مقبولة والدفع بيعدي.
- البليد عنده بوابة تانية (`validate-data` في كود الموقع) بترمي السبب `duplicate_twin`، ومفيش لها
  baseline في ريبو الداتا، فالسطر اللي في ملفنا مبيوصلش لها. المرفوض بيتسجل في `reports/rejected-offers.json`.
- الفرق في السلوك: البليد بيرفض الصف اللي الاسم + السعر + المقاس + التواريخ بتوعه نسخة حرفية من صف
  تاني، حتى لو الصورة والـbox مختلفين. الصف اللي مقاسه مختلف بيعدي.
- «سيب التكرار» شغالة لما الصفوف مختلفة فعلًا (مقاس أو سعر أو صورة تفرق مع العميل). النسخة الحرفية
  مالهاش لازمة على الموقع: سيبها مرفوضة ومتحاولش تلف حول الحارس. main، ٣١ ديسمبر ٢٠٢٦:
  «تعديله عشان صف واحد هيفتح باب رجوع تكرارات على كل الموقع».
- أي صف بيتسجل في baseline الريبو مش معناه إنه هيعدي البليد. راجع `reports/rejected-offers.json` بعد النشر.
