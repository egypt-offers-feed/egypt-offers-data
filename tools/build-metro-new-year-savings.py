#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""مترو ماركت — New Year Savings — ١←١٥ يناير ٢٠٢٧ — ٥٠ صفحة.
ص١ غلاف · ص٢ إعلان · ص٣ فاصل «كل حبة صحتة» · ص٤ لحوم HOT PICKS."""
import json, os, sys, re
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'مترو ماركت'
DIR = 'magazines/metro/new-year-savings'
URL = 'https://www.wowdeals.me/eg/metro-market-egypt/catalogs/new-year-savings'
START, END = '2027-01-01', '2027-01-15'
DATE_TEXT = '١ يناير ٢٠٢٧ — ١٥ يناير ٢٠٢٧'
BAK='مخبوزات'
MEAT = 'لحوم ودواجن وأسماك'
FISH = 'أسماك'
PROD = 'خضار وفاكهة'
OLIVE = 'معلبات وعطارة'
CHZ = 'ألبان وأجبان'

# (page, idx) -> dict(name, price, old, cat, size, savingsEGP, box)
P = {
 (4,1): dict(name='لحم شرائح بريستك كندوز ١ كيلو', price=559.99, old=574.99, cat=MEAT, size='١ كيلو', sav=15.00, box=[0,5,32,31]),
 (4,2): dict(name='لحم مفروم كندوز ١ كيلو', price=524.99, old=539.99, cat=MEAT, size='١ كيلو', sav=15.00, box=[32,5,31,31]),
 (4,3): dict(name='لحم شاك سن مقطع كندوز ١ كيلو', price=562.99, old=574.99, cat=MEAT, size='١ كيلو', sav=12.00, box=[0,37,32,29]),
 (4,4): dict(name='لحم فلات ايرون استيك بيت اللحم كندوز ١ كيلو', price=562.99, old=574.99, cat=MEAT, size='١ كيلو', sav=12.00, box=[32,37,31,29]),
 (4,5): dict(name='لحم مكعبات رقبة كندوز ١ كيلو', price=564.99, old=579.99, cat=MEAT, size='١ كيلو', sav=15.00, box=[0,67,63,28]),
 (4,6): dict(name='لحم مفروم كندوز احمر طازج ١ كيلو', price=569.99, old=589.99, cat=MEAT, size='١ كيلو', sav=20.00, box=[63.5,12,36.5,22]),
 (4,7): dict(name='لحم استربس كندوز ١ كيلو', price=569.99, old=589.99, cat=MEAT, size='١ كيلو', sav=20.00, box=[63.5,34.5,36.5,20]),
 (4,8): dict(name='لحم مكعبات موزه كندوز ١ كيلو', price=569.99, old=589.99, cat=MEAT, size='١ كيلو', sav=20.00, box=[63.5,56,36.5,19]),
 (4,9): dict(name='لحم مكعبات كندوز للخضار ١ كيلو', price=549.99, old=564.99, cat=MEAT, size='١ كيلو', sav=15.00, box=[63.5,75.5,36.5,20]),
 (5,1): dict(name='لحم رقبة ضاني ١ كيلو', price=569.99, old=584.99, cat=MEAT, size='١ كيلو', sav=15.00, box=[0,5,32,31]),
 (5,2): dict(name='دوش ضاني ١ كيلو', price=564.99, old=584.99, cat=MEAT, size='١ كيلو', sav=20.00, box=[32,5,30,31]),
 (5,3): dict(name='فخدة ضاني بالعظم ١ كيلو', price=594.99, old=619.99, cat=MEAT, size='١ كيلو', sav=25.00, box=[0,37,32,29]),
 (5,4): dict(name='كتف ضاني بالعظم ١ كيلو', price=589.99, old=609.99, cat=MEAT, size='١ كيلو', sav=20.00, box=[32,37,30,29]),
 (5,5): dict(name='ممبار مغلف عطيه جاهز للشوى ١ كيس', price=94.99, old=111.99, cat=MEAT, size='١ كيس', sav=17.00, box=[0,67,32,30]),
 (5,6): dict(name='سجق كندوز كلاسيك ١ كيلو', price=494.99, old=499.99, cat=MEAT, size='١ كيلو', sav=None, box=[32,67,30,30]),
 (5,7): dict(name='شيش كباب كندوز متبل ١ كيلو', price=569.99, old=594.99, cat=MEAT, size='١ كيلو', sav=25.00, box=[62,11.5,38,29.5]),
 (5,8): dict(name='شاورما كندوز متبله ١ كيلو', price=569.99, old=589.99, cat=MEAT, size='١ كيلو', sav=20.00, box=[62,41,38,25]),
 (5,9): dict(name='برجر كندوز وسط - كفته شوى - كفته فرن ١ كيلو', price=479.99, old=494.99, cat=MEAT, size='١ كيلو', sav=15.00, box=[62,66,38,31]),
 (6,1): dict(name='أوراك رومي ١ كيلو', price=149.95, old=179.99, cat=MEAT, size='١ كيلو', sav=30.00, box=[0,5,32,31]),
 (6,2): dict(name='ديك رومي ١ كيلو', price=249.99, old=289.99, cat=MEAT, size='١ كيلو', sav=40.00, box=[32,5,30,31]),
 (6,3): dict(name='كبد دجاج شهد ٥٠٠ جرام', price=54.99, old=84.99, cat=MEAT, size='٥٠٠ جرام', sav=30.00, box=[0,37,32,29]),
 (6,4): dict(name='أوراك دجاج شهد ١ كيلو', price=136.99, old=189.99, cat=MEAT, size='١ كيلو', sav=53.00, box=[32,37,30,29]),
 (6,5): dict(name='شيش دجاج شهد ٤٠٠ جرام', price=128.99, old=176.99, cat=MEAT, size='٤٠٠ جرام', sav=48.00, box=[0,67,32,29]),
 (6,6): dict(name='فيليه دجاج شهد ١ كيلو', price=364.99, old=465.99, cat=MEAT, size='١ كيلو', sav=101.00, box=[62,12.5,38,21]),
 (6,7): dict(name='شيش دجاج شهد ١ كيلو', price=319.99, old=438.99, cat=MEAT, size='١ كيلو', sav=119.00, box=[62,33.5,38,19]),
 (6,8): dict(name='دجاجة كاملة شهد ٩٠٠-١٠٠٠ جرام', price=179.99, old=244.99, cat=MEAT, size='٩٠٠-١٠٠٠ جرام', sv=900, sav=65.00, box=[62,53.5,38,13.5]),
 (6,9): dict(name='دجاجة كاملة شهد ١٠٠٠-١١٠٠ جرام', price=194.99, old=263.99, cat=MEAT, size='١٠٠٠-١١٠٠ جرام', sv=1000, upx=194.99, sav=69.00, box=[62,74.5,38,21]),
 (7,1): dict(name='شيش طاووق بالصوص الابيض ١ كيلو', price=279.99, old=349.99, cat=MEAT, size='١ كيلو', sav=70.00, box=[0,5,32,31]),
 (7,2): dict(name='شهد أوراك دجاج ٨٠٠ جرام', price=111.99, old=151.99, cat=MEAT, size='٨٠٠ جرام', sav=40.00, box=[32,5,30,31]),
 (7,3): dict(name='شيش دجاج فريش دهبيه ١ كيلو', price=219.99, old=274.99, cat=MEAT, size='١ كيلو', sav=55.00, box=[0,37,32,29]),
 (7,4): dict(name='أوراك دجاج فريش دهبيه ٤٠٠ جرام', price=104.99, old=124.99, cat=MEAT, size='٤٠٠ جرام', sav=20.00, box=[32,37,30,29]),
 (7,5): dict(name='بط طازج ١ كيلو', price=139.99, old=164.99, cat=MEAT, size='١ كيلو', sav=25.00, box=[0,67,32,29]),
 (7,6): dict(name='دبوس دجاج دهبيه فريش ٤٠٠ جرام', price=134.99, old=159.99, cat=MEAT, size='٤٠٠ جرام', sav=25.00, box=[32,67,30,29]),
 (7,7): dict(name='شاورما دجاج ١ كيلو', price=289.99, old=389.99, cat=MEAT, size='١ كيلو', sav=100.00, box=[62,12.5,38,20]),
 (7,8): dict(name='صدور دجاج بالاعشاب ١ كيلو', price=289.99, old=389.99, cat=MEAT, size='١ كيلو', sav=100.00, box=[62,33.5,38,19.5]),
 (7,9): dict(name='صدور دجاج بلطة التندورى ١ كيلو', price=289.99, old=389.99, cat=MEAT, size='١ كيلو', sav=100.00, box=[62,53,38,20.5]),
 (7,10): dict(name='شيش طاووق بالصوص الاحمر ١ كيلو', price=279.99, old=349.99, cat=MEAT, size='١ كيلو', sav=70.00, box=[62,74,38,21]),
 (9,1): dict(name='سمك قاروص بلحارث ١ كيلو', price=714.99, old=839.99, cat=FISH, size='١ كيلو', sav=125.00, box=[0,5,31,31]),
 (9,2): dict(name='سمك سالمون شرائح ١ كيلو', price=699.95, old=899.99, cat=FISH, size='١ كيلو', sav=200.00, box=[32,5,30,31]),
 (9,3): dict(name='سمك بلطي سوبر ١ كيلو', price=99.99, old=109.99, cat=FISH, size='١ كيلو', sav=10.00, box=[0,37,31,29]),
 (9,4): dict(name='سمك بوري سوبر ١ كيلو', price=274.99, old=289.99, cat=FISH, size='١ كيلو', sav=15.00, box=[32,37,30,29]),
 (9,5): dict(name='سمك قشر بياض ١ كيلو', price=299.99, old=379.99, cat=FISH, size='١ كيلو', sav=80.00, box=[0,67,31,32]),
 (9,6): dict(name='جمبري صغير (٤٠-٦٠) ١ كيلو', price=539.99, old=769.99, cat=FISH, size='١ كيلو', sav=230.00, box=[62,13,38,20.5]),
 (9,7): dict(name='جمبري كبير (٢٠-٣٠) ١ كيلو', price=699.95, old=999.99, cat=FISH, size='١ كيلو', sav=300.00, box=[62,33.5,38,21]),
 (9,8): dict(name='جمبري وسط (٣٠-٤٠) ١ كيلو', price=644.99, old=849.99, cat=FISH, size='١ كيلو', sav=205.00, box=[62,54.5,38,19.5]),
 (9,9): dict(name='سمك دينيس ١ كيلو', price=719.99, old=854.99, cat=FISH, size='١ كيلو', sav=135.00, box=[62,74,38,20]),
 (11,1): dict(name='خس كابوتشا ١ قطعة', price=9.95, old=24.99, cat=PROD, size='١ قطعة', pack=1, sav=15.00, box=[0,5,62,22.6]),
 (11,2): dict(name='تفاح احمر رويال جالا معبأ وزن ١ كيلو', price=96.99, old=110.00, cat=PROD, size='١ كيلو', sav=13.00, box=[0,27.6,62,22.1]),
 (11,3): dict(name='ذرة سكري ٣ قطع', price=59.99, old=69.99, cat=PROD, size='٣ قطع', pack=3, sav=10.00, box=[0,49.7,62,22.3]),
 (11,4): dict(name='مشروم ابيض ٢٠٠ جرام', price=55.99, old=69.99, cat=PROD, size='٢٠٠ جرام', sav=14.00, box=[0,72,62,23.5]),
 (11,5): dict(name='تمر مجدول مترو سعودي جامبو ٥٠٠ جرام', price=199.99, old=299.99, cat=PROD, size='٥٠٠ جرام', sav=100.00, box=[62,13,38,22]),
 (11,6): dict(name='برتقال بصرية شبكة ٢ كيلو', price=34.99, old=64.99, cat=PROD, size='٢ كيلو', sav=30.00, box=[62,35,38,19.3]),
 (11,7): dict(name='فراولة عبوه ١ كيلو', price=54.99, old=69.99, cat=PROD, size='١ كيلو', sav=15.00, box=[62,54.3,38,19.7]),
 (11,8): dict(name='ليمون إيطالي ١ كيلو', price=19.99, old=34.99, cat=PROD, size='١ كيلو', sav=15.00, box=[62,74,38,21]),
 (13,1): dict(name='زيتون اخضر يوناني محشو فلفل احمر - كالاماتا جايت يوناني - كالاماتا اكسترا جامبو يوناني ٢٥٠ جرام', price=100.00, old=138.88, cat=OLIVE, size='٢٥٠ جرام', sav=38.88, note='الكارت بيعدد تلات اصناف زيتون بسعر واحد للعبوة ٢٥٠ جرام — وكلمة بعد «محشو» مش مقروءة فاتشالت', box=[0,5,32,22.8]),
 (13,2): dict(name='زيتون اخضر يوناني مخلل اطلس ٢٥٠ جرام - بالنوى اطلس يوناني ٢٥٠ جرام', price=95.25, old=110.00, cat=OLIVE, size='٢٥٠ جرام', sav=14.75, note='الكارت بيعرض صنفين اطلس (مخلل وبالنوى) بسعر واحد للعبوة ٢٥٠ جرام', box=[33.5,5,32,22.8]),
 (13,3): dict(name='زيتون يوناني كالاماتا كولسال ٢٥٠ جرام', price=107.50, old=136.00, cat=OLIVE, size='٢٥٠ جرام', sav=28.50, box=[67,5,32,22.8]),
 (13,4): dict(name='جبنه ايطالي جرانا بدانو بيراغيني ٢٥٠ جرام', price=275.00, old=300.00, cat=CHZ, size='٢٥٠ جرام', sav=25.00, box=[0,27.8,32,23.5]),
 (13,5): dict(name='زيتون يوناني كالاماتا جامبو ٢٥٠ جرام', price=92.50, old=118.65, cat=OLIVE, size='٢٥٠ جرام', sav=None, note='الشارة المطبوعة ١٦٫١٥ والفرق بين السعرين ٢٦٫١٥ — الشارة اتشالت', box=[33.5,27.8,32,23.5]),
 (13,6): dict(name='زيتون يوناني كالاماتا مخلل اكسترا جامبو ٢٥٠ جرام', price=106.25, old=138.88, cat=OLIVE, size='٢٥٠ جرام', sav=32.65, box=[67,27.8,32,23.5]),
 (13,7): dict(name='جبنه ايطالي جرانا بدانو جراتيجيا ٢٠٠ جرام', price=215.00, old=248.40, cat=CHZ, size='٢٠٠ جرام', sav=33.40, box=[0,51.3,32,23]),
 (13,8): dict(name='جرانا بيراغي جبنه ايطالي شرائح جرانا بدانو ٨٠ جرام', price=70.00, old=98.65, cat=CHZ, size='٨٠ جرام', sav=28.45, box=[33.5,51.3,32,23]),
 (13,9): dict(name='جبنه ايطالي جرانا بدانو بيراغي سناك ١٠٠ جرام', price=110.00, old=124.20, cat=CHZ, size='١٠٠ جرام', sav=14.20, box=[67,51.3,32,23]),
 (13,10): dict(name='بيراغي جبنه ايطالي جرانا بدانو ٢٥٠ جرام', price=222.50, old=239.65, cat=CHZ, size='٢٥٠ جرام', sav=17.15, box=[0,74.3,32,25.2]),
 (13,11): dict(name='جرانا بيراغي جبنه ايطالي مبشورة جرانا بدانو ٥٠ جرام', price=45.00, old=62.60, cat=CHZ, size='٥٠ جرام', sav=17.60, box=[33.5,74.3,32,25.2]),
 (13,12): dict(name='جبنه ايطالي جرانا بدانو لوسبيشيو ٢٥٠ جرام', price=260.00, old=292.15, cat=CHZ, size='٢٥٠ جرام', sav=32.15, box=[67,74.3,32,25.2]),
 (15,1): dict(name='جبنه موتزاريلا طبيعي فرست فارم ١ كيلو', price=199.99, old=239.99, cat=CHZ, size='١ كيلو', sav=40.00, box=[2,5,29.5,19.5]),
 (15,2): dict(name='جبن بادا موتزاريلا ٥٠٠ جرام', price=147.99, old=171.00, cat=CHZ, size='٥٠٠ جرام', sav=23.00, box=[2,24.5,29.5,18.5]),
 (15,3): dict(name='جبن أبيض براميلي - براميلي إسكندراني بالفلفل ٢٥٠ جرام', price=44.99, old=48.75, cat=CHZ, size='٢٥٠ جرام', sav=None, note='الكارت بيعرض صنفين براميلي (أبيض وإسكندراني بالفلفل) بسعر واحد للعبوة ٢٥٠ جرام', box=[2,43,29.5,17.8]),
 (15,4): dict(name='لبنه كيري كريمي أنواع ٢٥٠ جرام', price=31.75, old=40.00, cat=CHZ, size='٢٥٠ جرام', sav=None, box=[2,60.8,29.5,17.8]),
 (15,5): dict(name='سمن الاسكندريه ٧٠٠ جرام', price=413.99, old=474.99, cat='زيوت وسمن', size='٧٠٠ جرام', sav=61.00, box=[2,78.6,29.5,19.8]),
 (15,6): dict(name='مسلي بلدي مترو بقري نقي ٨٠٠ جرام', price=475.50, old=544.99, cat='زيوت وسمن', size='٨٠٠ جرام', sav=69.50, box=[33,5.5,30,19]),
 (15,7): dict(name='جبن رومي شرائح مترو ٤٠٠ جرام', price=125.50, old=149.95, cat=CHZ, size='٤٠٠ جرام', sav=24.45, box=[33,24.5,30,18]),
 (15,8): dict(name='جبن بادا مطبوخة بالقشطة ٥٠٠ جرام', price=206.99, old=235.00, cat=CHZ, size='٥٠٠ جرام', sav=28.00, box=[33,42.5,30,17.5]),
 (15,9): dict(name='جبن قريش ٢٥٠ جرام', price=32.75, old=37.50, cat=CHZ, size='٢٥٠ جرام', sav=None, box=[33,60,30,17.8]),
 (15,10): dict(name='زيتون أخضر جامبو ٥٠٠ جرام', price=42.50, old=50.75, cat=OLIVE, size='٥٠٠ جرام', sav=None, box=[33,78,30,20.5]),
 (15,11): dict(name='زبدة جاموس مترو ٥٠٠ جرام', price=199.99, old=239.99, cat=CHZ, size='٥٠٠ جرام', sav=40.00, box=[66,14,26,31]),
 (15,12): dict(name='زبدة بقري مترو ٥٠٠ جرام', price=185.00, old=227.99, cat=CHZ, size='٥٠٠ جرام', sav=42.99, box=[66,45.5,26,32.5]),
 (15,13): dict(name='جبن أبيض ملح خفيف طبيعي ٢٥٠ جرام', price=52.25, old=60.00, cat=CHZ, size='٢٥٠ جرام', sav=None, box=[66,78.5,26,19]),
 (16,1): dict(name='جبن شيدر نيوزلاندي ٢٥٠ جرام', price=122.50, old=137.50, cat=CHZ, size='٢٥٠ جرام', sav=15.00, box=[3,6,30,22]),
 (16,2): dict(name='جبنه مثلثات لبنيتا ٢٤ قطعه', price=129.95, old=164.99, cat=CHZ, size='٢٤ قطعة', pack=24, sav=35.00, box=[34,6,26.2,22]),
 (16,3): dict(name='جبنه مثلثات لبنيتا ٨ قطعه', price=49.99, old=57.99, cat=CHZ, size='٨ قطع', pack=8, sav=None, box=[60.3,6,29,22]),
 (16,4): dict(name='جبن كيري ٤ قطعة', price=52.99, old=58.99, cat=CHZ, size='٤ قطع', pack=4, sav=None, box=[3,27.5,27,22.5]),
 (16,5): dict(name='جبن للفاش كيري ٢٤ قطعه', price=178.99, old=204.99, cat=CHZ, size='٢٤ قطعة', pack=24, sav=26.00, box=[31,27.5,29.2,22.5]),
 (16,6): dict(name='جبن للفاش كيري ٨ قطعه', price=59.99, old=71.99, cat=CHZ, size='٨ قطع', pack=8, sav=12.00, box=[60.3,27.5,30.7,21.8]),
 (16,7): dict(name='لبنه كريميه كيري ١٠٠ جرام', price=69.99, old=84.99, cat=CHZ, size='١٠٠ جرام', sav=15.00, box=[1,50.5,25.5,23.8]),
 (16,8): dict(name='جبن كيري كريمي ساندو ٥٠٠ جرام', price=296.99, old=344.99, cat=CHZ, size='٥٠٠ جرام', sav=48.00, box=[26.5,50.5,24.5,23.8]),
 (16,9): dict(name='جبن كيري كريمي ساندو ١٠٠ جرام', price=97.99, old=114.99, cat=CHZ, size='١٠٠ جرام', sav=17.00, box=[51.5,50.5,20.5,23.8]),
 (16,10): dict(name='جبن كيري ١٢ قطعة', price=145.99, old=165.00, cat=CHZ, size='١٢ قطعة', pack=12, sav=19.00, box=[72,50.5,25,23.8]),
 (16,11): dict(name='جبن شيدر أفانتي أنواع ٢٥٠ جرام', price=77.50, old=99.50, cat=CHZ, size='٢٥٠ جرام', sav=22.00, box=[1,74.5,25.5,23]),
 (16,12): dict(name='جبن ماينز ريكفورد مثلث ١٠٠ جرام', price=104.99, old=119.99, cat=CHZ, size='١٠٠ جرام', sav=15.00, box=[26.5,74.5,24.5,23]),
 (16,13): dict(name='جبن فريقو إيدام ٢٥٠ جرام', price=150.00, old=190.00, cat=CHZ, size='٢٥٠ جرام', sav=40.00, box=[51.5,74.5,20.5,23]),
 (16,14): dict(name='لبنه كريميه كيري ٥٠٠ جرام', price=216.99, old=251.99, cat=CHZ, size='٥٠٠ جرام', sav=35.00, box=[72,74.5,25,23]),
 (17,1): dict(name='جبن شيدر أحمر ٢٥٠ جرام', price=125.00, old=204.25, cat=CHZ, size='٢٥٠ جرام', sav=79.25, box=[3,6,30,23]),
 (17,2): dict(name='جبن افانتي شيدر - فلمنك - جودة شرائح طبيعي ١٠٠ جرام', price=86.99, old=104.99, cat=CHZ, size='١٠٠ جرام', sav=18.00, box=[34,6,26.2,23]),
 (17,3): dict(name='جبن افانتي شيدر شرائح أنواع ١٠٠ جرام', price=65.99, old=83.99, cat=CHZ, size='١٠٠ جرام', sav=18.00, box=[60.3,6,30.7,23]),
 (17,4): dict(name='جبن جرانا بدانو ٢٥٠ جرام', price=298.75, old=352.50, cat=CHZ, size='٢٥٠ جرام', sav=53.75, box=[3,27.5,30,21.8]),
 (17,5): dict(name='جبن إمنتال فرنساوي ٢٥٠ جرام', price=200.00, old=243.75, cat=CHZ, size='٢٥٠ جرام', sav=43.75, box=[34,27.5,26.2,21.8]),
 (17,6): dict(name='جبن كاونتي تشويز ميلد شيدر ابيض ٢٥٠ جرام', price=116.25, old=162.75, cat=CHZ, size='٢٥٠ جرام', sav=46.50, box=[60.3,27.5,29,22.5]),
 (17,7): dict(name='زبدة روتانا غير مملحة ١٠٠ جرام', price=9.99, old=13.99, cat=CHZ, size='١٠٠ جرام', sav=None, box=[5,49.3,23,25.9]),
 (17,8): dict(name='زبده فيرن ١ كيلو', price=150.00, old=182.99, cat=CHZ, size='١ كيلو', sav=32.99, box=[28.5,49.3,23,25.9]),
 (17,9): dict(name='جبن جودة سادة ٢٥٠ جرام', price=131.25, old=162.50, cat=CHZ, size='٢٥٠ جرام', sav=31.25, box=[52,49.3,21.5,25.9]),
 (17,10): dict(name='جبن بارميجانو ريجانو ٢٥٠ جرام', price=467.50, old=600.00, cat=CHZ, size='٢٥٠ جرام', sav=132.50, box=[73.5,49.3,23,25.9]),
 (17,11): dict(name='جبن أبيض رودس ٥٠٠ جرام', price=64.99, old=71.99, cat=CHZ, size='٥٠٠ جرام', sav=None, box=[5,75.5,23,22]),
 (17,12): dict(name='جبن دومتي موتزاريلا طبيعي جولد ٢٨٠ جرام', price=134.99, old=152.99, cat=CHZ, size='٢٨٠ جرام', sav=18.00, box=[28.5,75.5,23,22]),
 (17,13): dict(name='ليمون مخلل بالعصفر ٢٥٠ جرام', price=20.00, old=23.75, cat=OLIVE, size='٢٥٠ جرام', sav=None, box=[52,75.5,21.5,22]),
 (17,14): dict(name='زيتون اخضر شرائح ٢٥٠ جرام', price=50.00, old=58.75, cat=OLIVE, size='٢٥٠ جرام', sav=None, box=[73.5,75.5,23,22]),
    # ---- p18 ----
    (18,1): dict(name='جبن مطبوخة كاريبي بالشيدر - قشطه - رومي كوب ٥٠٠ جرام', price=129.99, old=159.99, sav=30.00, cat=CHZ, size='٥٠٠ جرام', box=[4.8,6.5,29.5,20]),
    (18,2): dict(name='جبن رودس أنواع ٥٠٠ جرام', price=64.99, old=72.50, cat=CHZ, size='٥٠٠ جرام', box=[35,6.5,24.5,20]),
    (18,3): dict(name='جبن بلو ريفر شرائح شيدر - مدخن - بالفلفل الحار', price=138.99, old=153.99, sav=15.00, cat=CHZ, note='مكتوب على العلبة 10 شرائح', box=[67,15.9,27,31.8]),
    (18,4): dict(name='جبن أبيض بوبوليس دبل كريم ٤٥٠ جرام', price=109.99, old=139.99, sav=30.00, cat=CHZ, size='٤٥٠ جرام', box=[4.8,29,29.5,20.5]),
    (18,5): dict(name='جبن المراعي مربعات ٢٤ قطعه', price=199.99, old=234.99, sav=35.00, cat=CHZ, pack=24, box=[35,29,24.5,20.5]),
    (18,6): dict(name='جبن مربعات باندا جورميه ٨ قطعة', price=79.99, old=94.99, sav=15.00, cat=CHZ, pack=8, box=[5,51,28.5,22.5]),
    (18,7): dict(name='جبن مربعات باندا جورميه ٦ قطعة', price=59.99, old=69.99, sav=10.00, cat=CHZ, pack=6, box=[34,51,26,22.5]),
    (18,8): dict(name='جبن أبيض بوبوليس أنواع ٤٥٠ جرام', price=90.00, old=134.99, sav=44.99, cat=CHZ, size='٤٥٠ جرام', box=[63,51,32,22.5]),
    (18,9): dict(name='كريمة الخفق - الطهي المراعي ١ لتر', price=239.99, old=272.99, sav=33.00, cat=CHZ, size='١ لتر', box=[5,73.5,21.5,23.5]),
    (18,10): dict(name='جبن أبيض عبور لاند فيتا طبيعي جولد ٥٠٠ جرام', price=42.99, old=51.99, sav=9.00, cat=CHZ, size='٥٠٠ جرام', box=[26.6,73.5,17,23.5]),
    (18,11): dict(name='جبن أبيض افانتي تتراباك فيتا طبيعي ٥٠٠ جرام', price=74.99, old=109.99, sav=35.00, cat=CHZ, size='٥٠٠ جرام', box=[46,73.5,22.4,23.5]),
    (18,12): dict(name='جبن قالي شرائح للبرجر ١٧٠ جرام', price=124.99, old=139.99, sav=15.00, cat=CHZ, size='١٧٠ جرام', box=[68.5,73.5,23.5,23.5]),

    # ---- p20 ----
    (20,1): dict(name='خبز مترو ميني بيتي بان ١٠ قطعه معبأ', price=24.99, old=39.95, sav=14.95, cat=BAK, pack=10, box=[4.9,7.5,28.5,15.5]),
    (20,2): dict(name='كرواسون مترو سادة ١ قطعه', price=14.95, old=31.50, sav=16.55, cat=BAK, box=[4.9,23.5,28.5,17.5]),
    (20,3): dict(name='هاف باجيت ابيض فرنسي مترو ١٠٠ جرام ١ قطعه', price=9.99, old=24.50, sav=14.50, cat=BAK, size='١٠٠ جرام', box=[4.9,41.5,28.5,19]),
    (20,4): dict(name='هاف باجيت بني مترو ١ قطعه', price=14.95, old=24.50, sav=9.55, cat=BAK, box=[4.9,60.5,28.5,18]),
    (20,5): dict(name='خبز مترو ميني فينو جبه كامله ١٠ قطع معبأ', price=38.99, old=49.95, sav=10.95, cat=BAK, pack=10, box=[4.9,79,28.5,17.5]),
    (20,6): dict(name='خبز مترو بيتي بان ٤ قطع معبأ', price=24.99, old=36.75, sav=11.75, cat=BAK, pack=4, box=[35,7.5,27,15.5]),
    (20,7): dict(name='خبز مترو ميني بيتي بان جبه كامله ١٠ قطعه معبا', price=34.99, old=52.50, sav=17.50, cat=BAK, pack=10, box=[35,23.5,27,17.5]),
    (20,8): dict(name='خبز مترو بيتي بان لارج ١ قطعه', price=19.99, old=34.95, sav=14.95, cat=BAK, box=[35,41.5,27,17.5]),
    (20,9): dict(name='توست ابيض مترو ١ قطعه', price=39.99, old=44.95, cat=BAK, box=[35,59,27,19.5]),
    (20,10): dict(name='باجيت بني مترو ١ قطعه', price=24.95, old=34.95, sav=10.00, cat=BAK, box=[35,79,27,17.5]),
    (20,11): dict(name='خبز مترو بيتي بان جبه كامله ٤ قطع معبأ', price=29.99, old=53.50, sav=23.50, cat=BAK, pack=4, box=[64,14.5,30,19]),
    (20,12): dict(name='خبز مترو بلز برجر ابيض ٨ قطع معبأ', price=39.99, old=58.95, sav=18.95, cat=BAK, pack=8, box=[64,35.2,30,21.5]),
    (20,13): dict(name='كرواسون مترو بالجبنه والزعتر المدخل ١ قطعه', price=34.95, old=57.75, sav=22.80, cat=BAK, box=[64,55.5,30,17.5]),
    (20,14): dict(name='باجيت ابيض فرنسي مترو ٩٠ جرام ١ قطعه', price=14.95, old=34.99, sav=20.00, cat=BAK, size='٩٠ جرام', box=[64,76,30,20.5]),

    # ---- p21 ----
    (21,1): dict(name='خبز مترو برجر جبه كامله ٦ قطع معبأ', price=39.95, old=44.95, cat=BAK, pack=6, box=[4.9,6.5,28.5,17.5]),
    (21,2): dict(name='خبز مترو فينو جبه كامله ٤ قطع معبأ', price=39.95, old=44.95, cat=BAK, pack=4, box=[35,6.5,27,17.5]),
    (21,3): dict(name='كرواسون مترو جبنه فيلادلفيا - زعتر ١ قطعه', price=20.00, old=39.90, sav=19.90, cat=BAK, box=[4.9,24.5,28.5,18]),
    (21,4): dict(name='توست مترو جبه كامله بني ١ قطعه', price=49.95, old=59.95, sav=10.00, cat=BAK, box=[35,24.5,27,18]),
    (21,5): dict(name='بقسماط سادة مترو ٤٠٠ جرام عليه', price=45.00, old=59.85, sav=14.85, cat=BAK, size='٤٠٠ جرام', box=[4.9,43,28.5,17]),
    (21,6): dict(name='مينين سادة مترو ٦٠٠ جرام ١ عليه', price=100.00, old=104.95, cat=BAK, size='٦٠٠ جرام', box=[35,43,27,17]),
    (21,7): dict(name='ميني بيتزا خضار - هوت دوج مترو ١ قطعه', price=14.99, old=17.50, cat=BAK, box=[4.9,61.5,28.5,16.5]),
    (21,8): dict(name='بقسماط بالسمسم مترو ٤٠٠ جرام عليه', price=60.00, old=79.80, sav=19.80, cat=BAK, size='٤٠٠ جرام', box=[35,61.5,27,16.5]),
    (21,9): dict(name='دونتس شيكولاته بيضاء مترو ١ قطعه', price=25.00, old=33.60, cat=BAK, box=[7.5,78.5,17,18]),
    (21,10): dict(name='مينين عجوه مترو ٦٠٠ جرام ١ عليه', price=100.00, old=124.95, sav=24.95, cat=BAK, size='٦٠٠ جرام', box=[26.5,78.5,17,18]),
    (21,11): dict(name='ميني بيتزا مترو بالدجاج والتومية ١ قطعه', price=14.99, old=21.95, cat=BAK, box=[47.5,78.5,18,18]),
    (21,12): dict(name='فطير مشلتت كبير مترو ١ قطعه', price=95.00, old=121.50, sav=26.50, cat=BAK, box=[64,14,30,19]),
    (21,13): dict(name='كرواسون شيكولاته مترو ١ قطعه', price=25.00, old=52.95, sav=27.95, cat=BAK, box=[64,35,30,23]),
    (21,14): dict(name='كرواسون مترو بسطرمه ١ قطعه', price=35.00, old=68.25, sav=33.25, cat=BAK, box=[64,58,30,18]),
    (21,15): dict(name='باتون ساليه مترو سمسم وجهه البركه ٥٠٠ جرام', price=100.00, old=128.75, sav=28.75, cat=BAK, size='٥٠٠ جرام', box=[64,76,30,17.5]),

    # ---- p22 ----
    (22,1): dict(name='مافن مترو ماربل - سودانى - كوش - جلاكسى ١ قطعه', price=29.95, old=44.95, sav=15.00, cat=BAK, box=[4.5,6.5,28,16.5]),
    (22,2): dict(name='كيك مترو فادج شيكولاته ١ قطعه', price=29.99, old=37.95, cat=BAK, box=[4.5,25,28,17]),
    (22,3): dict(name='ساندوتش مترو حب مارين', price=74.99, old=95.50, sav=20.50, cat=BAK, box=[4.5,43,28,16.5]),
    (22,4): dict(name='حواوشي عادى - سيباسى ١ قطعه', price=69.75, old=99.99, sav=30.25, cat=BAK, box=[4.5,61.5,28,17]),
    (22,5): dict(name='سمبوسك مجمده بالجبنه مترو ٤٠٠ جرام', price=139.95, old=199.50, sav=59.55, cat=BAK, size='٤٠٠ جرام', box=[4.5,80,28,17]),
    (22,6): dict(name='مافن مترو شيكولاته - فانيليا ١ قطعه', price=14.99, old=23.50, cat=BAK, box=[34.5,6.5,26.5,14.5]),
    (22,7): dict(name='دانش خبز مترو ١ قطعه', price=24.99, old=34.95, sav=9.95, cat=BAK, box=[34.5,25,26.5,16.5]),
    (22,8): dict(name='إكلير شيكولاته مترو ١ قطعه', price=39.99, old=49.50, sav=9.50, cat=BAK, box=[34.5,43,26.5,16.5]),
    (22,9): dict(name='ساندوتش مترو روست بيف', price=129.95, old=162.75, sav=32.80, cat=BAK, box=[34.5,61.5,26.5,17]),
    (22,10): dict(name='سمبوسك مجمده باللحمه مترو ٤٠٠ جرام', price=169.95, old=235.20, sav=65.25, cat=BAK, size='٤٠٠ جرام', box=[34.5,80,26.5,17]),
    (22,11): dict(name='كوكتيل شوكولاتة شيبس مترو ٧٥ جرام', price=59.99, old=77.95, sav=17.95, cat=BAK, size='٧٥ جرام', box=[64,15,30,19]),
    (22,12): dict(name='انجليزى كيك فانيليا - شيكولاته - مربل - برتقال مترو', price=119.99, old=137.95, sav=17.95, cat=BAK, box=[64,34.5,30,21]),
    (22,13): dict(name='ساندوتش مترو تركي مدخن بالجبنه', price=74.99, old=97.95, sav=22.95, cat=BAK, box=[64,55.8,30,17.2]),
    (22,14): dict(name='ساندوتش مترو تونه بالذرة', price=99.00, old=133.95, sav=34.95, cat=BAK, box=[64,75.5,30,17.5]),

}

AR_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
def unit_calc(size, price):
    if not size: return None, None, None, None, None
    t = size.translate(AR_DIGITS).replace('٫', '.').strip()
    m = re.match(r'^([0-9.]+)\s*(كجم|كيلو|جرام|جم|لتر|مل)$', t)
    if not m: return None, None, None, None, None
    v = float(m.group(1)); u = m.group(2)
    if u in ('كجم', 'كيلو'): val, su, basis, ut = v, 'kg', 'كجم', 'وزن'
    elif u in ('جم', 'جرام'): val, su, basis, ut = v, 'g', 'كجم', 'وزن'
    elif u == 'لتر': val, su, basis, ut = v, 'l', 'لتر', 'حجم'
    else: val, su, basis, ut = v, 'ml', 'لتر', 'حجم'
    base = val/1000.0 if su in ('g', 'ml') else val
    return v, su, basis, ut, round(price/base, 2)

def build():
    out = []
    for (page, idx) in sorted(P):
        d = P[(page, idx)]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = d['name']
        r['price'] = float(d['price']); r['oldPrice'] = float(d['old']) if d.get('old') else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = d['cat']; r['image'] = ''
        r['size'] = d.get('size',''); r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = d['box']; r['pageNo'] = page; r['srcWeb'] = URL
        r['id'] = 'metro-nys-p%02d-%02d' % (page, idx)
        r['flyer'] = 'new-year-savings'; r['namePrinted'] = ''
        r['printedDiscount'] = d.get('pdisc')
        r['printedSavings'] = d.get('sav')
        r['sizeNote'] = d.get('note')
        r['packCount'] = d.get('pack')
        sv, su, ub, ut, up = unit_calc(d.get('size',''), d['price'])
        r['sizeValue'] = sv; r['sizeUnit'] = su; r['unitBasis'] = ub; r['unitType'] = ut
        r['unitPrice'] = up
        if d.get('sv') is not None:
            # مدى مطبوع (٩٠٠-١٠٠٠ جرام): sizeValue = أصغر رقم، من غير سعر وحدة
            r['sizeValue'] = float(d['sv']); r['sizeUnit'] = 'g'
            r['unitBasis'] = ''; r['unitType'] = ''; r['unitPrice'] = None
            if d.get('upx') is not None:
                r['unitPrice'] = float(d['upx']); r['unitBasis'] = 'كجم'; r['unitType'] = 'وزن'
        r['discountCalc'] = round((d['old'] - d['price']) * 100.0 / d['old'], 1) if d.get('old') else None
        out.append(r)
    return out

if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id','')).startswith('metro-nys-')] + rows
        open(p,'w',encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',',':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
        for r in rows: print(r['id'], r['name'], r['price'], r['oldPrice'], r['unitPrice'], r['printedSavings'])
