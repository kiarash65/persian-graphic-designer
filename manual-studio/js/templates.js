// templates.js — کتابخانه‌ی پلت‌های آماده‌ی استودیو: ۲۲ قالب در ۵ دسته
// (پوستر / شبکه‌ی اجتماعی / استوری و ریلز / کارت ویزیت / بنر و کاور).
// هر پلت به‌صورت لایه‌های واقعی و ویرایش‌پذیر روی بوم می‌نشیند؛ اندازه‌ی سند
// را هم خودش تعیین می‌کند. فونت‌ها از کاتالوگ مشترک، بدون هیچ تصویر بیرونی.
const TEMPLATES = [
  /* ============ دسته‌ی پوستر (1080×1350) ============ */
  {
    id: 'brutalist', cat: 'poster', w: 1080, h: 1350, bg: '#ffffff',
    name: 'بروتالیست تایپوگرافی', tag: 'مدرن · سوئیسی',
    desc: 'تیتر سه‌سطحی مشکی/خط‌دار روی شبکه، بلوک سرخ و نوار هافتون.',
    objects: [
      { type: 'rect', x: 48, y: 48, w: 984, h: 1254, stroke: '#141414', strokeWidth: 3, fill: '' },
      { type: 'text', text: 'بنیاد تایپوگرافی تهران — PERSIAN TYPE NOW', x: 96, y: 76, w: 888,
        size: 24, font: 'Vazirmatn', weight: 700, color: '#141414', align: 'right', dir: 'rtl' },
      { type: 'text', text: 'تایپوگرافی', x: 96, y: 150, w: 888,
        size: 132, font: 'Estedad', weight: 900, color: '#141414', align: 'right', dir: 'rtl', lh: 1.15 },
      { type: 'text', text: 'امروزِ ایران', x: 96, y: 306, w: 888,
        size: 132, font: 'Estedad', weight: 900, color: '#141414', align: 'right', dir: 'rtl', lh: 1.15 },
      { type: 'rect', x: 96, y: 470, w: 560, h: 96, fill: '#E63B2E', angle: -2 },
      { type: 'text', text: 'نمایشگاه سالانه حروف', x: 116, y: 494, w: 540,
        size: 62, font: 'Lalezar', color: '#F4F1EA', align: 'right', dir: 'rtl', angle: -2 },
      { type: 'text', text: 'بیست‌وهفت طراح، نُه فونت آزاد و یک پرسش: حرف فارسی در صفحه‌ی دیجیتال چه می‌شود؟ از شبکه‌ی سوئیسی تا خط بروتالیست.',
        x: 96, y: 660, w: 620, size: 26, font: 'Vazirmatn', weight: 500, color: '#141414', align: 'right', dir: 'rtl', lh: 2 },
      { type: 'text', text: '1404-02-18 · 16:00\nGALLERY 21 — TEHRAN\n18.02 → 30.03',
        x: 96, y: 880, w: 888, size: 20, font: 'Zira Code', color: '#1D4ED8', align: 'right', dir: 'ltr', lh: 1.7 },
      { type: 'svg', src: '/examples/agent-generated/13-brutalist-typography/halftone-strip.svg',
        x: 48, y: 1040, w: 984, opacity: 0.9 },
    ],
  },
  {
    id: 'neon', cat: 'poster', w: 1080, h: 1350, bg: '#0B0E1A',
    name: 'شب‌های کد', tag: 'نئون · سینت‌ویو',
    desc: 'گره‌چینی سیمی نئون روی شب، تیتر گرادیانی و کارت برنامه.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1350, fill: '#0B0E1A' },
      { type: 'svg', src: '/examples/agent-generated/14-neon-nights/wireframe.svg',
        x: 48, y: 48, w: 984, opacity: 0.85 },
      { type: 'text', text: 'شب‌های کد', x: 96, y: 500, w: 888,
        size: 150, font: 'Lalezar', color: '#00E5FF', align: 'right', dir: 'rtl' },
      { type: 'text', text: 'سه‌شب اجرای زنده‌ی هنر الگوریتمی — از گره‌چینی دیجیتال تا نورِ واکنشی',
        x: 96, y: 680, w: 888, size: 27, font: 'Vazirmatn', weight: 600, color: '#EAF2FF', align: 'right', dir: 'rtl', lh: 1.9 },
      { type: 'rect', x: 96, y: 790, w: 888, h: 250, fill: '#FFFFFF0D', stroke: '#FFFFFF59', strokeWidth: 1.5, rx: 18 },
      { type: 'text', text: '19:00   گشایش + نصب تعاملی «هندسه‌ی نور»\n20:30   اجرا: نهنگ‌های صوتی — صدا و تصویر\n22:00   مپینگ ساختمان — «شهرِ بذر»',
        x: 126, y: 830, w: 830, size: 23, font: 'Vazirmatn', color: '#EAF2FF', align: 'right', dir: 'rtl', lh: 2.3 },
      { type: 'text', text: '۲۵ تا ۲۷ اردیبهشت · سالن اصلی · ورود با ثبت‌نام',
        x: 96, y: 1130, w: 888, size: 26, font: 'Vazirmatn', weight: 700, color: '#FF3D9A', align: 'right', dir: 'rtl' },
    ],
  },
  {
    id: 'nastaliq', cat: 'poster', w: 1080, h: 1350, bg: '#0E2A1E',
    name: 'هفت‌اورنگ — نستعلیق لوکس', tag: 'سنت · اشرافی',
    desc: 'قاب طلایی، مدهالیون روزت و تیتر نستعلیق گلزار بر زمرد.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1350, fill: '#0E2A1E' },
      { type: 'rect', x: 52, y: 52, w: 976, h: 1246, stroke: '#C9A22799', strokeWidth: 2 },
      { type: 'svg', src: '/examples/agent-generated/15-nastaliq-luxury/rosette-gold.svg',
        x: 310, y: 100, w: 460, opacity: 0.92 },
      { type: 'text', text: 'هفت‌اورنگ', x: 90, y: 430, w: 900,
        size: 120, font: 'Gulzar', color: '#F2E3B3', align: 'center', dir: 'rtl', lh: 1.7 },
      { type: 'text', text: 'شبِ شعر و خوشنویسی معاصر — از نستعلیق کلاسیک تا خط تجربی',
        x: 90, y: 660, w: 900, size: 34, font: 'Markazi Text', weight: 600, color: '#F6F0DF', align: 'center', dir: 'rtl' },
      { type: 'text', text: '◆ ———— ❖ ———— ◆', x: 240, y: 780, w: 600,
        size: 24, font: 'Vazirmatn', color: '#C9A227', align: 'center', dir: 'rtl' },
      { type: 'text', text: '«هر حرف اگر درست بنشیند، مداری است که نور در آن می‌چرخد.»',
        x: 130, y: 860, w: 820, size: 28, font: 'B Nazanin', color: '#F6F0DF', align: 'center', dir: 'rtl', lh: 2 },
      { type: 'text', text: 'پنجشنبه ۹ خرداد ۱۴۰۴ · ساعت ۱۷ — تالار خاور',
        x: 150, y: 1080, w: 780, size: 25, font: 'B Nazanin', weight: 700, color: '#C9A227', align: 'center', dir: 'rtl' },
    ],
  },
  {
    id: 'memphis', cat: 'poster', w: 1080, h: 1350, bg: '#FDF6EC',
    name: 'ممفیس پاپ — جشنواره', tag: 'پاپ · بازیگوش',
    desc: 'نوار فیلم، شکل‌های ممفیس و کارت‌های سایه‌رنگی با B Lotus.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1350, fill: '#FDF6EC' },
      { type: 'rect', x: 90, y: 56, w: 900, h: 74, fill: '#14213D', rx: 10 },
      { type: 'rect', x: 110, y: 84, w: 60, h: 20, fill: '#FDF6EC', rx: 3 },
      { type: 'rect', x: 230, y: 84, w: 60, h: 20, fill: '#FDF6EC', rx: 3 },
      { type: 'rect', x: 350, y: 84, w: 60, h: 20, fill: '#FDF6EC', rx: 3 },
      { type: 'rect', x: 470, y: 84, w: 60, h: 20, fill: '#FDF6EC', rx: 3 },
      { type: 'circle', x: 830, y: 150, r: 62, stroke: '#00C2A8', strokeWidth: 11, fill: '' },
      { type: 'rect', x: 120, y: 250, w: 90, h: 90, fill: '#FFC53D', angle: 12 },
      { type: 'text', text: 'دوره‌ی بیست‌وهفتم', x: 90, y: 180, w: 300,
        size: 24, font: 'Vazirmatn', weight: 800, color: '#FDF6EC', align: 'right', dir: 'rtl',
        bg: '#14213D' },
      { type: 'text', text: 'جشنواره‌ی فیلم کوتاه', x: 90, y: 240, w: 900,
        size: 108, font: 'B Lotus', color: '#14213D', align: 'right', dir: 'rtl', lh: 1.35 },
      { type: 'text', text: 'چهار روز، شصت فیلم، یک شهر — تهران از نگاه فیلم‌سازان جوان',
        x: 90, y: 420, w: 860, size: 27, font: 'Vazirmatn', weight: 600, color: '#14213D', align: 'right', dir: 'rtl', lh: 2 },
      { type: 'svg', src: '/examples/agent-generated/16-memphis-pop/waves-pop.svg',
        x: 90, y: 660, w: 900, opacity: 0.95 },
      { type: 'rect', x: 90, y: 930, w: 380, h: 130, fill: '#FFFFFF', stroke: '#14213D', strokeWidth: 3, rx: 14 },
      { type: 'text', text: '۶۰ فیلم — سه بخش', x: 110, y: 960, w: 340,
        size: 44, font: 'Jomhuria', color: '#14213D', align: 'right', dir: 'rtl' },
      { type: 'rect', x: 500, y: 930, w: 200, h: 130, fill: '#FFFFFF', stroke: '#14213D', strokeWidth: 3, rx: 14 },
      { type: 'text', text: '۴ روز', x: 520, y: 960, w: 160,
        size: 44, font: 'Jomhuria', color: '#14213D', align: 'right', dir: 'rtl' },
      { type: 'rect', x: 730, y: 930, w: 260, h: 130, fill: '#FFFFFF', stroke: '#14213D', strokeWidth: 3, rx: 14 },
      { type: 'text', text: '۳ سالن', x: 750, y: 960, w: 220,
        size: 44, font: 'Jomhuria', color: '#14213D', align: 'right', dir: 'rtl' },
      { type: 'text', text: 'بلیت‌ها از ۱ خرداد — ورود آزاد برای دانشجویان · SHORTS.FEST/27',
        x: 90, y: 1120, w: 900, size: 24, font: 'Vazirmatn', weight: 800, color: '#FDF6EC', align: 'right', dir: 'rtl',
        bg: '#14213D', lh: 2.2 },
    ],
  },
  {
    id: 'editorial', cat: 'poster', w: 1080, h: 1350, bg: '#FAFAF7',
    name: 'فصلنامه طراحی — ادیتوریال', tag: 'مینیمال · مجله',
    desc: 'سرلوحه سریف، قاعده‌های نازک و شبکه‌ی مقالات با یک لهجه نارنجی.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1350, fill: '#FAFAF7' },
      { type: 'text', text: 'فصلنامه‌ی طراحی', x: 90, y: 84, w: 600,
        size: 92, font: 'Markazi Text', weight: 700, color: '#1A1A1A', align: 'right', dir: 'rtl' },
      { type: 'text', text: 'ISSUE 09 — SPRING\nبهار ۱۴۰۴ · دوازدهمین سال انتشار',
        x: 690, y: 100, w: 300, size: 20, font: 'Zira Code', color: '#C23A17', align: 'left', dir: 'ltr', lh: 1.8 },
      { type: 'rect', x: 90, y: 240, w: 900, h: 4, fill: '#1A1A1A' },
      { type: 'text', text: 'آیا حرف‌های کوچک می‌توانند شهر را تغییر دهند؟',
        x: 90, y: 330, w: 900, size: 72, font: 'Markazi Text', weight: 700, color: '#C23A17', align: 'right', dir: 'rtl', lh: 1.4 },
      { type: 'rect', x: 90, y: 640, w: 900, h: 2, fill: '#D9D7D0' },
      { type: 'text', text: '01  سینیور سوئیسی در متن فارسی\n02  فونت‌های متغیر فارسی — راهنمای عملی\n03  رنگ در چاپ دوارنگی — از ریسو تا دیتا\n04  نمونه‌کار: پوستر جشنواره — بازخوانی سه اثر',
        x: 90, y: 680, w: 900, size: 24, font: 'Vazirmatn', weight: 600, color: '#1A1A1A', align: 'right', dir: 'rtl', lh: 2.4 },
      { type: 'text', text: '«طراحی، دمیدنِ نظم در چیزهایی است که همه‌شان را دیده‌ایم — اما هیچ‌کس ندیده است.»',
        x: 90, y: 950, w: 640, size: 38, font: 'Markazi Text', weight: 500, color: '#1A1A1A', align: 'right', dir: 'rtl', lh: 1.8 },
      { type: 'text', text: '۰۹', x: 760, y: 950, w: 240,
        size: 220, font: 'Markazi Text', weight: 700, color: '#E8E6DF', align: 'center', dir: 'rtl' },
    ],
  },
  {
    id: 'iso', cat: 'poster', w: 1080, h: 1350, bg: '#F2F6FF',
    name: 'هفته دست‌ساز — ایزومتریک', tag: 'دیتا · مدرن',
    desc: 'آمار درشت، نوار شبکه و برنامه‌ی کارگاه‌ها با B Yekan.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1350, fill: '#F2F6FF' },
      { type: 'text', text: 'هفته‌ی دست‌ساز', x: 90, y: 110, w: 900,
        size: 96, font: 'B Yekan', weight: 700, color: '#16264C', align: 'right', dir: 'rtl' },
      { type: 'text', text: 'شش روز در کنار سازندگان: از کاغذ و چوب تا مدار و بافت — هر روز یک مهارت، هر شب یک گفت‌وگو',
        x: 90, y: 260, w: 880, size: 24, font: 'Vazirmatn', weight: 500, color: '#5D6B8A', align: 'right', dir: 'rtl', lh: 1.9 },
      { type: 'rect', x: 90, y: 420, w: 150, h: 150, fill: '#16264C', angle: 45, rx: 8 },
      { type: 'rect', x: 200, y: 420, w: 150, h: 150, fill: '#4C8DFF', angle: 45, rx: 8 },
      { type: 'rect', x: 145, y: 330, w: 150, h: 150, fill: '#FF6B57', angle: 45, rx: 8, opacity: 0.9 },
      { type: 'text', text: '48\n120+\n9-14', x: 540, y: 380, w: 240, size: 52, font: 'Zira Code', weight: 700, color: '#16264C', align: 'left', dir: 'ltr', lh: 1.6 },
      { type: 'text', text: 'کارگاه عملی\nسازنده مهمان\nخرداد ۱۴۰۴', x: 790, y: 385, w: 200, size: 23, font: 'Vazirmatn', weight: 700, color: '#5D6B8A', align: 'right', dir: 'rtl', lh: 2.7 },
      { type: 'svg', src: '/examples/agent-generated/18-isometric-week/lattice-iso.svg',
        x: 90, y: 880, w: 900, opacity: 0.5 },
      { type: 'text', text: 'DAY 1 چاپ دستی   ·   DAY 2 سفال‌گری   ·   DAY 3 بافت   ·   DAY 4 مدار نرم   ·   DAY 5 نجار روی میز',
        x: 90, y: 1110, w: 900, size: 24, font: 'Vazirmatn', weight: 700, color: '#FFFFFF', align: 'right', dir: 'rtl',
        bg: '#16264C', lh: 2.3 },
    ],
  },
  {
    id: 'gradient', cat: 'poster', w: 1080, h: 1350, bg: '#100D1C',
    name: 'سیمفونی رنگ — گرادیان', tag: 'انتزاع · هنری',
    desc: 'لکه‌های نرم، تیتر گرادیانی و کارت‌های شیشه‌ای آمار.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1350, fill: '#100D1C' },
      { type: 'svg', src: '/examples/agent-generated/19-gradient-symphony/blobs.svg',
        x: 0, y: 40, w: 1080, opacity: 0.85 },
      { type: 'text', text: 'سیمفونی رنگ', x: 90, y: 380, w: 900,
        size: 130, font: 'Estedad', weight: 900, color: '#FBBF24', align: 'right', dir: 'rtl', lh: 1.2 },
      { type: 'text', text: 'چهارمین بی‌ینال هنر انتزاعی تهران — سی اثر، پنج سالن، یک تجربه‌ی شنیداری از رنگ',
        x: 90, y: 560, w: 860, size: 27, font: 'Vazirmatn', weight: 500, color: '#E8E2FF', align: 'right', dir: 'rtl', lh: 2 },
      { type: 'rect', x: 90, y: 700, w: 274, h: 190, fill: '#FFFFFF14', stroke: '#FFFFFF2E', strokeWidth: 1.5, rx: 20 },
      { type: 'text', text: '۳۰ اثر', x: 110, y: 730, w: 234, size: 48, font: 'Estedad', weight: 900, color: '#FBBF24', align: 'right', dir: 'rtl' },
      { type: 'rect', x: 403, y: 700, w: 274, h: 190, fill: '#FFFFFF14', stroke: '#FFFFFF2E', strokeWidth: 1.5, rx: 20 },
      { type: 'text', text: '۵ سالن', x: 423, y: 730, w: 234, size: 48, font: 'Estedad', weight: 900, color: '#F472B6', align: 'right', dir: 'rtl' },
      { type: 'rect', x: 716, y: 700, w: 274, h: 190, fill: '#FFFFFF14', stroke: '#FFFFFF2E', strokeWidth: 1.5, rx: 20 },
      { type: 'text', text: '۱۲ روز', x: 736, y: 730, w: 234, size: 48, font: 'Estedad', weight: 900, color: '#A78BFA', align: 'right', dir: 'rtl' },
      { type: 'text', text: '۱ تا ۱۲ تیر ۱۴۰۴ · گالری‌های خیابان هنر — ورود با بلیت روزانه',
        x: 90, y: 1010, w: 900, size: 24, font: 'Vazirmatn', weight: 600, color: '#A79FC4', align: 'right', dir: 'rtl' },
    ],
  },
  {
    id: 'riso', cat: 'poster', w: 1080, h: 1350, bg: '#F6F1E7',
    name: 'صدای خیابان — ریزوگراف', tag: 'چاپی · خیابانی',
    desc: 'بافت هافتون دوارنگ، تیتر B Titr و بلوک شعر با بج‌ها.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1350, fill: '#F6F1E7' },
      { type: 'svg', src: '/examples/agent-generated/20-riso-voice/halftone-riso.svg',
        x: 0, y: 0, w: 1080, opacity: 0.35 },
      { type: 'rect', x: 54, y: 54, w: 972, h: 1242, stroke: '#0038B8', strokeWidth: 3 },
      { type: 'text', text: 'صدای خیابان', x: 110, y: 130, w: 860,
        size: 132, font: 'B Titr', color: '#D63A3C', align: 'right', dir: 'rtl', lh: 1.35 },
      { type: 'text', text: 'شعرهایی که از سکوتِ کف خیابان بلند می‌شوند — بی‌میکروفون، بی‌سن، با یک صندلی و یک نور',
        x: 110, y: 360, w: 840, size: 25, font: 'Vazirmatn', weight: 600, color: '#1C1714', align: 'right', dir: 'rtl', lh: 2 },
      { type: 'rect', x: 110, y: 500, w: 600, h: 260, fill: '#FFF7F2' },
      { type: 'rect', x: 110, y: 500, w: 8, h: 260, fill: '#FF4E50' },
      { type: 'text', text: '«ما بی‌وقفه صدایمان می‌شود —\nاگر جایی برای نشستنِ شعر بماند.»',
        x: 140, y: 530, w: 540, size: 30, font: 'B Nazanin', weight: 700, color: '#1C1714', align: 'right', dir: 'rtl', lh: 2.1 },
      { type: 'text', text: 'هر سه‌شنبه ۱۸:۳۰', x: 750, y: 520, w: 240,
        size: 24, font: 'Vazirmatn', weight: 800, color: '#F6F1E7', align: 'center', dir: 'rtl', bg: '#0038B8', lh: 2.4 },
      { type: 'text', text: 'میدان قزوین · ورودی ۲', x: 750, y: 630, w: 240,
        size: 23, font: 'Vazirmatn', weight: 700, color: '#0038B8', align: 'center', dir: 'rtl', bg: '#F6F1E7', lh: 2.3 },
      { type: 'text', text: 'سازماندهی: گروه شعرِ محلّه — ورود آزاد · MEYDAN 34.2N — 18:30',
        x: 110, y: 1080, w: 860, size: 21, font: 'Vazirmatn', weight: 700, color: '#1C1714', align: 'right', dir: 'rtl',
        bg: '#F6F1E7' },
    ],
  },
  {
    id: 'sale-poster', cat: 'poster', w: 1080, h: 1350, bg: '#FFF3E4',
    name: 'تخفیف پایان فصل', tag: 'فروش · پرانرژی',
    desc: 'درصد غول‌پیکر، سه برچسب قیمت و نوار CTA — برای فروشگاه‌ها.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1350, fill: '#FFF3E4' },
      { type: 'rect', x: 0, y: 0, w: 1080, h: 120, fill: '#D64545' },
      { type: 'text', text: 'گالری لباس «دوخت» — فروش ویژه‌ی پایان فصل', x: 60, y: 30, w: 960,
        size: 34, font: 'Vazirmatn', weight: 800, color: '#FFF3E4', align: 'center', dir: 'rtl', lh: 1.7 },
      { type: 'text', text: '٪۴۰', x: 240, y: 200, w: 600,
        size: 340, font: 'Lalezar', color: '#D64545', align: 'center', dir: 'rtl', lh: 1.1 },
      { type: 'text', text: 'روی تمام کالاهای جدید', x: 190, y: 640, w: 700,
        size: 56, font: 'B Lotus', color: '#2B1D12', align: 'center', dir: 'rtl', lh: 1.5 },
      { type: 'rect', x: 340, y: 760, w: 400, h: 4, fill: '#D64545' },
      { type: 'rect', x: 90, y: 830, w: 270, h: 190, fill: '#FFFFFF', stroke: '#2B1D12', strokeWidth: 3, rx: 16, angle: -3 },
      { type: 'text', text: 'مانتو\nاز ۴۹۰ هزار', x: 105, y: 870, w: 240, size: 30, font: 'Vazirmatn', weight: 700, color: '#2B1D12', align: 'center', dir: 'rtl', lh: 1.9, angle: -3 },
      { type: 'rect', x: 405, y: 830, w: 270, h: 190, fill: '#FFFFFF', stroke: '#2B1D12', strokeWidth: 3, rx: 16 },
      { type: 'text', text: 'پیراهن\nاز ۳۶۰ هزار', x: 420, y: 870, w: 240, size: 30, font: 'Vazirmatn', weight: 700, color: '#2B1D12', align: 'center', dir: 'rtl', lh: 1.9 },
      { type: 'rect', x: 720, y: 830, w: 270, h: 190, fill: '#FFFFFF', stroke: '#2B1D12', strokeWidth: 3, rx: 16, angle: 3 },
      { type: 'text', text: 'شال و روسری\nاز ۱۹۰ هزار', x: 735, y: 870, w: 240, size: 30, font: 'Vazirmatn', weight: 700, color: '#2B1D12', align: 'center', dir: 'rtl', lh: 1.9, angle: 3 },
      { type: 'rect', x: 90, y: 1100, w: 900, h: 110, fill: '#2B1D12', rx: 55 },
      { type: 'text', text: 'تا ۲۸ اسفند · خیابان ولی‌عصر، پلاک ۱۴۰۴ — tel 021-22446688',
        x: 110, y: 1135, w: 860, size: 26, font: 'Zira Code', weight: 700, color: '#FFF3E4', align: 'center', dir: 'ltr', lh: 1.9 },
    ],
  },
  {
    id: 'lecture-poster', cat: 'poster', w: 1080, h: 1350, bg: '#F7F4EE',
    name: 'سخنرانی دانشگاهی', tag: 'آکادمیک · آرام',
    desc: 'سریف رسمی، قاعده‌های ظریف و سه ردیف اطلاعات با فاصله‌ی منظم.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1350, fill: '#F7F4EE' },
      { type: 'text', text: 'دانشگاه تهران — دانشکده‌ی طراحی و معماری', x: 110, y: 110, w: 860,
        size: 24, font: 'Vazirmatn', weight: 600, color: '#5A544B', align: 'right', dir: 'rtl' },
      { type: 'rect', x: 110, y: 170, w: 860, h: 2, fill: '#5A544B' },
      { type: 'text', text: 'سخنرانی ویژه', x: 110, y: 230, w: 860,
        size: 46, font: 'Markazi Text', weight: 600, color: '#7A2E2E', align: 'right', dir: 'rtl' },
      { type: 'text', text: 'خط و شهر؛\nتاریخ‌خوانیِ تابلوهای معابر تهران', x: 110, y: 300, w: 860,
        size: 88, font: 'Markazi Text', weight: 700, color: '#211D18', align: 'right', dir: 'rtl', lh: 1.35 },
      { type: 'text', text: 'از لوح‌های سنگی خیابان لاله‌زار تا تایپوگرافی متروی امروز — چهل سال تغییر حرف در فضای شهری، با اسناد کم‌دیده و نقشه‌های دستی.',
        x: 110, y: 590, w: 780, size: 27, font: 'Vazirmatn', weight: 400, color: '#3B362F', align: 'right', dir: 'rtl', lh: 2.1 },
      { type: 'rect', x: 110, y: 760, w: 860, h: 1.5, fill: '#B9B2A6' },
      { type: 'text', text: 'سخنران\nدکتر مهناز صبا — پژوهشگر تایپوگرافی شهری', x: 110, y: 790, w: 860,
        size: 27, font: 'Vazirmatn', weight: 600, color: '#211D18', align: 'right', dir: 'rtl', lh: 1.9 },
      { type: 'rect', x: 110, y: 900, w: 860, h: 1.5, fill: '#B9B2A6' },
      { type: 'text', text: 'زمان\nسه‌شنبه ۱۲ فروردین — ساعت ۱۶', x: 110, y: 930, w: 860,
        size: 27, font: 'Vazirmatn', weight: 600, color: '#211D18', align: 'right', dir: 'rtl', lh: 1.9 },
      { type: 'rect', x: 110, y: 1040, w: 860, h: 1.5, fill: '#B9B2A6' },
      { type: 'text', text: 'مکان\nتالار شهید قندی، طبقه‌ی دوم — ورود آزاد', x: 110, y: 1070, w: 860,
        size: 27, font: 'Vazirmatn', weight: 600, color: '#211D18', align: 'right', dir: 'rtl', lh: 1.9 },
      { type: 'rect', x: 0, y: 1250, w: 1080, h: 14, fill: '#7A2E2E' },
    ],
  },
  {
    id: 'sport-poster', cat: 'poster', w: 1080, h: 1350, bg: '#0E1420',
    name: 'دوی شهری — ورزشی', tag: 'ورزش · انرژی',
    desc: 'مثلث‌های مورب پرانرژی، فاصله‌ها روی چیپ و خط ثبت‌نام.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1350, fill: '#0E1420' },
      { type: 'triangle', x: 560, y: -80, w: 640, h: 640, fill: '#FF5A3C', angle: 24, opacity: 0.9 },
      { type: 'triangle', x: -120, y: 760, w: 520, h: 520, fill: '#2AA79B', angle: -18, opacity: 0.75 },
      { type: 'text', text: 'راکتر تهران', x: 80, y: 130, w: 500,
        size: 34, font: 'Vazirmatn', weight: 800, color: '#FF5A3C', align: 'right', dir: 'rtl' },
      { type: 'text', text: 'دوی شهری\nبیستم', x: 80, y: 230, w: 700,
        size: 130, font: 'Lalezar', color: '#F4F6FA', align: 'right', dir: 'rtl', lh: 1.25 },
      { type: 'text', text: 'یک صبح، سه مسیر، هزار پا — از میدان آزادی تا پارک وطن',
        x: 80, y: 610, w: 640, size: 27, font: 'Vazirmatn', weight: 600, color: '#B9C2D4', align: 'right', dir: 'rtl', lh: 1.9 },
      { type: 'rect', x: 80, y: 760, w: 270, h: 120, fill: '#141D2E', stroke: '#FF5A3C', strokeWidth: 2, rx: 14 },
      { type: 'text', text: '۵km\nآغازگر', x: 95, y: 790, w: 240, size: 30, font: 'Zira Code', weight: 700, color: '#F4F6FA', align: 'center', dir: 'ltr', lh: 1.7 },
      { type: 'rect', x: 390, y: 760, w: 270, h: 120, fill: '#141D2E', stroke: '#2AA79B', strokeWidth: 2, rx: 14 },
      { type: 'text', text: '10km\nباشگاه‌ها', x: 405, y: 790, w: 240, size: 30, font: 'Zira Code', weight: 700, color: '#F4F6FA', align: 'center', dir: 'ltr', lh: 1.7 },
      { type: 'rect', x: 700, y: 760, w: 300, h: 120, fill: '#FF5A3C', rx: 14 },
      { type: 'text', text: '21km\nنیمه‌ماراتن', x: 715, y: 790, w: 270, size: 30, font: 'Zira Code', weight: 700, color: '#0E1420', align: 'center', dir: 'ltr', lh: 1.7 },
      { type: 'text', text: 'جمعه ۱۵ اردیبهشت · ساعت ۶ صبح · شروع: میدان آزادی',
        x: 80, y: 980, w: 920, size: 28, font: 'Vazirmatn', weight: 700, color: '#F4F6FA', align: 'right', dir: 'rtl' },
      { type: 'rect', x: 80, y: 1090, w: 920, h: 100, fill: '#F4F6FA', rx: 50 },
      { type: 'text', text: 'ثبت‌نام:RACTEHRAN.IR — تا ۱۰ اردیبهشت · مدال و تیشرت رسمی', x: 100, y: 1122, w: 880,
        size: 26, font: 'Zira Code', weight: 700, color: '#0E1420', align: 'center', dir: 'ltr', lh: 1.8 },
    ],
  },

  /* ============ دسته‌ی شبکه‌ی اجتماعی (1080×1080) ============ */
  {
    id: 'quote-post', cat: 'social', w: 1080, h: 1080, bg: '#10214B',
    name: 'پست نقل‌قول', tag: 'اینستاگرام · مربع',
    desc: 'نقل‌قول مرکزی با علامت نقل غول‌آسا و خطوط طلایی — قابل استفاده برای هر متن.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1080, fill: '#10214B' },
      { type: 'rect', x: 90, y: 90, w: 900, h: 900, stroke: '#E8C46B55', strokeWidth: 2 },
      { type: 'text', text: '»', x: 90, y: 90, w: 300,
        size: 260, font: 'Markazi Text', weight: 700, color: '#E8C46B', align: 'center', dir: 'rtl' },
      { type: 'text', text: 'کار خوب، اول از همه\nیک تصمیمِ شجاعانه است؛\nبقیه‌اش فن و ابزار.', x: 140, y: 300, w: 800,
        size: 64, font: 'Markazi Text', weight: 600, color: '#F5F1E6', align: 'center', dir: 'rtl', lh: 1.7 },
      { type: 'rect', x: 440, y: 700, w: 200, h: 3, fill: '#E8C46B' },
      { type: 'text', text: '— یادداشت‌های یک طراح', x: 290, y: 740, w: 500,
        size: 28, font: 'Vazirmatn', weight: 600, color: '#C9D4EA', align: 'center', dir: 'rtl' },
      { type: 'circle', x: 470, y: 840, r: 40, stroke: '#E8C46B', strokeWidth: 2, fill: '' },
      { type: 'text', text: 'روزنامه‌ی دیوار — ستون هفتگی', x: 390, y: 900, w: 300,
        size: 20, font: 'Vazirmatn', weight: 500, color: '#8FA3C9', align: 'center', dir: 'rtl' },
    ],
  },
  {
    id: 'product-post', cat: 'social', w: 1080, h: 1080, bg: '#FAF6F0',
    name: 'معرفی محصول', tag: 'کسب‌وکار · مربع',
    desc: 'کادر جای تصویر، بج «جدید»، قیمت دایره‌ای و سه ویژگی.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1080, fill: '#FAF6F0' },
      { type: 'rect', x: 90, y: 120, w: 560, h: 560, fill: '#EFE7DA', stroke: '#C9BBA6', strokeWidth: 2, rx: 20 },
      { type: 'text', text: 'جای عکس محصول', x: 130, y: 380, w: 480,
        size: 26, font: 'Vazirmatn', weight: 500, color: '#A4977F', align: 'center', dir: 'rtl' },
      { type: 'rect', x: 560, y: 80, w: 210, h: 78, fill: '#1F6E43', rx: 39 },
      { type: 'text', text: 'جدید ۱۴۰۵', x: 575, y: 100, w: 180,
        size: 26, font: 'Vazirmatn', weight: 800, color: '#FAF6F0', align: 'center', dir: 'rtl' },
      { type: 'text', text: 'چای سیاه\nباغ لاهیجان', x: 700, y: 180, w: 330,
        size: 62, font: 'B Lotus', color: '#2B2013', align: 'right', dir: 'rtl', lh: 1.5 },
      { type: 'text', text: 'برداشت بهار، خشک‌کن چوبی، بسته‌بندی کاملاً بازیافت‌پذیر — ۱۰۰ گرمی.',
        x: 700, y: 420, w: 310, size: 23, font: 'Vazirmatn', weight: 500, color: '#6B5B45', align: 'right', dir: 'rtl', lh: 1.9 },
      { type: 'circle', x: 760, y: 560, r: 95, fill: '#1F6E43' },
      { type: 'text', text: '۱۸۵\nهزار تومان', x: 775, y: 600, w: 165,
        size: 30, font: 'Vazirmatn', weight: 800, color: '#FAF6F0', align: 'center', dir: 'rtl', lh: 1.6 },
      { type: 'rect', x: 90, y: 760, w: 900, h: 2, fill: '#C9BBA6' },
      { type: 'text', text: '✓ ارسال سراسری  ✓ پرداخت در محل  ✓ ارجاع ۷ روزه', x: 90, y: 790, w: 900,
        size: 25, font: 'Vazirmatn', weight: 600, color: '#2B2013', align: 'center', dir: 'rtl' },
      { type: 'rect', x: 280, y: 880, w: 520, h: 96, fill: '#2B2013', rx: 48 },
      { type: 'text', text: 'سفارش در دایرکت — @chayelahijan', x: 300, y: 908, w: 480,
        size: 26, font: 'Vazirmatn', weight: 700, color: '#FAF6F0', align: 'center', dir: 'rtl' },
    ],
  },
  {
    id: 'tip-post', cat: 'social', w: 1080, h: 1080, bg: '#16324F',
    name: 'نکته‌ی آموزشی', tag: 'محتوا · مربع',
    desc: 'شماره‌ی درشت، تیتر و توضیح — قالب قابل استفاده برای هر نکته.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1080, fill: '#16324F' },
      { type: 'text', text: '۰۳', x: 60, y: 30, w: 420,
        size: 300, font: 'Estedad', weight: 900, color: '#25476B', align: 'left', dir: 'rtl' },
      { type: 'rect', x: 90, y: 320, w: 230, h: 60, fill: '#F2B441', rx: 30 },
      { type: 'text', text: 'نکته‌ی طراحی', x: 105, y: 333, w: 200,
        size: 24, font: 'Vazirmatn', weight: 800, color: '#16324F', align: 'center', dir: 'rtl' },
      { type: 'text', text: 'کنتراست را جدی بگیرید', x: 90, y: 420, w: 900,
        size: 66, font: 'Estedad', weight: 800, color: '#F4F1EA', align: 'right', dir: 'rtl', lh: 1.4 },
      { type: 'text', text: 'متن روی تصویر را با یک لایه‌ی تیره‌ی نیمه‌شفاف پشت بگذارید؛ حتی فونت ضعیف هم خوانا می‌شود. ساده‌ترین کاری که بیشترین تفاوت را می‌سازد.',
        x: 90, y: 560, w: 880, size: 28, font: 'Vazirmatn', weight: 500, color: '#C6D4E4', align: 'right', dir: 'rtl', lh: 2.1 },
      { type: 'rect', x: 90, y: 780, w: 900, h: 1.5, fill: '#3A5B7F' },
      { type: 'text', text: 'هر دوشنبه — نکته‌های استودیو  ·  #طراحی_فارسی', x: 90, y: 810, w: 900,
        size: 23, font: 'Vazirmatn', weight: 600, color: '#8FA3C9', align: 'right', dir: 'rtl' },
      { type: 'text', text: 'SAVE  ارسال کن به هم‌تیمی‌ات', x: 240, y: 920, w: 600,
        size: 24, font: 'Vazirmatn', weight: 800, color: '#F2B441', align: 'center', dir: 'rtl' },
    ],
  },
  {
    id: 'news-post', cat: 'social', w: 1080, h: 1080, bg: '#FFFFFF',
    name: 'اطلاعیه‌ی خبری', tag: 'خبر · رسمی',
    desc: 'نوار قرمز خبر فوری، تیتر B Titr و ساعت انتشار — برای اطلاعیه‌ها.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1080, fill: '#FFFFFF' },
      { type: 'rect', x: 0, y: 0, w: 1080, h: 110, fill: '#C0392B' },
      { type: 'text', text: 'اطلاعیه فوری', x: 90, y: 26, w: 900,
        size: 40, font: 'B Titr', color: '#FFFFFF', align: 'right', dir: 'rtl' },
      { type: 'text', text: '14:30 · امروز', x: 90, y: 40, w: 900,
        size: 22, font: 'Zira Code', weight: 700, color: '#FFFFFF66', align: 'left', dir: 'ltr' },
      { type: 'text', text: 'تغییر ساعت کاری\nشعبه‌ی مرکزی', x: 90, y: 190, w: 900,
        size: 86, font: 'B Titr', color: '#1C1714', align: 'right', dir: 'rtl', lh: 1.4 },
      { type: 'text', text: 'از شنبه ۱ فروردین، شعبه‌ی مرکزی از ساعت ۹ تا ۱۷ پاسخگوی شماست. پذیرش تلفنی و آنلاین بدون تغییر ادامه دارد.',
        x: 90, y: 440, w: 900, size: 28, font: 'Vazirmatn', weight: 500, color: '#4A443C', align: 'right', dir: 'rtl', lh: 2 },
      { type: 'rect', x: 90, y: 620, w: 900, h: 2, fill: '#E3DFD7' },
      { type: 'text', text: '☎ ۰۲۱-۸۸۷۷۶۶۵۵  ·  shobe-markazi@bank-sample.ir', x: 90, y: 660, w: 900,
        size: 24, font: 'Zira Code', weight: 700, color: '#1C1714', align: 'right', dir: 'ltr' },
      { type: 'rect', x: 90, y: 780, w: 430, h: 130, fill: '#FFF4F2', stroke: '#C0392B', strokeWidth: 2, rx: 12 },
      { type: 'text', text: 'ساعت جدید\n۹:۰۰ تا ۱۷:۰۰', x: 110, y: 810, w: 390, size: 30, font: 'Vazirmatn', weight: 800, color: '#C0392B', align: 'center', dir: 'rtl', lh: 1.8 },
      { type: 'rect', x: 560, y: 780, w: 430, h: 130, fill: '#F5F7FA', stroke: '#1D4ED8', strokeWidth: 2, rx: 12 },
      { type: 'text', text: 'ساعت قدیم\n۸:۰۰ تا ۱۵:۰۰', x: 580, y: 810, w: 390, size: 30, font: 'Vazirmatn', weight: 800, color: '#1D4ED8', align: 'center', dir: 'rtl', lh: 1.8 },
      { type: 'text', text: '@bank-sample · پیام‌رسان‌های رسمی ما', x: 90, y: 970, w: 900,
        size: 21, font: 'Vazirmatn', weight: 500, color: '#8A8378', align: 'center', dir: 'rtl' },
    ],
  },

  /* ============ دسته‌ی استوری و ریلز (1080×1920) ============ */
  {
    id: 'story-sale', cat: 'story', w: 1080, h: 1920, bg: '#1B0F2E',
    name: 'استوری جشنواره‌ی فروش', tag: 'استوری · فروش',
    desc: 'شمارش معکوس، درصد دایره‌ای و دکمه‌ی CTA — عمودی کامل.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1920, fill: '#1B0F2E' },
      { type: 'circle', x: 540, y: 520, r: 360, stroke: '#A78BFA', strokeWidth: 3, fill: '' },
      { type: 'text', text: '٪۳۵', x: 340, y: 330, w: 400,
        size: 200, font: 'Lalezar', color: '#F2B441', align: 'center', dir: 'rtl', lh: 1.1 },
      { type: 'text', text: 'تخفیف روی همه‌ی\nدوره‌های آموزشی', x: 140, y: 920, w: 800,
        size: 72, font: 'Estedad', weight: 900, color: '#F4F1EA', align: 'center', dir: 'rtl', lh: 1.5 },
      { type: 'rect', x: 140, y: 1180, w: 260, h: 140, fill: '#2A1B45', stroke: '#A78BFA55', strokeWidth: 2, rx: 16 },
      { type: 'text', text: '۲ روز', x: 155, y: 1225, w: 230, size: 40, font: 'Vazirmatn', weight: 800, color: '#F4F1EA', align: 'center', dir: 'rtl' },
      { type: 'rect', x: 410, y: 1180, w: 260, h: 140, fill: '#2A1B45', stroke: '#A78BFA55', strokeWidth: 2, rx: 16 },
      { type: 'text', text: '۱۲ ساعت', x: 425, y: 1225, w: 230, size: 40, font: 'Vazirmatn', weight: 800, color: '#F4F1EA', align: 'center', dir: 'rtl' },
      { type: 'rect', x: 680, y: 1180, w: 260, h: 140, fill: '#2A1B45', stroke: '#A78BFA55', strokeWidth: 2, rx: 16 },
      { type: 'text', text: '۴۵ دقیقه', x: 695, y: 1225, w: 230, size: 40, font: 'Vazirmatn', weight: 800, color: '#F4F1EA', align: 'center', dir: 'rtl' },
      { type: 'rect', x: 220, y: 1450, w: 640, h: 130, fill: '#F2B441', rx: 65 },
      { type: 'text', text: 'همین حالا ثبت‌نام کن', x: 240, y: 1492, w: 600,
        size: 42, font: 'Vazirmatn', weight: 800, color: '#1B0F2E', align: 'center', dir: 'rtl' },
      { type: 'text', text: '↑ پایین را بکش — کد تخفیف: NOV35', x: 240, y: 1650, w: 600,
        size: 26, font: 'Vazirmatn', weight: 600, color: '#A78BFA', align: 'center', dir: 'rtl' },
      { type: 'text', text: '@academy.sample', x: 340, y: 1770, w: 400,
        size: 24, font: 'Zira Code', weight: 700, color: '#6D5B9E', align: 'center', dir: 'ltr' },
    ],
  },
  {
    id: 'story-podcast', cat: 'story', w: 1080, h: 1920, bg: '#101820',
    name: 'استوری پادکست', tag: 'استوری · صوت',
    desc: 'جلد قسمت، میکروفون هندسی و سه پلتفرم شنیدن.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1920, fill: '#101820' },
      { type: 'rect', x: 0, y: 620, w: 1080, h: 4, fill: '#39D98A' },
      { type: 'text', text: 'قسمت ۲۴', x: 90, y: 200, w: 900,
        size: 30, font: 'Zira Code', weight: 700, color: '#39D98A', align: 'right', dir: 'ltr' },
      { type: 'text', text: 'صدای شهر', x: 90, y: 260, w: 900,
        size: 130, font: 'Estedad', weight: 900, color: '#F4F6FA', align: 'right', dir: 'rtl', lh: 1.3 },
      { type: 'text', text: 'گفت‌وگو با صداهایی که در ترافیک گم می‌شوند — قسمت ویژه‌ی ۹۰ دقیقه‌ای',
        x: 90, y: 480, w: 860, size: 28, font: 'Vazirmatn', weight: 500, color: '#9FB0C4', align: 'right', dir: 'rtl', lh: 1.9 },
      { type: 'circle', x: 420, y: 760, r: 120, fill: '#39D98A' },
      { type: 'rect', x: 522, y: 800, w: 26, h: 90, fill: '#101820', rx: 12, angle: 0 },
      { type: 'text', text: 'مهمان: نیلوفر آرام — مستندساز صوتی', x: 90, y: 960, w: 900,
        size: 30, font: 'Vazirmatn', weight: 700, color: '#F4F6FA', align: 'right', dir: 'rtl' },
      { type: 'rect', x: 90, y: 1120, w: 900, h: 96, fill: '#1A2530', rx: 48 },
      { type: 'text', text: '▶ شنیدن در کست‌باکس', x: 110, y: 1150, w: 860,
        size: 32, font: 'Vazirmatn', weight: 700, color: '#39D98A', align: 'center', dir: 'rtl' },
      { type: 'rect', x: 90, y: 1250, w: 900, h: 96, fill: '#1A2530', rx: 48 },
      { type: 'text', text: '▶ شنیدن در اسپاتیفای', x: 110, y: 1280, w: 860,
        size: 32, font: 'Vazirmatn', weight: 700, color: '#9FB0C4', align: 'center', dir: 'rtl' },
      { type: 'rect', x: 90, y: 1380, w: 900, h: 96, fill: '#1A2530', rx: 48 },
      { type: 'text', text: '▶ شنیدن در اپل پادکست', x: 110, y: 1410, w: 860,
        size: 32, font: 'Vazirmatn', weight: 700, color: '#9FB0C4', align: 'center', dir: 'rtl' },
      { type: 'rect', x: 90, y: 1600, w: 500, h: 10, fill: '#2A3844', rx: 5 },
      { type: 'rect', x: 90, y: 1600, w: 180, h: 10, fill: '#39D98A', rx: 5 },
      { type: 'text', text: '۳۸:۲۰ / ۹۰:۰۰', x: 90, y: 1625, w: 500,
        size: 20, font: 'Zira Code', weight: 700, color: '#5E7086', align: 'left', dir: 'ltr' },
    ],
  },
  {
    id: 'story-event', cat: 'story', w: 1080, h: 1920, bg: '#F3EFE6',
    name: 'استوری رویداد امروز', tag: 'استوری · یادآوری',
    desc: '«امروز» غول‌آسا، ساعت درشت و نقطه‌ی مکان — یادآور روز رویداد.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1080, h: 1920, fill: '#F3EFE6' },
      { type: 'circle', x: 90, y: 240, r: 9, fill: '#D64545' },
      { type: 'text', text: 'رویداد امروز', x: 120, y: 220, w: 500,
        size: 30, font: 'Vazirmatn', weight: 800, color: '#D64545', align: 'right', dir: 'rtl' },
      { type: 'text', text: 'امروز', x: 90, y: 320, w: 900,
        size: 220, font: 'B Titr', color: '#1C1714', align: 'right', dir: 'rtl', lh: 1.3 },
      { type: 'text', text: 'نشست فصلانه‌ی انجمن عکاسان', x: 90, y: 640, w: 900,
        size: 56, font: 'B Lotus', color: '#3B362F', align: 'right', dir: 'rtl', lh: 1.5 },
      { type: 'rect', x: 90, y: 800, w: 900, h: 3, fill: '#C9C2B2' },
      { type: 'text', text: '۱۶:۰۰', x: 90, y: 840, w: 400,
        size: 120, font: 'Zira Code', weight: 700, color: '#D64545', align: 'right', dir: 'ltr' },
      { type: 'text', text: 'تا ساعت ۲۰', x: 90, y: 1010, w: 400,
        size: 30, font: 'Vazirmatn', weight: 600, color: '#8A8378', align: 'right', dir: 'rtl' },
      { type: 'circle', x: 130, y: 1180, r: 16, fill: '#1D4ED8' },
      { type: 'text', text: 'خانه‌ی هنرمندان ایران\nخیابان ایرانشهر، شماره‌ی ۱۲', x: 170, y: 1150, w: 700,
        size: 32, font: 'Vazirmatn', weight: 700, color: '#1C1714', align: 'right', dir: 'rtl', lh: 1.9 },
      { type: 'rect', x: 240, y: 1400, w: 600, h: 130, fill: '#1C1714', rx: 65 },
      { type: 'text', text: 'ثبت حضور در استوری', x: 260, y: 1444, w: 560,
        size: 36, font: 'Vazirmatn', weight: 800, color: '#F3EFE6', align: 'center', dir: 'rtl' },
      { type: 'text', text: 'پاسخ «می‌آیم» کافی است — جای شما رزرو می‌شود', x: 140, y: 1580, w: 800,
        size: 24, font: 'Vazirmatn', weight: 500, color: '#8A8378', align: 'center', dir: 'rtl' },
    ],
  },

  /* ============ دسته‌ی کارت ویزیت (1050×600 — ۹×۵ سانتی‌متر ۳۰۰dpi) ============ */
  {
    id: 'card-classic', cat: 'card', w: 1050, h: 600, bg: '#FFFFFF',
    name: 'کارت ویزیت کلاسیک', tag: '۹×۵cm · رسمی',
    desc: 'نام سریف در مرکز، نوار طلایی و مشخصات تماس منظم.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1050, h: 600, fill: '#FFFFFF' },
      { type: 'rect', x: 40, y: 40, w: 970, h: 520, stroke: '#C9A227', strokeWidth: 2 },
      { type: 'circle', x: 475, y: 80, r: 52, stroke: '#C9A227', strokeWidth: 2, fill: '' },
      { type: 'text', text: 'ک', x: 495, y: 105, w: 60,
        size: 52, font: 'B Nazanin', weight: 700, color: '#C9A227', align: 'center', dir: 'rtl' },
      { type: 'text', text: 'آرش کمانگیر', x: 275, y: 210, w: 500,
        size: 54, font: 'B Nazanin', weight: 700, color: '#1C1714', align: 'center', dir: 'rtl' },
      { type: 'text', text: 'مدیر هنری — استودیو نگارخانه', x: 275, y: 300, w: 500,
        size: 26, font: 'Vazirmatn', weight: 500, color: '#6B6459', align: 'center', dir: 'rtl' },
      { type: 'rect', x: 425, y: 360, w: 200, h: 3, fill: '#C9A227' },
      { type: 'text', text: '0912 345 6789  ·  arash@negarkhaneh.ir', x: 175, y: 400, w: 700,
        size: 22, font: 'Zira Code', weight: 700, color: '#1C1714', align: 'center', dir: 'ltr' },
      { type: 'text', text: 'تهران، خیابان انقلاب، کوچه‌ی هنر، پلاک ۹', x: 175, y: 450, w: 700,
        size: 21, font: 'Vazirmatn', weight: 500, color: '#6B6459', align: 'center', dir: 'rtl' },
    ],
  },
  {
    id: 'card-modern', cat: 'card', w: 1050, h: 600, bg: '#0F1622',
    name: 'کارت ویزیت مدرن', tag: '۹×۵cm · تیره',
    desc: 'زمینه‌ی تیره، نوار رنگی عمودی و تایپ هندسی — برای مشاغل خلاق.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1050, h: 600, fill: '#0F1622' },
      { type: 'rect', x: 0, y: 0, w: 14, h: 600, fill: '#34D399' },
      { type: 'circle', x: 840, y: -60, r: 150, fill: '#16212F' },
      { type: 'circle', x: 930, y: 420, r: 90, fill: '#16212F' },
      { type: 'text', text: 'سارا نیک‌روش', x: 80, y: 140, w: 800,
        size: 58, font: 'Estedad', weight: 800, color: '#F4F6FA', align: 'right', dir: 'rtl' },
      { type: 'text', text: 'توسعه‌دهنده‌ی فرانت‌اند', x: 80, y: 240, w: 800,
        size: 30, font: 'Vazirmatn', weight: 600, color: '#34D399', align: 'right', dir: 'rtl' },
      { type: 'rect', x: 80, y: 320, w: 120, h: 4, fill: '#34D399' },
      { type: 'text', text: '0935 111 2233  ·  sara@devsample.ir', x: 80, y: 370, w: 800,
        size: 24, font: 'Zira Code', weight: 700, color: '#F4F6FA', align: 'right', dir: 'ltr' },
      { type: 'text', text: 'github/saranik — Linked:in/saranik', x: 80, y: 430, w: 800,
        size: 22, font: 'Zira Code', weight: 500, color: '#5E7086', align: 'right', dir: 'ltr' },
    ],
  },

  /* ============ دسته‌ی بنر و کاور ============ */
  {
    id: 'yt-thumb', cat: 'banner', w: 1280, h: 720, bg: '#111827',
    name: 'بندانگشتی یوتیوب', tag: '1280×720 · ویدیو',
    desc: 'تیتر کوتاهِ هشت‌کلمه‌ای با هایلایت، فلش قرمز و جای صورت.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1280, h: 720, fill: '#111827' },
      { type: 'rect', x: 60, y: 110, w: 700, h: 110, fill: '#FACC15', angle: -1.5 },
      { type: 'text', text: 'پوستر رایگان', x: 80, y: 130, w: 660,
        size: 80, font: 'Lalezar', color: '#111827', align: 'right', dir: 'rtl', angle: -1.5 },
      { type: 'text', text: 'طراحی کن!', x: 80, y: 240, w: 660,
        size: 110, font: 'Lalezar', color: '#FFFFFF', align: 'right', dir: 'rtl' },
      { type: 'text', text: 'در ۱۰ دقیقه — با فونت‌های آزاد', x: 80, y: 420, w: 640,
        size: 36, font: 'Vazirmatn', weight: 700, color: '#9CA3AF', align: 'right', dir: 'rtl' },
      { type: 'triangle', x: 760, y: 480, w: 150, h: 120, fill: '#EF4444', angle: -20 },
      { type: 'circle', x: 950, y: 170, r: 160, fill: '#1F2937', stroke: '#FACC15', strokeWidth: 4 },
      { type: 'text', text: 'چهره‌ی\nمجری', x: 985, y: 280, w: 250,
        size: 40, font: 'Vazirmatn', weight: 700, color: '#6B7280', align: 'center', dir: 'rtl', lh: 1.6 },
      { type: 'rect', x: 60, y: 620, w: 240, h: 56, fill: '#EF4444', rx: 28 },
      { type: 'text', text: 'قسمت ۱۲', x: 72, y: 632, w: 216,
        size: 28, font: 'Vazirmatn', weight: 800, color: '#FFFFFF', align: 'center', dir: 'rtl' },
    ],
  },
  {
    id: 'web-banner', cat: 'banner', w: 1920, h: 1080, bg: '#0E1B2E',
    name: 'بنر وب / هیرو', tag: '1920×1080 · لندینگ',
    desc: 'تیتر محصول، توضیح یک‌خطی، دکمه‌ی CTA و نقاط هندسی سمت چپ.',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1920, h: 1080, fill: '#0E1B2E' },
      { type: 'circle', x: 1250, y: 120, r: 260, fill: '#122644' },
      { type: 'circle', x: 1450, y: 520, r: 180, fill: '#143258' },
      { type: 'circle', x: 1180, y: 700, r: 120, fill: '#1A3D6B' },
      { type: 'rect', x: 1290, y: 240, w: 60, h: 60, fill: '#22D3EE', rx: 12, angle: 12 },
      { type: 'rect', x: 1420, y: 420, w: 44, h: 44, fill: '#F2B441', rx: 10, angle: -14 },
      { type: 'text', text: 'پول‌یار', x: 120, y: 130, w: 500,
        size: 44, font: 'Estedad', weight: 900, color: '#F4F6FA', align: 'right', dir: 'rtl' },
      { type: 'text', text: 'پول‌هایت را\nدستِ خودت بگیر', x: 120, y: 300, w: 900,
        size: 110, font: 'Estedad', weight: 900, color: '#F4F6FA', align: 'right', dir: 'rtl', lh: 1.4 },
      { type: 'text', text: 'مدیریت حساب، بودجه‌بندی هوشمند و کارت اعتباری — در یک اپلیکیشن ایرانی، بدون کارمزد پنهان.',
        x: 120, y: 620, w: 760, size: 32, font: 'Vazirmatn', weight: 500, color: '#9FB0C4', align: 'right', dir: 'rtl', lh: 2 },
      { type: 'rect', x: 120, y: 790, w: 380, h: 110, fill: '#22D3EE', rx: 55 },
      { type: 'text', text: 'رایگان شروع کن', x: 140, y: 822, w: 340,
        size: 36, font: 'Vazirmatn', weight: 800, color: '#0E1B2E', align: 'center', dir: 'rtl' },
      { type: 'rect', x: 540, y: 790, w: 380, h: 110, stroke: '#3A5B7F', strokeWidth: 2, rx: 55, fill: '' },
      { type: 'text', text: 'دموی سه‌دقیقه‌ای', x: 560, y: 822, w: 340,
        size: 36, font: 'Vazirmatn', weight: 700, color: '#F4F6FA', align: 'center', dir: 'rtl' },
      { type: 'text', text: 'بیش از ۴۰ هزار کاربر فعال — امتیاز ۴.۸ در کافه‌بازار', x: 120, y: 960, w: 900,
        size: 24, font: 'Vazirmatn', weight: 600, color: '#5E7086', align: 'right', dir: 'rtl' },
    ],
  },
  {
    id: 'linkedin-cover', cat: 'banner', w: 1584, h: 396, bg: '#0A2540',
    name: 'کاور پروفایل حرفه‌ای', tag: '1584×396 · لینکدین',
    desc: 'بنر باریک پروفایل: تخصص یک‌خطی، سه مهارت و جای عکس (راست‌دقت برای آواتار).',
    objects: [
      { type: 'rect', x: 0, y: 0, w: 1584, h: 396, fill: '#0A2540' },
      { type: 'rect', x: 1250, y: 0, w: 334, h: 396, fill: '#0A2540' },
      { type: 'text', text: 'جای آواتار', x: 1290, y: 150, w: 250,
        size: 26, font: 'Vazirmatn', weight: 500, color: '#3E5C76', align: 'center', dir: 'rtl' },
      { type: 'text', text: 'طراح تجربه‌ی کاربری', x: 90, y: 70, w: 1000,
        size: 64, font: 'Estedad', weight: 800, color: '#F4F6FA', align: 'right', dir: 'rtl' },
      { type: 'text', text: 'از پژوهش کاربر تا دیزاین‌سیستم — هشت سال، بانک و سلامت و آموزش',
        x: 90, y: 180, w: 1000, size: 30, font: 'Vazirmatn', weight: 500, color: '#8FB3D9', align: 'right', dir: 'rtl' },
      { type: 'rect', x: 90, y: 280, w: 220, h: 56, fill: '#143A5E', rx: 28 },
      { type: 'text', text: 'UX Research', x: 100, y: 294, w: 200,
        size: 24, font: 'Zira Code', weight: 700, color: '#7FD1C8', align: 'center', dir: 'ltr' },
      { type: 'rect', x: 330, y: 280, w: 220, h: 56, fill: '#143A5E', rx: 28 },
      { type: 'text', text: 'Design System', x: 340, y: 294, w: 200,
        size: 24, font: 'Zira Code', weight: 700, color: '#F2B441', align: 'center', dir: 'ltr' },
      { type: 'rect', x: 570, y: 280, w: 220, h: 56, fill: '#143A5E', rx: 28 },
      { type: 'text', text: 'Figma / Rtl', x: 580, y: 294, w: 200,
        size: 24, font: 'Zira Code', weight: 700, color: '#C9A2FF', align: 'center', dir: 'ltr' },
    ],
  },
];

