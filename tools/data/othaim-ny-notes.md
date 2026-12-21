# Othaim New Year 21/12/2026 - 2/1/2027 — proofread notes / review list

- p01 عاصم أرز 173.45: struck value 170.45 is LOWER than the price → no oldPrice; printed badge only.
- p06 لبنيتا سمنه: printed weight unreadable (300 vs 700) → name has no weight, size blank, no unit price.
- p07 أكله هيته ستربس دجاج 1 كجم: two packs printed at the same price, second pack name unreadable → one row.
- p08 ثري شيفس لحم مفروم 400 جم: struck 245.00 is LOWER than 245.95 → no oldPrice; badge only.
- p08 لذه ملوخية 400 جم: two cards printed with the same name/size at 14.95 and 25.95 → two rows kept as printed; needs review.
- p17 رجب العطار بقوليات: 10% badge but NO price printed → no row.
- p19 شويبس مشروب شعير أنواع: no size printed → size blank.
- p25: separate «عروض النهاية» flyer, 7/12 → 19/12/2026, expired — NOT part of this catalogue.
- p14 أشهى بانيه الدجاج 89.95 is the same product/price as p07 أشهى بانيه دجاج 900 جم 89.95 → one row (p07).
- p15 اللحيمي لحم مفروم 500 جم 116.95 = same product/price as p08 → one row (p08).

p32 سباركس: ماجيك يلو — الحجم مش مقروء على المطبوع (الليبل مش باين) → الاسم بلا حجم والحجم فاضي. سائل غسالة الأطباق في المطبوع هو ملمع شطف (Parlatıcı Kurutucu) ٤٠٠ مل. أقراص: الاتنين خل وليمون وصودا (مش تفاح).

p37 مناديل: المطبوع كتب «وابت بازلز تواليت» والمنتج Bubbles — سبتها زي المطبوع. «ماجيك مطبخ لارج» مش «صالح للأكل». الفليكسس الأسود اسمه على العلبة Elite.

## حراس (تشغيل تجريبي على working tree، اترجع بعدها) — ٢١/١٢ ٨:٣٥
- srcbox-overlap: p16 (03-04, 02-03, 04-05)، p21-05/06 (0.60)، p35-02/03، p15-07/08.
- srcbox-area: p12-10, p12-12, p15-03, p21-06, p29-01 كبيرة.
- duplicates: الوطنية دجاج مقلي 12 قطعة 173.95 مكرر p07-06/p14-03 (اشيل واحدة)؛ الويز الترا جامبو ٢٤ فوطة مكرر p28-06/p28-08.
- size-ranges: p21-10 (٥٦-٦٠ مقابل اسم ٥٦-٦٧) وp21-11 (١٠٠-١١٠ مقابل ١٠٠-١٢٠) فيهم unitPrice مع فرق >١٠٪ → يتشال. p21-15/16 مدى بلا sizeValue.
- size-text: «٥٠ فلتر» اتقرا لتر (p20-16) → زوّد فلتر في القاموس.
- printed-discount: p08-09, p16-04, p17-04, p17-15 البادج المطبوع مش مطابق للحساب.
- printed-size: p34-01/p34-07 الاسم والحجم مش متطابقين نصًا.
- rare-words: جوي أوف فيتشر → نيتشر (p31-07/08).
