import { CONFIG } from '../config.js';

export const DICT = {
  ar: {
    appName: CONFIG.appNameAr, tagline: '', site_title: 'أوفر | Awfar',
    nav_offers: 'العروض', nav_cosmetics: 'الجمال', nav_magazines: 'المجلات', nav_clothes: 'ملابس', nav_compare: 'قارن', nav_cart: 'السلة',
    search: 'ابحث عن منتج...', all_stores: 'الكل',
    store_no_offers: 'لا تتوفر عروض حاليًا', all_cats: 'كل الأقسام',
    disc_any: 'أي خصم', disc_n: 'خصم {n} فأكثر', max_price: 'أقصى سعر', only_unit: 'له سعر وحدة فقط',
    sort: 'الترتيب', sort_ending: 'الأقرب على الانتهاء', sort_discount: 'الأعلى خصمًا', sort_price_asc: 'الأرخص', sort_price_desc: 'الأغلى', sort_unit: 'أرخص سعر وحدة', sort_name: 'الاسم',
    refresh: 'تحديث', refreshing: 'جارٍ التحديث...', last_update: 'آخر تحديث', from_cache: 'يعرض آخر نسخة محفوظة لأن المصدر غير متاح الآن.',
    load_fail: 'تعذر تحميل العروض ولا توجد نسخة محفوظة. تحقق من الإنترنت ثم اضغط تحديث.',
    count_offers: '{n} عرض', show_more: 'عرض المزيد', no_results: 'لا توجد نتائج مطابقة.',
    did_you_mean: 'هل تقصد:', sugg_stores: 'متاجر قريبة:', sugg_cats: 'أقسام قريبة:',
    sugg_none: 'مفيش منتج بالاسم ده. جرّب كلمة أقصر أو ابحث باسم المتجر.',
    add: 'أضف للسلة', in_cart: 'في السلة', source: 'المصدر', source_unavailable: 'المصدر غير متاح',
    also_at: 'متوفر أيضًا في', date_unknown: 'تاريخ الانتهاء غير معلن', until_stock: 'حتى نفاد الكمية', until: 'حتى {d}', daily: 'عروض يومية متغيرة',
    terms_head: 'شروط العرض',
    unit_price: 'سعر الوحدة', unit_unknown: 'غير معروفة', unit_est: 'تقديري', per: 'لكل', currency: 'ج.م', dash: '—', save: 'وفّر', off: 'خصم',
    old_price_missing: 'السعر السابق غير متوفر', old_price_missing_short: 'السعر السابق غير متوفر', no_photo: 'بدون صورة',
    printed_pct_mismatch: 'ملحوظة: الخصم الموضح على المجلة {printed}٪ غير مطابق، والنسبة الحقيقية {real}٪.',
    clothes_title: 'قسم الملابس', clothes_hint: 'هذا القسم يحتوي آلاف العروض ويُحمّل عند طلبه فقط.', clothes_show: 'عرض عروض الملابس',
    cosm_title: 'الصحة والجمال',
    cmp_title: 'قارن بين المتاجر', cmp_hint: 'اكتب اسم منتج (مثل: زيت، سكر، أرز) لترى أرخص سعر وحدة بين المتاجر. تُقارن العروض ذات وحدة القياس نفسها فقط.',
    cmp_col_store: 'المتجر', cmp_col_qty: 'الكمية', cmp_col_piece: 'سعر القطعة', cmp_col_litre: 'سعر اللتر', cmp_col_price: 'السعر', cmp_col_save: 'التوفير', cmp_unknown: 'غير معروفة',
    cmp_basis: 'الوحدة', cmp_cheapest: 'الأرخص', cmp_uncomparable: 'لا يمكن مقارنتها (بلا حجم أو سعر وحدة)',
    cart_title: 'سلتي', cart_empty: 'السلة فارغة. أضف عروضًا من الصفحة الرئيسية.', cart_total: 'الإجمالي', cart_saving: 'توفيرك', cart_clear: 'تفريغ السلة', cart_clear_q: 'هل تريد إفراغ السلة من كل المنتجات اللي فيها حاليًا؟', cart_clear_ok: 'نعم، أفرغ السلة',
    expired_item: 'انتهى العرض (غير محسوب)', cart_ended_card: 'العرض ده انتهى خلاص', cart_ended_total: 'إجمالي العروض المنتهية: {x} — مش محسوب', cart_remove_it: 'شيله', cart_remove_ended: 'امسح العروض المنتهية كلها', cart_all_ended: 'كله منتهي', cart_dropped: 'شيلنا {n} عروض انتهت من سلتك.', cart_dropped_1: 'شيلنا عرض واحد انتهى من سلتك.', cart_dropped_2: 'شيلنا عرضين انتهوا من سلتك.', cart_soon: 'آخر يوم للعرض', store_site: 'الموقع', store_phone: 'الهاتف', store_delivery: 'التوصيل', unavailable: 'غير متاح',
    cart_local_note: 'سلتك على هذا الجهاز لحد ما تسجّل الدخول، وبعدها بتتزامن مع حسابك.',
    guest_gate_title: 'سجّل دخولك الأول',
    guest_gate_body: 'عشان تضيف للسلة وتستخدم كل مميزات أوفر، اعمل حساب مجاني أو سجّل دخولك.',
    guest_gate_toast: 'سجّل دخولك عشان تضيف للسلة.',
    cancel: 'إلغاء',
    share_title: 'شارك العرض', a_share: 'مشاركة', a_report: 'بلّغ عن سعر غلط',
    share_whatsapp: 'واتساب', share_facebook: 'فيسبوك', share_copy: 'نسخ الرابط', share_more: 'مشاركة في تطبيق تاني',
    share_copied: 'الرابط اتنسخ، ابعته لأي حد.', share_copy_failed: 'مش قادر أنسخ الرابط هنا. استخدم زرار المشاركة بتاع الموبايل.',
    login: 'تسجيل الدخول', logout: 'خروج', signup: 'إنشاء حساب', name: 'الاسم', email: 'البريد الإلكتروني', password: 'كلمة المرور',
    phone_opt: 'رقم الموبايل أو واتس آب (اختياري)', forgot: 'نسيت كلمة السر؟', have_account: 'لدي حساب', no_account: 'ليس لدي حساب',
    send_reset: 'أرسل رابط الاسترجاع', reset_sent: 'إن كان البريد مسجلًا فسيصلك رابط لإعادة تعيين كلمة السر.',
    new_password: 'كلمة المرور الجديدة', save_password: 'حفظ كلمة المرور', password_updated: 'تم تغيير كلمة المرور.',
    err_name: 'اكتب اسمك.', err_email: 'اكتب بريدًا صحيحًا.', err_password: 'كلمة المرور 8 أحرف على الأقل.', err_phone: 'رقم الموبايل غير صحيح (مثال: 01012345678).',
    err_login: 'البريد أو كلمة المرور غير صحيحة.', err_generic: 'حدث خطأ. حاول مرة أخرى.', err_rate_limit: 'استنى دقيقة وجرّب تاني.', email_typo: 'الإيميل شكله فيه غلطة — قصدك {d}؟', err_exists: 'هذا البريد مسجل بالفعل. جرّب تسجيل الدخول.',
    check_email: 'تم إنشاء الحساب. راجع بريدك لتأكيده ثم سجّل الدخول.',
    auth_disabled: 'الحسابات مش متاحة دلوقتي. جرّب تاني بعد شوية.',
    auth_down: 'المزامنة متوقفة مؤقتًا. سلتك محفوظة على جهازك والعروض تعمل كالمعتاد.',
    hello: 'أهلًا {n}', synced: 'تمت مزامنة السلة', close: 'إغلاق', lang: 'English', theme: 'الوضع',
    guide_menu: 'تثبيت التطبيق والإشعارات', guide_title: 'تثبيت التطبيق والإشعارات', install_banner_title: 'ثبّت أوفر على موبايلك', install_banner_body: 'أسرع في الفتح، والإشعارات بعد التثبيت.', install_banner_body_short: 'أسرع في الفتح', install_banner_btn: 'ثبّت التطبيق', ib_later: 'لاحقًا', install_short: 'ثبّت', install_banner_strip: 'ثبّت أوفر على موبايلك', guide_title_ios: 'التثبيت على الآيفون', guide_title_android: 'التثبيت على أندرويد', done: 'تمام', guide_ios: 'آيفون (Safari فقط)', guide_android: 'أندرويد (Chrome)', guide_installed: 'التطبيق مثبّت بالفعل', guide_yours: 'جهازك', list_sep: '، ', menu_notif: 'الإشعارات', notif_title: 'الإشعارات', notif_empty: 'مفيش إشعارات لسه. أول ما يوصل إشعار هيظهر هنا.', notif_clear: 'مسح الكل', notif_clear_read: 'مسح المقروءة', no_current_offers: 'لا يوجد عروض حاليا', no_magazine_available: 'لم يتوفر مجلة حاليًا', no_magazine: 'عروض بدون مجلة', notif_line: 'هتوصلك إشعار لما ينزل عرض جديد، وكمان لما ينزل كود أو خصم جديد في أوفر بلس', notif_unsupported: 'المتصفح ده مش بيدعم الإشعارات.', notif_needs_install: 'على الآيفون لازم تثبّت الموقع على الشاشة الرئيسية أولًا', notif_open_guide: 'طريقة التثبيت', notif_denied: 'الإشعارات محظورة لهذا الموقع. لتفعيلها: افتح إعدادات المتصفح أو الموبايل، اختر إعدادات الموقع أو الإشعارات، واسمح لأوفر، ثم ارجع هنا.', notif_enable: 'تفعيل الإشعارات', notif_settings: 'إعدادات الإشعارات', plus_clothes: '{n} عرض إضافي في الملابس', count_groups: '{n} مجموعة', retry: 'إعادة المحاولة', captcha_continue: 'المتابعة من غير التحقق', captcha_skipped: 'التحقق الأمني مش بيتحمّل على الشبكة دي — هنحاول تاني.', fav_title: 'المفضلة', fav_empty: 'مفيش عروض في المفضلة لسه. اضغط على القلب في أي عرض يعجبك وهتلاقيه هنا.', fav_browse: 'اتفرج على العروض', fav_count: 'المفضلة ({n})', fav_added: 'اتضاف للمفضلة', fav_removed: 'اتشال من المفضلة', a_fav: 'أضف للمفضلة', a_unfav: 'شيل من المفضلة', login_title: 'تسجيل الدخول', notif_on: 'الإشعارات مفعّلة', notif_disable: 'إيقاف', notif_all: 'كل المحلات', notif_choose: 'محلات أختارها', notif_clothes_hint: 'محلات الملابس بتنزّل عروض كتير، فهي غير مختارة في البداية.', notif_pick_one: 'اختر محلًا واحدًا على الأقل.', notif_max: 'الحد الأقصى 40 محلًا.', notif_stores: 'المحلات', guide_intro: 'ثبّت أوفر على موبايلك عشان توصلك العروض بسرعة', guide_install_now: 'جهازك بيسمح بالتثبيت من هنا على طول، من غير خطوات.',
    g_ios1: 'افتح الموقع في Safari.', g_ios2: 'اضغط زر المشاركة (المربع والسهم).', g_ios3: 'اختر «إضافة إلى الشاشة الرئيسية» ثم «إضافة».', g_ios4: 'افتح أوفر من الأيقونة الجديدة.', g_ios5: 'للإشعارات: فعّلها من داخل التطبيق (تحتاج iOS 16.4 أو أحدث).',
    g_and1: 'اضغط ⋮ أعلى المتصفح.', g_and2: 'اختر «تثبيت التطبيق» أو «إضافة إلى الشاشة الرئيسية».', g_and3: 'أكّد.', g_and4: 'للإشعارات: اسمح بالإشعارات عند الطلب.', guide_push_note: 'الإشعارات شغّالة. فعّلها من هنا.',
    install: 'تثبيت التطبيق', offline_ready: 'جاهز للعمل دون إنترنت',
    expired_hidden: 'تم إخفاء {n} عرضًا منتهيًا.',
    lbl_store: 'المتجر', lbl_cat: 'القسم', lbl_disc: 'الخصم',
    filters: 'الفلاتر', filters_title: 'تصفية العروض', apply: 'عرض النتائج', clear_filters: 'مسح الكل', menu: 'القائمة', account: 'حسابي', profile_save: 'حفظ', saved: 'تم الحفظ',
    back: 'رجوع', product_details: 'تفاصيل المنتج', similar_other: 'نفس المنتج أو مشابه في عروض أخرى', similar_other_size: 'عروض مشابهة', same_product_sizes: 'أحجام تانية لنفس المنتج', more_in_category: 'اقتراحات من نفس القسم',
    stores_1: 'متوفر في متجر واحد', stores_2: 'متوفر في متجرين', stores_n: 'متوفر في {n} متاجر', stores_many: 'متوفر في {n} متجرًا', saves_vs_max: 'وفّر {x} مقارنة بأغلى متجر', cheapest: 'الأرخص', view_products: 'نفس المنتج', view_units: 'سعر الوحدة',
    offers_matching: 'عروض مطابقة', cmp_none: 'لا توجد منتجات متطابقة في أكثر من متجر لهذا البحث.', cmp_only_one: 'هذا المنتج موجود في متجر واحد فقط حاليًا.', cmp_for: 'مقارنة: {n}', unit_sort_hint: 'اختر وحدة قياس لترتيب سعر الوحدة',
    nav_codes: 'أوفر بلس', codes_title: 'أوفر بلس', codes_updated: 'آخر تحديث', codes_best: 'الأفضل', codes_type_code: 'كود', codes_type_cashback: 'كاشباك', codes_type_discount: 'خصم', codes_type_installment: 'تقسيط', codes_cards: 'البطاقات', codes_source: 'المصدر', codes_source_aria: 'المصدر: {n}',
    codes_verified: 'موثّق', codes_unverified: 'غير موثّق', codes_howto: 'طريقة الاستخدام', codes_terms: 'الشروط', codes_valid: 'الصلاحية', codes_valid_range: 'من {a} إلى {b}', codes_unstated: 'غير مذكور',
    codes_copy: 'نسخ', codes_copied: 'تم النسخ', codes_copy_fail: 'تعذّر النسخ، انسخ الكود يدوياً',
    codes_empty_brand: 'لا توجد عروض متاحة لهذا المتجر في أوفر بلس حالياً', codes_months: 'التقسيط على {n} شهور', codes_interest_free: 'بدون فوائد', codes_interest: 'بفوائد', codes_min: 'الحد الأدنى {v}', codes_min_unstated: 'الحد الأدنى: غير مذكور', codes_cap: 'بحد أقصى {v}', codes_applies: 'ينطبق على', codes_filter_all: 'الكل', codes_filter_code: 'كود', codes_filter_installment: 'تقسيط', codes_filter_discount: 'خصم', codes_filter_cashback: 'كاشباك', codes_empty_all: 'لا توجد عروض متاحة في أوفر بلس حالياً',
    search_magazines: 'ابحث عن مجلة...', fs_filter: 'التصفية', fs_unit: 'سعر الوحدة', fs_sort: 'الترتيب',
    open_magazine: 'افتح المجلة كاملة', store_branches: 'الفروع', store_map: 'الموقع على الخريطة', store_delivery_phone: 'رقم التوصيل', mag_items: 'عروض المجلة', prev_page: 'الصفحة السابقة', next_page: 'الصفحة التالية', page_x_of_y: 'صفحة {x} من {y}',
    captcha_needed: 'أكمل التحقق أعلاه (لست روبوتًا) لتفعيل الزر.', err_captcha: 'حصلت مشكلة في التحقق الأمني. جرّب تاني بعد لحظة.', captcha_load_failed: 'تعذّر تحميل التحقق الأمني. تأكد من الاتصال ثم أعد المحاولة.',
    account_created: 'تم إنشاء الحساب', logged_in: 'تم تسجيل الدخول',
    source_none: 'لا يوجد مصدر متاح لهذا العرض من {s} حاليًا.', source_failed: 'تعذّر فتح المصدر الآن، حاول لاحقًا.',
    magazines_title: 'المجلات', pages_stores: 'كل المتاجر', pages_magazines: 'المجلات', pages_plus: 'أوفر بلس', pages_label: 'صفحات أوفر', editions_title: 'إصدارات المجلات', dates_unavailable: 'التواريخ غير متاحة', ed_from_to: 'من {a} إلى {b}', ed_from: 'من {a}', pages_n: '{n} صفحة', search_in_store: 'ابحث داخل المجلة...', flyer_full: 'المجلة كاملة', flyer_open_full: 'افتح المجلة كاملة', unit_piece: 'سعر القطعة: {v}', unit_piece_lbl: 'سعر القطعة', unit_pack_lbl: 'باكيت', unit_pack: 'سعر الباكيت: {v}', unit_kg_lbl: 'سعر الكيلو', unit_litre_lbl: 'سعر اللتر', unit_kg: 'سعر الكيلو: {v}', unit_litre: 'سعر اللتر: {v}', unit_kg_approx: 'سعر الكيلو: {v} (على أساس السعة الكلية)', unit_litre_approx: 'سعر اللتر: {v} (على أساس السعة الكلية)', starts_on: 'يبدأ {d}', cmp_diff_badge: 'كمية مختلفة — خارج المقارنة', cmp_unk_badge: 'كمية غير معروفة — خارج المقارنة', qty_pieces: '{n} قطع', cmp_qty: 'الكمية: {q}', flyer_zoom: 'تكبير العرض', flyer_page: 'صفحة {n}',
    nearby: 'الأقرب إليك', use_location: 'استخدم موقعي', loc_denied: 'لم يتم السماح بالموقع. يمكنك تفعيله من إعدادات المتصفح.', loc_unavailable: 'تعذر تحديد موقعك.', loc_finding: 'جارٍ تحديد موقعك...',
    km: 'كم', km_here: 'أقل من ٠.١ كم', see_all: 'عرض الكل', no_nearby: 'لا توجد فروع قريبة ضمن بيانات المتاجر المتاحة.',
    a_add: 'أضف للسلة', a_source: 'المصدر', a_compare: 'قارن', a_cmp_none: 'مفيش قرين', a_remove: 'حذف', a_inc: 'زيادة الكمية', a_dec: 'إنقاص الكمية', a_close: 'إغلاق', a_menu: 'القائمة', a_theme: 'تغيير الوضع',
    unit_filter: 'وحدة القياس', any_unit: 'أي وحدة', sub_filter: 'النوع', all_subs: 'كل الأنواع', price_label: 'السعر', printed_off: 'خصم', from_store: 'من',
    phone_saved: 'تم حفظ بياناتك.', err_profile: 'تعذر حفظ البيانات.', stale_data: 'نسخة مضمّنة مع الموقع',
    fs_gender: 'النوع', fs_garment: 'نوع القطعة', any_garment: 'أي نوع قطعة', fs_price: 'السعر', any_gender: 'كل الأنواع', any_price: 'أي سعر', band_under: 'أقل من {n} ج.م', band_between: 'من {a} إلى {b} ج.م', band_over: 'أكثر من {n} ج.م',
    opening_hours: 'ساعات العمل', city_unknown: 'مدينة غير محددة', store_address: 'العنوان', branches_count: '{n} فرع',
    nav_bank: 'عروض البنوك', bank_title: 'عروض البنوك والبطاقات', bank_all: 'الكل', bank_type_code: 'كود', bank_type_installment: 'تقسيط', bank_timed: 'موقّت', bank_code: 'الكود', bank_copy: 'نسخ', bank_copied: 'تم النسخ', bank_min: 'الحد الأدنى', bank_max: 'بحد أقصى', bank_card: 'البطاقة المطلوبة', bank_applies: 'ينطبق على', bank_conditions: 'الشروط', bank_valid: 'الصلاحية', bank_source: 'المصدر', bank_empty: 'لا توجد عروض بنوك متاحة الآن', bank_expired: 'منتهي', bank_note: 'كودات مقروءة من صفحات البنوك نفسها، وتاريخ الانتهاء ظاهر على الكارت.',
    cmpd_offers: 'العروض في المتاجر', cmpd_similar: 'منتجات قريبة', cmpd_similar_hint: 'منتجات شبه المنتج ده في متاجر تانية.', cmpd_old: 'السعر قبل', cmpd_size: 'الحجم / العدد', cmpd_valid: 'الصلاحية', cmpd_flyer: 'صفحة العرض', cmpd_open: 'كل العروض', cmpd_diff_short: 'كمية مختلفة', cmpd_unk_short: 'كمية غير معروفة', cmp_size_diff: 'مقاس/كمية مختلفة', cmp_size_diff_1: 'صف واحد بمقاس مختلف', cmp_size_diff_n: '{n} صفوف بمقاس مختلف',
    more_cats: 'باقي الأقسام',
    choose_area: 'اختار منطقتك', from_device: 'المسافات محسوبة من موقعك الحالي', from_area: 'المسافات محسوبة من', pick_area_note: 'مناطق الفروع الموجودة في البيانات', nearby_hint: 'اضغط «استخدم موقعي» أو «اختار منطقتك» وهنعرض أقرب الفروع ليك بالمسافات.',
    sf_all: 'الكل', sf_all_stores: 'كل المتاجر',
    store_no_offers: 'لا تتوفر عروض حاليًا', sf_stores: 'المتاجر', sf_stores_n: 'المتاجر ({n})', sf_cats_n: 'الأقسام ({n})',
  },
  en: {
    appName: CONFIG.appNameEn, tagline: '',
    site_title: 'أوفر | Awfar',
    nav_offers: 'Offers', nav_cosmetics: 'Beauty', nav_magazines: 'Catalogs', nav_clothes: 'Clothes', nav_compare: 'Compare', nav_cart: 'Cart',
    search: 'Search products...', all_stores: 'All',
    store_no_offers: 'لا تتوفر عروض حاليًا', all_cats: 'All categories',
    disc_any: 'Any discount', disc_n: '{n}+ off', max_price: 'Max price', only_unit: 'With unit price only',
    sort: 'Sort', sort_ending: 'Ending soonest', sort_discount: 'Highest discount', sort_price_asc: 'Cheapest', sort_price_desc: 'Most expensive', sort_unit: 'Cheapest unit price', sort_name: 'Name',
    refresh: 'Refresh', refreshing: 'Refreshing...', last_update: 'Last update', from_cache: 'Showing the last copy saved on your device because the source is unavailable.',
    load_fail: 'Could not load offers and no saved copy exists. Check your connection and press Refresh.',
    count_offers: '{n} offers', show_more: 'Show more', no_results: 'No matching results.',
    did_you_mean: 'Did you mean:', sugg_stores: 'Nearby stores:', sugg_cats: 'Nearby sections:',
    sugg_none: 'No product by that name. Try a shorter word or a store name.',
    add: 'Add to cart', in_cart: 'In cart', source: 'Source', source_unavailable: 'Source unavailable',
    also_at: 'Also at', date_unknown: 'End date not announced', until_stock: 'While stock lasts', until: 'Until {d}', daily: 'Changing daily deals',
    terms_head: 'Offer conditions',
    unit_price: 'Unit price', unit_unknown: 'unknown', unit_est: 'estimated', per: 'per', currency: 'EGP', dash: '—', save: 'Save', off: 'off',
    old_price_missing: 'Previous price not available', old_price_missing_short: 'Previous price not available', no_photo: 'No photo',
    printed_pct_mismatch: 'Note: the magazine prints {printed}% off, which does not match; the real discount is {real}%.',
    clothes_title: 'Clothing', clothes_hint: 'This section has thousands of offers and loads only on request.', clothes_show: 'Show clothing offers',
    cosm_title: 'Cosmetics',
    cmp_title: 'Compare stores', cmp_hint: 'Type a product (e.g. oil, sugar, rice) to see the cheapest unit price across stores. Only offers with the same unit are compared.',
    cmp_col_store: 'Store', cmp_col_qty: 'Quantity', cmp_col_piece: 'Per piece', cmp_col_litre: 'Per litre', cmp_col_price: 'Price', cmp_col_save: 'Saving', cmp_unknown: 'Unknown',
    cmp_basis: 'Unit', cmp_cheapest: 'Cheapest', cmp_uncomparable: 'Cannot be compared (no size or unit price)',
    cart_title: 'My cart', cart_empty: 'Your cart is empty. Add offers from the home page.', cart_total: 'Total', cart_saving: 'You save', cart_clear: 'Clear cart', cart_clear_q: 'Clear the cart of every product in it right now?', cart_clear_ok: 'Yes, clear the cart',
    expired_item: 'Offer ended (not counted)', cart_ended_card: 'This offer has ended', cart_ended_total: 'Ended offers total: {x} — not counted', cart_remove_it: 'Remove', cart_remove_ended: 'Remove all ended offers', cart_all_ended: 'All ended', cart_dropped: 'We removed {n} offers that had ended from your cart.', cart_dropped_1: 'We removed 1 offer that had ended from your cart.', cart_dropped_2: 'We removed 2 offers that had ended from your cart.', cart_soon: 'Last day', store_site: 'Website', store_phone: 'Phone', store_delivery: 'Delivery', unavailable: 'Unavailable',
    cart_local_note: 'Your cart is saved on this device. Log in to save it to your account.',
    guest_gate_title: 'Sign in first',
    guest_gate_body: 'Create a free account or sign in to add items to your cart and get the most out of Awfar.',
    guest_gate_toast: 'Sign in to add items to your cart.',
    cancel: 'Cancel',
    share_title: 'Share offer', a_share: 'Share', a_report: 'Report a wrong price',
    share_whatsapp: 'WhatsApp', share_facebook: 'Facebook', share_copy: 'Copy link', share_more: 'Share to another app',
    share_copied: 'Link copied, send it to anyone.', share_copy_failed: 'Could not copy the link here. Use the share button on your phone.',
    login: 'Log in', logout: 'Log out', signup: 'Create account', name: 'Name', email: 'Email', password: 'Password',
    phone_opt: 'Mobile or WhatsApp number (optional)', forgot: 'Forgot password?', have_account: 'I have an account', no_account: "I don't have an account",
    send_reset: 'Send reset link', reset_sent: 'If the email is registered, a reset link will arrive.',
    new_password: 'New password', save_password: 'Save password', password_updated: 'Password changed.',
    err_name: 'Enter your name.', err_email: 'Enter a valid email.', err_password: 'Password must be at least 8 characters.', err_phone: 'Invalid mobile number (e.g. 01012345678).',
    err_login: 'Wrong email or password.', err_generic: 'Something went wrong. Try again.', err_rate_limit: 'Wait a minute and try again.', email_typo: 'That email looks off — did you mean {d}?', err_exists: 'This email is already registered. Try logging in.',
    check_email: 'Account created. Check your email to confirm it, then log in.',
    auth_disabled: 'Accounts are not enabled in this build yet. Your cart works on this device.',
    auth_down: 'Sync is temporarily unavailable. Your cart is saved on this device and offers work as usual.',
    hello: 'Hi {n}', synced: 'Cart synced', close: 'Close', lang: 'العربية', theme: 'Theme',
    guide_menu: 'Install app and notifications', guide_title: 'Install app and notifications', install_banner_title: 'Install Awfar on your phone', install_banner_body: 'Faster, and notifications after installing.', install_banner_body_short: 'Opens faster', install_banner_btn: 'Install app', ib_later: 'Later', install_short: 'Install', install_banner_strip: 'Install Awfar on your phone', guide_title_ios: 'Install on iPhone', guide_title_android: 'Install on Android', done: 'Done', guide_ios: 'iPhone (Safari only)', guide_android: 'Android (Chrome)', guide_installed: 'The app is already installed', guide_yours: 'Your device', list_sep: ', ', menu_notif: 'Notifications', notif_title: 'Notifications', notif_empty: 'No notifications yet. The first one you receive will appear here.', notif_clear: 'Clear all', notif_clear_read: 'Clear read', no_current_offers: 'No offers right now', no_magazine_available: 'No magazine available yet', no_magazine: 'Offers, no flyer', notif_line: 'You get a notification for each new offer, and for new codes and discounts in Awfar Plus', notif_unsupported: 'This browser does not support notifications.', notif_needs_install: 'On iPhone you must first add the site to the Home Screen', notif_open_guide: 'How to install', notif_denied: 'Notifications are blocked for this site. To allow them: open your browser or phone settings, go to site settings or notifications, allow Awfar, then come back here.', notif_enable: 'Turn on notifications', notif_settings: 'Notification settings', plus_clothes: '{n} more offers in clothes', count_groups: '{n} groups', retry: 'Try again', captcha_continue: 'Continue without the check', captcha_skipped: 'The security check could not load on this connection — retrying.', fav_title: 'Favorites', fav_empty: 'No favorites yet. Tap the heart on any offer you like and it will show up here.', fav_browse: 'Browse offers', fav_count: 'Favorites ({n})', fav_added: 'Added to favorites', fav_removed: 'Removed from favorites', a_fav: 'Add to favorites', a_unfav: 'Remove from favorites', login_title: 'Log in', notif_on: 'Notifications are on', notif_disable: 'Turn off', notif_all: 'All stores', notif_choose: 'Stores I choose', notif_clothes_hint: 'Clothing stores post many offers, so they start unticked.', notif_pick_one: 'Pick at least one store.', notif_max: 'At most 40 stores.', notif_stores: 'Stores', guide_intro: 'Install Awfar on your phone to get offers fast', guide_install_now: 'Your device can install the app right here, no steps needed.',
    g_ios1: 'Open the site in Safari.', g_ios2: 'Tap the Share button (square with an arrow).', g_ios3: 'Choose “Add to Home Screen”, then “Add”.', g_ios4: 'Open Awfar from the new icon.', g_ios5: 'For notifications: enable them inside the app (requires iOS 16.4 or newer).',
    g_and1: 'Tap ⋮ at the top of the browser.', g_and2: 'Choose “Install app” or “Add to Home screen”.', g_and3: 'Confirm.', g_and4: 'For notifications: allow notifications when asked.', guide_push_note: 'Notifications work now. Turn them on here.',
    install: 'Install app', offline_ready: 'Ready to work offline',
    expired_hidden: '{n} expired offers hidden.',
    lbl_store: 'Store', lbl_cat: 'Category', lbl_disc: 'Discount',
    filters: 'Filters', filters_title: 'Filter offers', apply: 'Show results', clear_filters: 'Clear all', menu: 'Menu', account: 'My account', profile_save: 'Save', saved: 'Saved',
    back: 'Back', product_details: 'Product details', similar_other: 'Same or similar product in other offers', similar_other_size: 'Similar offers', same_product_sizes: 'Other sizes of the same product', more_in_category: 'More from this category',
    stores_n: 'In {n} stores', saves_vs_max: 'Saves {x} vs the most expensive store', cheapest: 'Cheapest', view_products: 'Same product', view_units: 'Unit price',
    offers_matching: 'Matching offers', cmp_none: 'No identical products in more than one store for this search.', cmp_only_one: 'This product is in only one store right now.', cmp_for: 'Compare: {n}', unit_sort_hint: 'Pick a unit to sort by unit price',
    nav_codes: 'Awfar+', codes_title: 'Awfar Plus', codes_updated: 'Last updated', codes_best: 'Best', codes_type_code: 'Code', codes_type_cashback: 'Cashback', codes_type_discount: 'Discount', codes_type_installment: 'Installment', codes_cards: 'Cards', codes_source: 'Source', codes_source_aria: 'Source: {n}',
    codes_verified: 'Verified', codes_unverified: 'Unverified', codes_howto: 'How to use', codes_terms: 'Terms', codes_valid: 'Valid', codes_valid_range: 'From {a} to {b}', codes_unstated: 'Not stated',
    codes_copy: 'Copy', codes_copied: 'Copied', codes_copy_fail: 'Could not copy, select the code and copy it manually',
    codes_empty_brand: 'No offers available for this store in Awfar Plus right now', codes_months: 'Installments over {n} months', codes_interest_free: 'Interest free', codes_interest: 'With interest', codes_min: 'Minimum {v}', codes_min_unstated: 'Minimum: not stated', codes_cap: 'Up to {v}', codes_applies: 'Applies to', codes_filter_all: 'All', codes_filter_code: 'Code', codes_filter_installment: 'Installments', codes_filter_discount: 'Discount', codes_filter_cashback: 'Cashback', codes_empty_all: 'No offers available in Awfar Plus right now',
    search_magazines: 'Search magazines...', fs_filter: 'Filter', fs_unit: 'Unit price', fs_sort: 'Sort',
    open_magazine: 'Open full magazine', store_branches: 'Branches', store_map: 'View on map', store_delivery_phone: 'Delivery phone', mag_items: 'Magazine offers', prev_page: 'Previous page', next_page: 'Next page', page_x_of_y: 'Page {x} of {y}',
    captcha_needed: 'Complete the check above (not a robot) to enable the button.', err_captcha: 'Security check failed. Please verify again and retry.', captcha_load_failed: 'Could not load the security check. Check your connection and retry.',
    account_created: 'Account created', logged_in: 'Signed in',
    source_none: 'No source is available for this offer from {s} right now.', source_failed: 'Could not open the source now, try again later.',
    magazines_title: 'Magazines', pages_stores: 'All stores', pages_magazines: 'Magazines', pages_plus: 'Awfar Plus', pages_label: 'Awfar pages', editions_title: 'Magazine editions', dates_unavailable: 'Dates unavailable', ed_from_to: 'From {a} to {b}', ed_from: 'From {a}', pages_n: '{n} pages', search_in_store: 'Search inside this flyer...', flyer_full: 'Full flyer', flyer_open_full: 'Open the full flyer', unit_piece: 'Per piece: {v}', unit_piece_lbl: 'Per piece', unit_pack_lbl: 'pack', unit_pack: 'Per pack: {v}', unit_kg_lbl: 'Per kg', unit_litre_lbl: 'Per litre', unit_kg: 'Per kg: {v}', unit_litre: 'Per litre: {v}', unit_kg_approx: 'Per kg: {v} (on the stated pack size)', unit_litre_approx: 'Per litre: {v} (on the stated pack size)', starts_on: 'Starts {d}', cmp_diff_badge: 'Different quantity — not compared', cmp_unk_badge: 'Quantity unknown — not compared', qty_pieces: '{n} pcs', cmp_qty: 'Quantity: {q}', flyer_zoom: 'Zoom to offer', flyer_page: 'Page {n}',
    nearby: 'Nearest to you', use_location: 'Use my location', loc_denied: 'Location was not allowed. You can enable it in your browser settings.', loc_unavailable: 'Could not determine your location.', loc_finding: 'Finding your location...',
    km: 'km', km_here: 'under 0.1 km', see_all: 'See all', no_nearby: 'No nearby branches in the available store data.',
    a_add: 'Add to cart', a_source: 'Source', a_compare: 'Compare', a_cmp_none: 'No match', a_remove: 'Remove', a_inc: 'Increase quantity', a_dec: 'Decrease quantity', a_close: 'Close', a_menu: 'Menu', a_theme: 'Toggle theme',
    unit_filter: 'Unit', any_unit: 'Any unit', sub_filter: 'Type', all_subs: 'All types', price_label: 'Price', printed_off: 'off', from_store: 'From',
    phone_saved: 'Your details were saved.', err_profile: 'Could not save your details.', stale_data: 'Copy bundled with the site',
    fs_gender: 'Type', fs_garment: 'Garment type', any_garment: 'Any garment', fs_price: 'Price', any_gender: 'All types', any_price: 'Any price', band_under: 'Under {n} EGP', band_between: '{a} to {b} EGP', band_over: 'Over {n} EGP',
    opening_hours: 'Opening hours', city_unknown: 'City not specified', store_address: 'Address', branches_count: '{n} branches',
    nav_bank: 'Bank offers', bank_title: 'Bank & card offers', bank_all: 'All', bank_type_code: 'Code', bank_type_installment: 'Instalments', bank_timed: 'Limited', bank_code: 'Code', bank_copy: 'Copy', bank_copied: 'Copied', bank_min: 'Minimum', bank_max: 'Max discount', bank_card: 'Card required', bank_applies: 'Applies to', bank_conditions: 'Conditions', bank_valid: 'Valid until', bank_source: 'Source', bank_empty: 'No bank offers available right now', bank_expired: 'Expired', bank_note: 'Codes read from the banks own pages; the end date is on the card face.',
    cmpd_offers: 'Offers by store', cmpd_similar: 'Similar products', cmpd_similar_hint: 'Products close to this one in other stores. They are not the same product and are not counted in the store count.', cmpd_old: 'Was', cmpd_size: 'Size', cmpd_valid: 'Valid', cmpd_flyer: 'Flyer page', cmpd_open: 'All offers', cmpd_diff_short: 'Other quantity', cmpd_unk_short: 'Quantity unknown', cmp_size_diff: 'Different size or quantity', cmp_size_diff_1: 'one row has a different size', cmp_size_diff_n: '{n} rows have a different size',
    more_cats: 'More sections',
    choose_area: 'Choose your area', from_device: 'Distances are measured from your current location', from_area: 'Distances are measured from', pick_area_note: 'Areas that exist in the branch data', nearby_hint: 'Tap «Use my location» or «Choose your area» and we will list the nearest branches with distances.',
    sf_all: 'All', sf_all_stores: 'All stores',
    store_no_offers: 'لا تتوفر عروض حاليًا', sf_stores: 'Stores', sf_stores_n: 'Stores ({n})', sf_cats_n: 'Categories ({n})',
  },
};

