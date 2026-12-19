# Font Catalog

Generated from `resources/fonts/catalog/fonts.yaml` — **430 families / 1076 font files**:
**71** open-licensed families (OFL-1.1 / GPL-2.0 / Apache-2.0) with license files
shipped under `resources/fonts/licenses/`, plus **335 families** from the
user-supplied 500.Font.Collection (mostly B-series Persian display faces) that
ship an honest `PROVENANCE.txt` instead of an EULA — marked `user-supplied`;
for commercial use verify the original license. **418 bundled+downloaded**
families feed the Manual Studio via `resources/metadata/fonts.json`, and the
agent rendering engine CSS covers all bundled weights.

Every bundled family passed the Persian coverage check (پ چ ژ گ ک ی آ ء ،).
Fonts missing U+200C in cmap (e.g. Lalezar, Blaka) still shape ZWNJ correctly
in browsers; that is tracked as a separate `zwnj_in_cmap` flag.

## calligraphic (4)

| id | نام فارسی | weights | variable | license | source | usage |
| --- | --- | --- | --- | --- | --- | --- |
| awami-nastaliq | عوامی نستعلیق | 400–800 | — | OFL-1.1 | github.com/silnrsi/font-awami | nastaliq, poetry |
| gulzar | گلزار | 400–400 | — | OFL-1.1 | gulzarfont.org | nastaliq, poetry |
| irannastaliq | ایران نستعلیق | 400–400 | — | OFL-1.1 | github.com/font-store/font-IranNastaliq | nastaliq, poetry |
| noto-nastaliq-urdu | نوتو نستعلیق اردو | 400–700 | ✓ | OFL-1.1 | fonts.google.com/noto/specimen/Noto+Nastaliq+Urdu | nastaliq, poetry |

## display (12)