export const TemplateCats = [
  ['همه', 'all'], ['پوستر', 'poster'], ['شبکه‌ی اجتماعی', 'social'],
  ['استوری و ریلز', 'story'], ['کارت ویزیت', 'card'], ['بنر و کاور', 'banner'],
];

export const StudioTemplates = { list: TEMPLATES };

export function templatesByCat(cat) {
  return cat === 'all' ? TEMPLATES : TEMPLATES.filter(t => t.cat === cat);
}

/* ---------- اعمال قالب روی بوم ---------- */
export async function applyTemplate(tpl) {
  const F = window.fabric;
  const AppI = window.App;
  AppI.newDoc(tpl.w || 1080, tpl.h || 1350, tpl.bg || '#ffffff');
  for (const o of tpl.objects) {
    if (o.type === 'rect') {
      const r = new F.Rect({ left: o.x, top: o.y, width: o.w, height: o.h,
        fill: o.fill || 'transparent', stroke: o.stroke, strokeWidth: o.strokeWidth || 0,
        rx: o.rx || 0, ry: o.rx || 0, angle: o.angle || 0, opacity: o.opacity ?? 1 });
      AppI.canvas.add(r);
    } else if (o.type === 'circle') {
      const c = new F.Circle({ left: o.x, top: o.y, radius: o.r,
        fill: o.fill || 'transparent', stroke: o.stroke, strokeWidth: o.strokeWidth || 0,
        opacity: o.opacity ?? 1 });
      AppI.canvas.add(c);
    } else if (o.type === 'triangle') {
      const t = new F.Triangle({ left: o.x, top: o.y, width: o.w, height: o.h,
        fill: o.fill || 'transparent', stroke: o.stroke, strokeWidth: o.strokeWidth || 0,
        angle: o.angle || 0, opacity: o.opacity ?? 1 });
      AppI.canvas.add(t);
    } else if (o.type === 'text') {
      const t = new F.Textbox(o.text, {
        left: o.x, top: o.y, width: o.w, fontSize: o.size,
        fontFamily: o.font, fontWeight: o.weight || 400,
        textAlign: o.align, direction: o.dir || 'rtl', lineHeight: o.lh || 1.8,
        fill: o.color, textBackgroundColor: o.bg || '', angle: o.angle || 0,
        opacity: o.opacity ?? 1,
      });
      AppI.canvas.add(t);
    } else if (o.type === 'svg') {
      const svg = await fetch(o.src).then(r => r.text());
      await new Promise((resolve) => {
        F.loadSVGFromString(svg, (objects, options) => {
          const g = F.util.groupSVGElements(objects, options);
          g.scaleToWidth(o.w);
          g.set({ left: o.x, top: o.y, opacity: o.opacity ?? 1 });
          AppI.canvas.add(g);
          resolve();
        });
      });
    }
  }
  AppI.canvas.requestRenderAll();
  AppI.snapshot(); AppI.refreshLayers(); AppI.updateStatus(); AppI.zoomFit();
  window.App.toast(`قالب «${tpl.name}» بارگذاری شد — همه‌ی لایه‌ها ویرایش‌پذیرند`);
}