let lang = 'ar';
export function getLang() { return lang; }
export function setLang(l) { lang = l === 'en' ? 'en' : 'ar'; }
export function t(key, vars) {
  let s = (DICT[lang] && DICT[lang][key]) ?? DICT.ar[key] ?? key;
  if (vars) for (const [k, v] of Object.entries(vars)) s = s.replace(`{${k}}`, v);
  return s;
}
/** Numbers are always Latin digits: 1,234.05. Egyptian Arabic-Indic digits make ٥ (a ring) look like ٠ (a dot),
 *  which misreads a saving of 45.05 as 40.00. The value is wrapped in an LTR isolate so it keeps its own direction
 *  inside RTL text and never reorders against the currency or a percent sign. */
const NUM = new Intl.NumberFormat('en-US', { maximumFractionDigits: 2 });
export function fmtNum(n) { return '\u2066' + NUM.format(n) + '\u2069'; }
const MONEY = new Intl.NumberFormat('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
/** Money always carries two decimals: 9.90, 74.95, 1,234.00. Counts and quantities do not (see fmtNum). */
export function fmtMoneyNum(n) { return '\u2066' + MONEY.format(n) + '\u2069'; }
/** A unit price (per litre, per kilo, per piece) is read at a glance, not audited: one decimal only. The second
 *  decimal turned a perfume into «3,332.78 /لتر» and read as precision the flyer never had (owner's order, 13 Dec 2026). */
const UNIT = new Intl.NumberFormat('en-US', { minimumFractionDigits: 1, maximumFractionDigits: 1 });
// A value under 1 keeps two decimals: one decimal turned 0.06 into 0.1 (a tissue at 179.95 / 3000), which reads as a
// different price. Everything at or above 1 stays at one decimal (owner, 13 Dec 2026). Ordering uses the raw value.
const UNIT2 = new Intl.NumberFormat('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
export function fmtUnitNum(n) { return '\u2066' + (n > 0 && n < 1 ? UNIT2 : UNIT).format(n) + '\u2069'; }
/** A discount badge, «-50%», kept as one LTR unit: with the number isolated on its own the minus and the
 *  percent swap places in RTL text and the badge reads «%50-». */
export function fmtDiscount(p) { return '\u2066-' + NUM.format(p) + '%\u2069'; }
/** «20%» as one LTR unit, for a percent that sits inside a sentence. */
export function fmtPct(n) { return '\u2066' + NUM.format(n) + '%\u2069'; }
/** «(7%)» as one LTR unit: the brackets and the percent stay around the number in RTL text. */
export function fmtPctParens(p) { return '\u2066(' + NUM.format(p) + '%)\u2069'; }
/** the raw Latin digits with no bidi marks, for places that build their own markup */
export function fmtNumPlain(n) { return NUM.format(n); }