| id | نام فارسی | weights | variable | license | source | usage |
| --- | --- | --- | --- | --- | --- | --- |
| ario | آریو | 400–400 | — | OFL-1.1 | github.com/MohamadDarvishi/Ario | display-headlines, posters |
| badeen-display | بدین دیسپلی | 400–400 | — | OFL-1.1 | github.com/haniadnansd/Badeen-Display | display-headlines, posters |
| blaka | بلاکا | 400–400 | — | OFL-1.1 | github.com/Gue3bara/Blaka | display-headlines, posters |
| jomhuria | جمهوریا | 400–400 | — | OFL-1.1 | github.com/google/fonts | display-headlines, posters |
| katibeh | کتیبه | 400–400 | — | OFL-1.1 | github.com/google/fonts | display-headlines, posters |
| lalezar | لاله‌زار | 400–400 | — | OFL-1.1 | github.com/google/fonts | display-headlines, posters |
| marhey | مرحی | 300–700 | ✓ | OFL-1.1 | github.com/namelatype/Marhey | display-headlines, posters |
| oi | اوی | 400–400 | — | OFL-1.1 | github.com/kosbarts/Oi | display-headlines, posters |
| rakkas | رکاس | 400–400 | — | OFL-1.1 | github.com/zeynepakay/Rakkas | display-headlines, posters |
| vibes | وایبز | 400–400 | — | OFL-1.1 | fonts.google.com/specimen/Vibes | display-headlines, posters |
| xb-titre | XB تیتر | 400–400 | — | GPL-2.0-or-later ( | fontlibrary.org/en/font/xb-titre | display-headlines, posters |
| xp-vosta | XP وستا | 400–700 | — | GPL-2.0-or-later ( | fontlibrary.org/en/font/xp-vosta | display-headlines, posters |

## handwritten (2)

| id | نام فارسی | weights | variable | license | source | usage |
| --- | --- | --- | --- | --- | --- | --- |
| mikhak | میخک | 100–900 | — | OFL-1.1 | github.com/aminabedi68/Mikhak | accents, informal-headlines |
| xp-paatch | XP پاچ | 200–400 | — | OFL-1.1 | fontlibrary.org/en/font/xp-paatch | accents, informal-headlines |

## monospace (2)

| id | نام فارسی | weights | variable | license | source | usage |
| --- | --- | --- | --- | --- | --- | --- |
| vira | ویرا | 400–400 | — | OFL-1.1 | github.com/huzwares/Vira | code, technical |
| zira-code | زیراکد | 400–400 | — | OFL-1.1 | github.com/kiamazi/zira-code-font | code, technical |

## pixel (3)

| id | نام فارسی | weights | variable | license | source | usage |
| --- | --- | --- | --- | --- | --- | --- |
| handjet | هندجت | 250–900 | ✓ | OFL-1.1 | rosettatype.com | experimental, digital |
| rooyinfree | رویین | 400–700 | — | OFL-1.1 | github.com/MohamadDarvishi/Rooyin | experimental, digital |
| sorena | سورنا | 400–400 | — | OFL-1.1 | github.com/MohamadDarvishi/Sorena | experimental, digital |

## sans (23)

| id | نام فارسی | weights | variable | license | source | usage |
| --- | --- | --- | --- | --- | --- | --- |
| alan-sans | الن سنس | 300–900 | ✓ | OFL-1.1 | typeface.alan.com | body, ui, headlines |
| alexandria | اسکندریه | 250–900 | ✓ | OFL-1.1 | github.com/Gue3bara/Alexandria | body, ui, headlines |
| almarai | المراعی | 300–800 | — | OFL-1.1 | github.com/google/fonts/tree/main/ofl/almarai | body, ui, headlines |
| aq-normal-sans | نرمال سنس | 100–900 | ✓ | OFL-1.1 | github.com/AzadQalam/normal-sans | body, ui, headlines |
| aradvf | آراد | 100–1000 | ✓ | OFL-1.1 | github.com/MohamadDarvishi/Arad | body, ui, headlines |
| behdad | بهداد | 400–400 | — | OFL-1.1 | github.com/font-store/BehdadFont | body, ui, headlines |
| cairo | قاهره | 250–900 | ✓ | OFL-1.1 | github.com/Gue3bara/Cairo | body, ui, headlines |
| changa | چنگا | 250–800 | ✓ | OFL-1.1 | http://www.tipo.net.ar | body, ui, headlines |
| dastkhat | دست‌خط | 100–900 | ✓ | OFL-1.1 | github.com/dastyar-io/dastkhat-font | body, ui, headlines |
| el-messiri | المسیری | 400–700 | ✓ | OFL-1.1 | github.com/Gue3bara/El-Messiri | body, ui, headlines |
| estedad | استعداد | 100–900 | — | OFL-1.1 | github.com/aminabedi68/Estedad | body, ui, headlines |
| ganjnamehsans | گنجنامه | 400–400 | — | OFL-1.1 | github.com/font-store/GanjnamehFont | body, ui, headlines |
| harmattan | هارماتان | 400–700 | — | OFL-1.1 | software.sil.org/harmattan | body, ui, headlines |
| kuhmard | کوهمرد | 700–700 | — | OFL-1.1 | azrast.com/kuhmard.html | body, ui, headlines |
| lemonada | لمونادا | 300–700 | ✓ | OFL-1.1 | github.com/Gue3bara/Lemonada | body, ui, headlines |
| reem-kufi | ریم کوفی | 400–700 | ✓ | OFL-1.1 | github.com/alif-type/reem-kufi | body, ui, headlines |
| sahel | ساحل | 300–900 | ✓ | OFL-1.1 | github.com/rastikerdar/sahel-font | body, ui, headlines |
| samim | صمیم | 400–700 | — | OFL-1.1 | github.com/rastikerdar/samim-font | body, ui, headlines |
| sepehr | سپهر | 100–700 | — | OFL-1.1 | github.com/googlefonts/sepehr-fonts | body, ui, headlines |
| shabnam | شبنم | 100–700 | — | OFL-1.1 | github.com/rastikerdar/shabnam-font | body, ui, headlines |
| shahab | شهاب | 400–400 | — | OFL-1.1 | github.com/font-store/ShahabFont | body, ui, headlines |
| vazirmatn | وزیرمتن | 100–900 | — | OFL-1.1 | github.com/rastikerdar/vazirmatn | body, ui, headlines |
| xm-yekan | XM یکان | 400–700 | — | GPL-2.0-or-later ( | fontlibrary.org/en/font/xm-yekan | body, ui, headlines |

## serif (25)

| id | نام فارسی | weights | variable | license | source | usage |
| --- | --- | --- | --- | --- | --- | --- |
| amiri | امیری | 400–700 | — | OFL-1.1 | github.com/aliftype/amiri | body, editorial |
| aref-ruqaa | عارف رقعه | 400–700 | — | OFL-1.1 | github.com/alif-type/aref-ruqaa | body, editorial |
| farbod | فربد | 400–400 | — | OFL-1.1 | github.com/font-store/FarbodFont | body, editorial |
| freefarsi | فری‌فارسی | 400–700 | — | Apache-2.0 | fontlibrary.org/en/font/freefarsi | body, editorial |
| gandom | گندم | 400–400 | — | OFL-1.1 | github.com/rastikerdar/gandom-font | body, editorial |
| lateef | لطیف | 200–800 | — | OFL-1.1 | software.sil.org/lateef | body, editorial |
| markazi-text | مرکزی تکست | 400–700 | ✓ | OFL-1.1 | github.com/BornaIz/markazitext | body, editorial |
| mirza | میرزا | 400–700 | — | OFL-1.1 | github.com/Tarobish/Mirza | body, editorial |
| nazli | نازلی | 400–700 | — | GPL-2.0-or-later ( | fontlibrary.org/en/font/nazli | body, editorial |
| nika | نیکا | 400–400 | — | OFL-1.1 | github.com/font-store/NikaFont | body, editorial |
| noon | نون | 400–400 | — | OFL-1.1 | github.com/font-store/NoonFont | body, editorial |
| parastoo | پرستو | 400–700 | — | OFL-1.1 | github.com/rastikerdar/parastoo-font | body, editorial |
| pfont | قلم آزاد | 400–400 | — | OFL-1.1 | github.com/pfont/pfont | body, editorial |
| scheherazade-new | شهرزاد نیو | 400–700 | — | OFL-1.1 | software.sil.org/scheherazade | body, editorial |
| xb-kayhan | XB کیهان | 400–700 | — | OFL-1.1 | fontlibrary.org/en/font/xb-kayhan-minified | body, editorial |
| xb-niloofar | XB نیلوفر | 400–700 | — | OFL-1.1 | fontlibrary.org/en/font/xb-niloofar | body, editorial |
| xb-riyaz | XB ریاض | 400–700 | — | GPL-2.0-or-later ( | fontlibrary.org/en/font/xb-riyaz | body, editorial |
| xb-shafigh | XB شفیق | 400–700 | — | GPL-2.0-or-later ( | fontlibrary.org/en/font/xb-shafigh | body, editorial |
| xb-shafigh-kurd | XB شفیق کرد | 400–700 | — | GPL-2.0-or-later ( | github.com/alr-rashidi/Awesome-Persian-Fonts (fontlibrary. | body, editorial |
| xb-shafigh-uzbek | XB شفیق ازبک | 400–700 | — | GPL-2.0-or-later ( | github.com/alr-rashidi/Awesome-Persian-Fonts (fontlibrary. | body, editorial |
| xb-sols | XB سولس | 400–700 | — | GPL-2.0-or-later ( | fontlibrary.org/en/font/xb-sols | body, editorial |
| xb-yagut | XB یاقوت | 400–700 | — | GPL-2.0-or-later ( | fontlibrary.org/en/font/xb-yagut | body, editorial |
| xb-yas | XB یاس | 400–700 | — | GPL-2.0-or-later ( | fontlibrary.org/en/font/xb-yas | body, editorial |
| xb-zar | XB زر | 400–700 | — | OFL-1.1 | fontlibrary.org/en/font/xb-zar | body, editorial |
| xm-traffic | XM ترافیک | 400–700 | — | OFL-1.1 | fontlibrary.org/en/font/xm-traffic | body, editorial |

## Recorded but NOT bundled (12)

Redistribution rights are not established (or the font is commercial).
These stay out of the repo; users may install them locally at their own responsibility.

| id | نام | license_status | source | note |
| --- | --- | --- | --- | --- |
| elham | الهام | LOCAL_USE_ONLY | github.com/behnam/fonts-farsiweb | Download source broken at build time; not bundled. Get it manually fro |
| fandogh | فندوق | LOCAL_USE_ONLY | github.com/aminabedi68/Fandogh | Download source broken at build time; not bundled. Get it manually fro |
| homa | هما | LOCAL_USE_ONLY | github.com/behnam/fonts-farsiweb | Download source broken at build time; not bundled. Get it manually fro |
| iranian-sans | ایرانیان سنس | LOCAL_USE_ONLY | fontlibrary.org/en/font/iranian-sans | License 'BVL' redistribution terms not established; not bundled. Downl |
| iranian-serif | ایرانیان سریف | LOCAL_USE_ONLY | fontlibrary.org/en/font/iranian-serif | License 'BVL' redistribution terms not established; not bundled. Downl |
| koodak | کودک | LOCAL_USE_ONLY | fontlibrary.org/en/font/koodak | License 'BVL' redistribution terms not established; not bundled. Downl |
| mim-bold | قدیم | LOCAL_USE_ONLY | t.me/fonthacom | Download source broken at build time; not bundled. Get it manually fro |
| nahid | ناهید | LOCAL_USE_ONLY | github.com/rastikerdar/nahid-font | License 'BVL' redistribution terms not established; not bundled. Downl |
| noqte | نقطه | LOCAL_USE_ONLY | github.com/mehdisadeghi/Noqte | Download source broken at build time; not bundled. Get it manually fro |
| roya | رویا | LOCAL_USE_ONLY | fontlibrary.org/en/font/roya | License 'BVL' redistribution terms not established; not bundled. Downl |
| tanha | تنها | LOCAL_USE_ONLY | github.com/rastikerdar/tanha-font | License 'BVL' redistribution terms not established; not bundled. Downl |
| vazir-code | وزیرکد | LOCAL_USE_ONLY | github.com/rastikerdar/vazir-code-font | License 'BVL' redistribution terms not established; not bundled. Downl |

Commercial faces (IRANSans, IranYekan, Yekan Bakh, Dana) are marked NOT_PERMITTED and must never enter the repository — users add them locally via `resources/fonts/incoming/` with their own license.
