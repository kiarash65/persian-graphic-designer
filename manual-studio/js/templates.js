// templates.js — قالب‌های آماده‌ی فارسی برای استودیو: ۸ سبک متمایز که به‌صورت
// لایه‌های واقعی و ویرایش‌پذیر روی بوم می‌نشینند. فونت‌ها از کاتالوگ مشترک،
// الگوها از assets الگوی مخزن. هیچ تصویری از بیرون نمی‌آید.
const TEMPLATES = [
  {
    id: 'brutalist', name: 'بروتالیست تایپوگرافی', tag: 'مدرن · سوئیسی',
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
    id: 'neon', name: 'شب‌های کد', tag: 'نئون · سینت‌ویو',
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
    id: 'nastaliq', name: 'هفت‌اورنگ — نستعلیق لوکس', tag: 'سنت · اشرافی',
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
    id: 'memphis', name: 'ممفیس پاپ — جشنواره', tag: 'پاپ · بازیگوش',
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
    id: 'editorial', name: 'فصلنامه طراحی — ادیتوریال', tag: 'مینیمال · مجله',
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
    id: 'iso', name: 'هفته دست‌ساز — ایزومتریک', tag: 'دیتا · مدرن',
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
    id: 'gradient', name: 'سیمفونی رنگ — گرادیان', tag: 'انتزاع · هنری',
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
    id: 'riso', name: 'صدای خیابان — ریزوگراف', tag: 'چاپی · خیابانی',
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
];

export const StudioTemplates = { list: TEMPLATES };

export async function applyTemplate(tpl) {
  const F = window.fabric;
  const AppI = window.App;
  AppI.newDoc(1080, 1350, '#ffffff');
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