/* ---------- پیش‌نمایش واقعی قالب (رندر روی بوم موقت) ---------- */
export async function renderTemplateThumb(tpl, W = 240) {
  const F = window.fabric;
  const w0 = tpl.w || 1080, h0 = tpl.h || 1350;
  const scale = W / w0;
  const H = Math.round(h0 * scale);
  const c = new F.Canvas(null, { width: W, height: H, backgroundColor: tpl.bg || '#ffffff',
    renderOnAddRemove: false });
  for (const o of tpl.objects) {
    try {
      if (o.type === 'rect') {
        c.add(new F.Rect({ left: o.x * scale, top: o.y * scale, width: o.w * scale,
          height: o.h * scale, fill: o.fill || 'transparent', stroke: o.stroke,
          strokeWidth: (o.strokeWidth || 0) * scale, rx: o.rx || 0, ry: o.rx || 0,
          angle: o.angle || 0, opacity: o.opacity ?? 1 }));
      } else if (o.type === 'circle') {
        c.add(new F.Circle({ left: o.x * scale, top: o.y * scale, radius: o.r * scale,
          fill: o.fill || 'transparent', stroke: o.stroke,
          strokeWidth: (o.strokeWidth || 0) * scale, opacity: o.opacity ?? 1 }));
      } else if (o.type === 'triangle') {
        c.add(new F.Triangle({ left: o.x * scale, top: o.y * scale, width: o.w * scale,
          height: o.h * scale, fill: o.fill || 'transparent', angle: o.angle || 0,
          opacity: o.opacity ?? 1 }));
      } else if (o.type === 'text') {
        c.add(new F.Textbox(o.text, {
          left: o.x * scale, top: o.y * scale, width: o.w * scale,
          fontSize: Math.max(6, o.size * scale), fontFamily: o.font,
          fontWeight: o.weight || 400, textAlign: o.align, direction: o.dir || 'rtl',
          lineHeight: o.lh || 1.8, fill: o.color, textBackgroundColor: o.bg || '',
          angle: o.angle || 0, opacity: o.opacity ?? 1, selectable: false, evented: false,
        }));
      } else if (o.type === 'svg') {
        // جای‌گذار ظریف برای الگوها — پیش‌نمایش نمی‌خواهد فایل svg را بکشد
        c.add(new F.Rect({ left: o.x * scale, top: o.y * scale, width: o.w * scale,
          height: (o.h || o.w * 0.28) * scale, fill: 'rgba(128,128,128,.12)',
          stroke: 'rgba(128,128,128,.45)', strokeWidth: 1, strokeDashArray: [4, 4] }));
      }
    } catch (e) { /* single-object failure must not break the whole thumb */ }
  }
  c.renderAll();
  const url = c.toDataURL({ format: 'png', multiplier: 1 });
  c.dispose();
  return url;
}
