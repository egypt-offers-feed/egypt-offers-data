# المولّدات القديمة في `tools/` — إيه اللي لسه خطر وإيه اللي مات

قياس ٢١ ديسمبر ٢٠٢٦ ٦:٤٧ الصبح: نسخة من `main` في مجلد مؤقت، كل سكربت اتشغّل لوحده،
وبعد كل واحد `offers.json` بيتقارن بالنسخة الأصلية حقل بحقل. الأرقام تحت من القياس ده، مش من الذاكرة.

## **١) أربعة سكربتات بتكتب `offers.json` بمجرد ما تتشغّل — حتى من غير أي arguments**

دي الأخطر: مجرد `python3 tools/<السكربت>` (أو أي import بينفّذ الملف) بيعيد كتابة الداتا كلها.
ممنوع تشغيلها على الريبو الحقيقي إلا في نسخة مؤقتة:

- **`tools/build-alrayah-winter16.py`** — بيكتب الملف كامل عند التشغيل، وبيغيّر `srcBox` في ٨٢ صف.
- **`tools/build-hyperone-xmas16.py`** — نفس الحكاية، وبيغيّر `srcBox` في ٣١ صف.
- **`tools/build-kazyon-fresh17.py`** — بيرجّع ١٤ صف منتهي (resurrection) بمجرد التشغيل.
- **`tools/build-spinneys-ew16.py`** — بيغيّر ٦ صفوف: اسم واحد وخمسة صفوف في حقول الوحدة
  (`sizeValue` / `sizeUnit` / `unitBasis` / `unitType` / `unitPrice`).

فيه اتنين كمان بيكتبوا عند التشغيل بس جوه `if __name__ == '__main__'` (import آمن، تشغيل مش آمن):
`tools/build-carrefour-ff17.py` و`tools/build-panda-we17.py`.

## ٢) مولّدات لو اشتغلت هترجّع فرق في صفوف موجودة (السبب إن الصف على اللايف صح)

| المولّد | الفرق اللي هيرجّعه | سبب إن اللايف سليم |
|---|---|---|
| `build-alrayah-winter16.py` | `srcBox` قديم في ٨٢ صف | البوكسات اتصلحت بعد كده بـ`srcbox-fix.py` |
| `build-hyperone-xmas16.py` | `srcBox` قديم في ٣١ صف | نفس التصحيح |
| `build-spinneys-ew16.py` | اسم صف + حقول وحدة في ٥ صفوف | التصحيح اتعمل في الداتا مش في المولّد |
| `build-beit-elgomla-crazy-20dec.py` | ٣ أسماء فيها «ا ك» بدل «١ ك» · «بريكة» بدل «بريكا» · `branchNote` لص١٤ غلط · +٣٨ صف منتهي | **اتصلّح ٢١ ديسمبر (السكربت بس)** |
| `build-raneen-cloth-20dec.py` | `endDate` بيرجع ٢١ ديسمبر و`srcPage` للفلاير القديم في ٢٥ صف · وكانت بياناته (`/downloads/wd/ext20`) ضايعة فمش بيشتغل أصلاً | **اتصلّح ٢١ ديسمبر: البيانات اتنقلت جوّه الريبو + حارس بيسيب الصفوف اللي بقى عليها فلاير أحدث** |

## ٣) مولّدات بترجّع صفوف منتهية لو اشتغلت (مش بتغيّر الموجود، بس بتضيف)

الغراب بياخد الصفوف اللي انتهت من الداتا؛ تشغيل المولّد بيرجّعها. الأعداد من القياس:

`build-carrefour-ff17.py` +٦٠ · `build-panda-we17.py` +٤٩ · `build-beit-elgomla-crazy-20dec.py` +٣٨ ·
`build-kazyon-fresh17.py` +١٤ · `build-othaim-1day-20dec.py` +٦ · `build-kazyon-od-20dec.py` +٣.

## ٤) مولّدات ميّتة: بياناتها كانت في `/downloads` ومش موجودة

`build-raneen-frm-20dec.py` · `build-raneen-hd-20dec.py` · `build-raneen-hd21.py` ·
`build-raneen-htc-20dec.py` · `build-raneen-kit-20dec.py`

كلهم بيفشلوا بـ`FileNotFoundError` على `/downloads/wd/ext*/rows/*.json`. مش بيبوّظوا حاجة،
بس مش بيقدروا يعيدوا إنتاج صفوفهم. لو محتاجينهم تاني: نفس حل `build-raneen-cloth-20dec.py` —
الصفوف تتنقل لـ`tools/data/` وتتقري من هناك.

## ٥) سكربتات إصلاح مابقاش تنفع

`fix-batch-17dec.py` · `fix-pack-fields-17dec.py` · `fix-fathalla-appliances-17dec.py` ·
`fix-fathalla-appliances-stage2.py` — بتفشل بـAssertionError/`missing ids` لأن الصفوف اللي
بتصلحها اتشالت من الداتا. سيبها أرشيف، متشغّلهاش.

## القاعدة

أي مولّد جديد لازم: (١) يقري بياناته من جوّه الريبو مش من `/downloads`، (٢) ما يكتبش الملف
عند الاستيراد — الكتابة تحت `if __name__ == '__main__'` وبـ`--apply` بس، (٣) ما يلمسش صف
بقى على فلاير أحدث منه.
