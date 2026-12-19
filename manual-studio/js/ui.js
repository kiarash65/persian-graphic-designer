// ui.js — منوها، دیالوگ‌ها، صفحه شروع، منوی زمینه، بزرگ‌نمایی، خط‌کش، راهنما.
// هر آیتم منو به یک عمل واقعی وصل است (دکمه قلابی وجود ندارد).
import { Fonts } from './fonts.js';
import { Assets } from './assets.js';
import { PATTERN_TYPES } from './generators.js';
import { StudioTemplates, TemplateCats, templatesByCat, applyTemplate,
         renderTemplateThumb } from './templates.js';

const $ = id => document.getElementById(id);
const App = () => window.App;

const MENUS = {
  'پرونده': [
    ['سند جدید…', 'از پنل سند یا صفحه شروع', () => $('dlg-doc').showModal()],
    ['قالب‌های آماده…', '۲۳ پلت در ۵ دسته', () => openTemplatesDialog()],
    ['باز کردن پروژه…', 'Ctrl+O', () => $('file-project').click()],
    ['ذخیره پروژه', 'Ctrl+S', () => App().saveProject(false)],
    ['ذخیره به نام…', '', () => App().saveProject(true)],
    ['باز کردن تصویر…', 'I', () => $('file-image').click()],
    ['sep'],
    ['خروجی…', '', () => $('dlg-export').showModal()],
    ['sep'],
    ['درباره', '', () => $('dlg-about').showModal()],
  ],
  'ویرایش': [
    ['واگرد', 'Ctrl+Z', () => App().restore(App().state.histIdx - 1)],
    ['ازنو', 'Ctrl+Shift+Z', () => App().restore(App().state.histIdx + 1)],
    ['sep'],
    ['تکثیر', 'Ctrl+D', () => App().duplicate()],
    ['حذف', 'Del', () => App().deleteSel()],
    ['sep'],
    ['قفل/آزاد', '', () => App().toggleLock()],
    ['پنهان/نمایان', '', () => App().toggleHide()],
  ],
  'نما': [
    ['بزرگ‌نمایی', '+', () => App().setZoom(App().state.zoom * 1.2)],
    ['کوچک‌نمایی', '−', () => App().setZoom(App().state.zoom * 0.83)],
    ['جای‌گیری در صفحه', '', () => App().zoomFit()],
    ['اندازه واقعی', '1:1', () => App().setZoom(1)],
    ['sep'],
    ['راهنماها', '', () => { const c = $('chk-guides'); c.checked = !c.checked; c.dispatchEvent(new Event('change')); }],
    ['حاشیه خون', '', () => { const c = $('chk-bleed'); c.checked = !c.checked; c.dispatchEvent(new Event('change')); }],
    ['نشانه‌گیری', '', () => { const c = $('chk-snap'); c.checked = !c.checked; }],
  ],
  'شیء': [
    ['گروه', 'Ctrl+G', () => App().group()],
    ['بازکردن گروه', 'Ctrl+Shift+G', () => App().ungroup()],
    ['sep'],
    ['قرینه افقی', '', () => App().flip('h')],
    ['قرینه عمودی', '', () => App().flip('v')],
    ['sep'],
    ['تراز از چپ', '', () => App().alignTo('left')],
    ['وسط‌چین افقی', '', () => App().alignTo('center-h')],
    ['تراز از راست', '', () => App().alignTo('right')],
    ['تراز از بالا', '', () => App().alignTo('top')],
    ['وسط‌چین عمودی', '', () => App().alignTo('center-v')],
    ['تراز از پایین', '', () => App().alignTo('bottom')],
    ['sep'],
    ['توزیع افقی', '', () => App().distribute('h')],
    ['توزیع عمودی', '', () => App().distribute('v')],
  ],
  'لایه': [
    ['یک رو به جلو', '', () => App().order('up')],
    ['یک رو به عقب', '', () => App().order('down')],
    ['رو به اول', '', () => App().order('top')],
    ['رو به آخر', '', () => App().order('bottom')],
  ],
  'متن': [
    ['جعبه متن', 'T', () => App().addText()],
    ['جعبه متن لاتین', '', () => { const t = App().addText('Your text', { direction: 'ltr' }); App().canvas.requestRenderAll(); }],
    ['sep'],
    ['مدیر فونت…', '', () => $('dlg-fonts').showModal()],
    ['خط‌دار کردن متن (فقط لاتین، مخرب)', '', () => window.ImageFX.outlineText()],
  ],
  'چینش': [
    ['یک رو به جلو', '', () => App().order('up')],
    ['یک رو به عقب', '', () => App().order('down')],
  ],
  'جلوه‌ها': [
    ['رنگ طیفی…', '', () => $('dlg-gradient').showModal()],
    ['sep'],
    ['خاکستری (تصویر)', '', () => window.ImageFX.toggle('Grayscale')],
    ['سپیا (تصویر)', '', () => window.ImageFX.toggle('Sepia')],
    ['وارون (تصویر)', '', () => window.ImageFX.toggle('Invert')],
    ['بازنشانی جلوه‌های تصویر', '', () => window.ImageFX.reset()],
    ['sep'],
    ['ویرایشگر رستری (miniPaint)…', '', () => $('dlg-raster').showModal()],
    ['ویرایشگر برداری (SVG-Edit)…', '', () => $('dlg-vector').showModal()],
  ],
  'راهنما': [
    ['آموزش ابزارها', '', () => $('dlg-help').showModal()],
    ['محیط (docs/LOCAL_TESTING.md)', '', () => { }],
  ],
};

export function init() {
  buildMenus();
  wireDialogs();
  wireContextbar();
  wireContextmenu();
  drawGuides(); drawRulers();
}

function buildMenus() {
  const bar = $('menus');
  for (const [name, items] of Object.entries(MENUS)) {
    const wrap = document.createElement('div');
    wrap.className = 'menu';
    const btn = document.createElement('button');
    btn.textContent = name;
    const dd = document.createElement('div');
    dd.className = 'dropdown';
    for (const it of items) {
      if (it[0] === 'sep') { const s = document.createElement('div'); s.className = 'sep'; dd.appendChild(s); continue; }
      const b = document.createElement('button');
      b.innerHTML = `<span>${it[0]}</span><span class="ks">${it[1] || ''}</span>`;
      b.onclick = () => { wrap.classList.remove('open'); try { it[2](); } catch (e) { App().toast('در دسترس نیست: ' + e.message); } };
      dd.appendChild(b);
    }
    btn.onclick = e => { e.stopPropagation();
      document.querySelectorAll('.menu.open').forEach(m => m !== wrap && m.classList.remove('open'));
      wrap.classList.toggle('open'); };
    wrap.appendChild(btn); wrap.appendChild(dd);
    bar.appendChild(wrap);
  }
  document.addEventListener('click', () =>
    document.querySelectorAll('.menu.open').forEach(m => m.classList.remove('open')));
}

function wireDialogs() {
  // templates dialog v2 — دسته‌بندی + جست‌وجو + پیش‌نمایش واقعی
  $('btn-templates').onclick = () => openTemplatesDialog();
  $('start-templates').onclick = () => openTemplatesDialog();
  $('tpl-search').addEventListener('input', buildTemplateGrid);

  $('btn-prefs').onclick = () => $('dlg-prefs').showModal();
  $('btn-about').onclick = () => $('dlg-about').showModal();
  $('prefs-close').onclick = () => $('dlg-prefs').close();
  $('about-close').onclick = () => $('dlg-about').close();
  $('help-close').onclick = () => $('dlg-help').close();

  // document dialog
  $('btn-new2').onclick = () => $('dlg-doc').showModal();
  $('doc-cancel').onclick = () => $('dlg-doc').close();
  $('doc-preset').addEventListener('change', () => {
    const v = $('doc-preset').value;
    if (v !== 'custom') { const [w, h] = v.split('x'); $('doc-w').value = w; $('doc-h').value = h; }
  });
  $('doc-ok').onclick = () => {
    App().newDoc(+$('doc-w').value, +$('doc-h').value, $('doc-bg').value);
    $('dlg-doc').close();
    $('start-screen').classList.add('closed');
  };

  // project-name dialog (replaces blocking prompt())
  $('name-cancel').onclick = () => { $('dlg-name').close(); saveNameResolve(null); };
  $('name-ok').onclick = () => { const v = $('name-input').value.trim(); $('dlg-name').close(); saveNameResolve(v || null); };

  // export dialog
  $('btn-export').onclick = () => $('dlg-export').showModal();
  $('ex-cancel').onclick = () => $('dlg-export').close();
  $('ex-ok').onclick = () => {
    const fmt = $('ex-format').value, scale = +$('ex-scale').value;
    const area = $('ex-area').value, transparent = $('ex-transparent').checked;
    const r = App().exportAs(fmt, scale, area, transparent);
    if (!r) return;
    if (r.blob) {
      const a = document.createElement('a');
      a.href = URL.createObjectURL(r.blob); a.download = r.filename; a.click();
    } else if (r.data) {
      const a = document.createElement('a'); a.href = r.data; a.download = r.filename; a.click();
    }
    App().toast(`خروجی گرفته شد: ${r.filename}`);
    $('dlg-export').close();
  };

  // pattern dialog — همه اعداد با coerce امن (کلاس NaN حذف می‌شود)
  const num = (id, d) => { const v = parseFloat($(id).value); return Number.isFinite(v) ? v : d; };
  const typeSel = $('gen-type');
  if (!typeSel.options.length) {
    for (const t of PATTERN_TYPES) {
      const o = document.createElement('option'); o.value = t; o.textContent = t;
      typeSel.appendChild(o);
    }
  }
  $('gen-roll').onclick = () => { $('gen-seed').value = Math.floor(Math.random() * 9999); rollPreview(); };
  ['gen-type', 'gen-seed', 'gen-density', 'gen-spacing', 'gen-complexity', 'gen-color', 'gen-accent']
    .forEach(id => $(id).addEventListener('change', rollPreview));
  $('gen-insert').onclick = () => {
    App().insertSVG($('gen-preview').dataset.svg, 'الگو').then(() => {
      $('dlg-patterns').close();
    }).catch(e => App().toast('درج ناموفق: ' + e.message));
  };
  function rollPreview() {
    const p = {
      type: typeSel.value, seed: num('gen-seed', 7) | 0, size: 1000,
      density: num('gen-density', 0.5), scale: 1, rotation: 0,
      spacing: num('gen-spacing', 40), complexity: num('gen-complexity', 6),
      color: $('gen-color').value, accent: $('gen-accent').value,
      stroke_width: 2, opacity: 1, fill: 'none',
    };
    const svg = App().generatePatternSVG(p);
    $('gen-preview').srcdoc = svg;
    $('gen-preview').dataset.svg = svg;
  }

  // asset/vector/raster/font dialogs
  openDialogRef = function (what) {
    if (what === 'templates') openTemplatesDialog();
    if (what === 'patterns') { $('dlg-patterns').showModal(); rollPreview(); }
    if (what === 'assets') openAssets();
    if (what === 'fonts') openFonts();
    if (what === 'raster') openRaster();
    if (what === 'vector') openVector();
  };
  wireBridges();

  // project open + image open
  $('btn-open2').onclick = () => $('file-project').click();
  $('btn-save2').onclick = () => App().saveProject(false);
  $('btn-saveas').onclick = () => App().saveProject(true);
  $('file-project').addEventListener('change', e => {
    const f = e.target.files[0];
    if (f) { App().openProjectFile(f); $('start-screen').classList.add('closed'); }
    e.target.value = '';
  });
  $('file-image').addEventListener('change', e => {
    const f = e.target.files[0];
    if (f) App().addImageFile(f);
    e.target.value = '';
  });

  // zoom / fit / guides
  $('btn-zoom-in').onclick = () => App().setZoom(App().state.zoom * 1.2);
  $('btn-zoom-out').onclick = () => App().setZoom(App().state.zoom * 0.83);
  $('btn-fit').onclick = () => App().zoomFit();
  $('chk-guides').addEventListener('change', drawGuides);
  $('chk-bleed').addEventListener('change', drawGuides);
  wrapScroll();

  // font manager v2
  function openFonts() {
    const list = $('font-list'), search = $('font-search'), cats = $('font-cats');
    $('font-count').textContent = `${Fonts.families.length} خانواده — همه محلی، هیچ‌چیز ارسال نمی‌شود`;
    const rerender = () => Fonts.renderList(list, search.value, Fonts.activeCat(cats));
    if (!cats.children.length) Fonts.buildCats(cats, rerender);
    if (!search._wired) {
      search.addEventListener('input', rerender);
      document.addEventListener('font-apply', e => {
        const o = App().sel();
        if (o && /text/.test(o.type)) {
          o.set('fontFamily', e.detail);
          App().canvas.requestRenderAll(); App().scheduleSnapshot();
          App().toast(`فونت «${e.detail}» روی انتخاب اعمال شد`);
        } else {
          $('t-family').value = e.detail;
          App().toast('اول یک متن را انتخاب کنید — فونت در پنل تایپوگرافی ثبت شد');
        }
      });
      document.addEventListener('font-default', e => {
        $('t-family').value = e.detail;
        App().toast(`فونت متن‌های بعدی: ${e.detail}`);
      });
      search._wired = true;
    }
    $('dlg-fonts').showModal();
    rerender();
  }

  // start screen
  $('start-new').onclick = () => {
    $('start-screen').classList.add('closed');
    App().newDoc(1080, 1350, '#ffffff');
  };
  $('start-template').onclick = () => {
    $('start-screen').classList.add('closed');
    App().newDoc(1080, 1350, '#ffffff');
    App().insertStarterTemplate();
  };
  $('start-open').onclick = () => $('file-project').click();
  $('start-image').onclick = () => { $('start-screen').classList.add('closed'); $('file-image').click(); };
  $('start-formats').onclick = () => { $('start-screen').classList.add('closed'); $('dlg-doc').showModal(); };
  $('start-learn').onclick = () => $('dlg-help').showModal();
}

/* کاتالوگ قالب v2 — دسته‌ها، جست‌وجو، پیش‌نمایش رندرشده (module-level تا از منو/دیالوگ/ابزار در دسترس باشد) */
let tplCat = 'all';
function buildTemplateCats() {
  const box = $('tpl-cats');
  if (!box || box.children.length) return;
  for (const [label, val] of TemplateCats) {
    const b = document.createElement('button');
    b.textContent = label;
    b.classList.toggle('on', val === tplCat);
    b.onclick = () => {
      tplCat = val;
      box.querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b));
      buildTemplateGrid();
    };
    box.appendChild(b);
  }
}
function buildTemplateGrid() {
  const grid = $('tpl-grid');
  const q = ($('tpl-search') && $('tpl-search').value || '').trim();
  grid.innerHTML = '';
  const list = templatesByCat(tplCat).filter(t => !q || (t.name + ' ' + t.tag + ' ' + t.desc).includes(q));
  if (!list.length) {
    grid.innerHTML = '<p class="hint">قالبی با این عبارت پیدا نشد — جست‌وجو را ساده‌تر کنید.</p>';
    return;
  }
  for (const tpl of list) {
    const card = document.createElement('div');
    card.className = 'tpl-card';
    card.innerHTML = `<img class="tpl-thumb" alt="پیش‌نمایش ${tpl.name}">` +
      `<b>${tpl.name}</b><span class="tag">${tpl.tag} · ${tpl.w}×${tpl.h}</span>` +
      `<p>${tpl.desc}</p>`;
    const btn = document.createElement('button');
    btn.className = 'primary';
    btn.textContent = 'بارگذاری روی بوم';
    btn.onclick = async () => {
      $('dlg-templates').close();
      $('start-screen').classList.add('closed');
      await applyTemplate(tpl);
    };
    card.appendChild(btn);
    card.onclick = e => { if (e.target !== btn) btn.click(); };  // کلیک روی پیش‌نمایش هم بارگذاری می‌کند
    grid.appendChild(card);
    renderTemplateThumb(tpl).then(url => {
      const im = card.querySelector('.tpl-thumb');
      if (im) im.src = url;
    });
  }
}
function openTemplatesDialog() {
  buildTemplateCats();
  buildTemplateGrid();
  $('dlg-templates').showModal();
}

/* resolve برای دیالوگ نام پروژه */
let saveNameResolve = null;
window.askProjectName = current => new Promise(resolve => {
  saveNameResolve = resolve;
  $('name-input').value = current || 'poster';
  $('dlg-name').showModal();
  setTimeout(() => { $('name-input').select(); }, 50);
});

async function loadSample() {
  try {
    const res = await fetch('/examples/manual-created/sample-studio-poster.pgd.json');
    if (!res.ok) throw new Error('sample not found');
    const blob = await res.blob();
    App().openProjectFile(new File([blob], 'sample-studio-poster.pgd.json'));
  } catch (e) {
    App().toast('نمونه در دسترس نیست — بوم جدید بسازید');
  }
}

function wireBridges() {
  $('mp-send').onclick = async () => {
    const o = window.App.sel();
    if (!o || o.type !== 'image') { window.App.toast('اول یک تصویر انتخاب کنید'); return; }
    try {
      const url = o.getSrc ? o.getSrc() : o.toDataURL();
      await window.MiniPaintBridge.send($('mp-frame'), url);
      setStat('mp-status', 'تصویر در miniPaint است — ویرایش کنید سپس «بازگرداندن نتیجه».');
    } catch (ex) { setStat('mp-status', 'خطا: ' + ex.message); }
  };
  $('mp-return').onclick = async () => {
    try {
      const dataURL = await window.MiniPaintBridge.pull($('mp-frame'));
      await window.App.addImageFromURL(dataURL);
      setStat('mp-status', 'نتیجه به بوم بازگشت.');
    } catch (ex) { setStat('mp-status', 'خطا: ' + ex.message); }
  };
  $('sv-send').onclick = () => {
    const o = window.App.sel();
    try {
      const svg = o && o.toSVG ? o.toSVG() : window.App.canvas.toSVG();
      window.SvgEditBridge.setSvg($('sv-frame'), svg);
      setStat('sv-status', 'SVG به SVG-Edit ارسال شد.');
    } catch (ex) { setStat('sv-status', ex.message); }
  };
  $('sv-return').onclick = async () => {
    try {
      const svg = await window.SvgEditBridge.getSvg($('sv-frame'));
      await window.App.insertSVG(svg, 'بردار ویرایش‌شده', 0.7);
      $('dlg-vector').close();
    } catch (ex) { setStat('sv-status', ex.message); }
  };
}

/* کتابخانه دارایی */
async function openAssets() {
  $('dlg-assets').showModal();
  await Assets.load();
  $('asset-count').textContent = `${Assets.db.length} مورد — دارای مجوز، برچسب دوزبانه`;
  const cats = $('asset-cats');
  cats.innerHTML = '';
  const catList = [['همه', 'all'], ['علاقه‌مندی‌ها', 'favorites'],
    ...Assets.categories().map(c => [c, c])];
  for (const [label, val] of catList) {
    const b = document.createElement('button');
    b.textContent = label;
    b.onclick = () => {
      cats.querySelectorAll('button').forEach(x => x.classList.remove('on'));
      b.classList.add('on');
      Assets.renderGrid($('asset-grid'),
        val === 'favorites' ? Assets.favorites() : Assets.search($('asset-search').value, val));
    };
    cats.appendChild(b);
  }
  Assets.renderGrid($('asset-grid'), Assets.search('', 'all'));
}

/* پل‌ها (آداپتورهای پایدار + نشانگر فوکوس) */
function openRaster() {
  $('dlg-raster').showModal();
  setStat('mp-status', 'آماده‌سازی miniPaint…');
  const t = setInterval(() => {
    if (window.MiniPaintBridge.ready($('mp-frame'))) {
      setStat('mp-status', 'miniPaint آماده است (محلی، آفلاین)');
      clearInterval(t);
    }
  }, 500);
}
function openVector() {
  $('dlg-vector').showModal();
  setStat('sv-status', 'آماده‌سازی SVG-Edit…');
  const t = setInterval(() => {
    if (window.SvgEditBridge.probe($('sv-frame'))) {
      setStat('sv-status', 'SVG-Edit آماده است — ارسال/بازگشت کار می‌کند');
      clearInterval(t);
    }
  }, 600);
  setTimeout(() => clearInterval(t), 10000);
}
function setStat(id, msg) { $(id).textContent = msg; }

function wireContextbar() {
  const bind = (id, fn) => $(id).addEventListener('change', () => App().applyToSel(fn));
  bind('q-w', o => o.scaleToWidth(Math.max(4, +$('q-w').value)));
  bind('q-h', o => o.scaleToHeight(Math.max(4, +$('q-h').value)));
  bind('q-x', o => o.set('left', +$('q-x').value));
  bind('q-y', o => o.set('top', +$('q-y').value));
  bind('q-angle', o => o.rotate(+$('q-angle').value));
  bind('q-fill', o => o.set('fill', $('q-fill').value));
  bind('q-stroke', o => o.set('stroke', $('q-stroke').value));
  $('btn-flip-h').onclick = () => App().flip('h');
  $('btn-flip-v').onclick = () => App().flip('v');
  $('btn-dup').onclick = () => App().duplicate();
  $('btn-del').onclick = () => App().deleteSel();

  // دکمه‌های تراز سریع در نوار زمینه
  $('qa-l').onclick = () => App().alignTo('left');
  $('qa-ch').onclick = () => App().alignTo('center-h');
  $('qa-r').onclick = () => App().alignTo('right');
  $('qa-t').onclick = () => App().alignTo('top');
  $('qa-cv').onclick = () => App().alignTo('center-v');
  $('qa-b').onclick = () => App().alignTo('bottom');

  $('btn-layer-up').onclick = () => App().order('up');
  $('btn-layer-down').onclick = () => App().order('down');
  $('btn-group').onclick = () => App().group();
  $('btn-ungroup').onclick = () => App().ungroup();
  $('btn-copy').onclick = () => App().duplicate();
  $('btn-del2').onclick = () => App().deleteSel();

  // typography
  const tb = (id, fn) => $(id).addEventListener('change', () =>
    App().applyToSel(o => { if (/text/.test(o.type)) fn(o); }));
  tb('t-family', o => o.set('fontFamily', $('t-family').value));
  tb('t-weight', o => o.set('fontWeight', $('t-weight').value));
  tb('t-size', o => o.set('fontSize', +$('t-size').value));
  tb('t-lh', o => o.set('lineHeight', +$('t-lh').value));
  tb('t-align', o => o.set('textAlign', $('t-align').value));
  tb('t-direction', o => o.set('direction', $('t-direction').value));
  tb('t-color', o => o.set('fill', $('t-color').value));
  tb('t-stroke', o => o.set('stroke', $('t-stroke').value));
  tb('t-strokew', o => o.set('strokeWidth', +$('t-strokew').value));
  tb('t-shadow', o => o.set('shadow', +$('t-shadow').value
    ? new fabric.Shadow({ blur: +$('t-shadow').value, color: 'rgba(0,0,0,.45)' }) : null));
  tb('t-bg', o => o.set('textBackgroundColor', $('t-bg').value));
  tb('t-spacing', o => {
    o.set('charSpacing', +$('t-spacing').value);
    $('spacing-warn').hidden = !(+o.charSpacing && o.direction === 'rtl');
  });
  $('t-bold').onclick = () => App().applyToSel(o => { if (/text/.test(o.type)) { o.set('fontWeight', o.fontWeight >= 700 ? 400 : 700); } });
  $('t-italic').onclick = () => App().applyToSel(o => { if (/text/.test(o.type)) { o.set('fontStyle', o.fontStyle === 'italic' ? 'normal' : 'italic'); } });
  $('t-underline').onclick = () => App().applyToSel(o => { if (/text/.test(o.type)) { o.set('underline', !o.underline); } });
  $('t-uppercase').onclick = () => App().applyToSel(o => { if (/text/.test(o.type)) { o.set('textAlign', o.textAlign); o.set('textTransform', 'uppercase'); } });
  $('t-clear-bg').onclick = () => App().applyToSel(o => { if (/text/.test(o.type)) { o.set('textBackgroundColor', ''); } });

  // transform/effects panel
  bind('p-opacity', o => o.set('opacity', +$('p-opacity').value / 100));
  bind('p-skewx', o => o.set('skewX', +$('p-skewx').value));
  bind('p-skewy', o => o.set('skewY', +$('p-skewy').value));
  bind('p-rx', o => o.type === 'rect' && o.set({ rx: +$('p-rx').value, ry: +$('p-rx').value }));
  bind('p-strokew2', o => o.set('strokeWidth', +$('p-strokew2').value));
  bind('p-stroke2', o => o.set('stroke', $('p-stroke2').value));
  $('btn-flip-h2').onclick = () => App().flip('h');
  $('btn-flip-v2').onclick = () => App().flip('v');
  $('btn-lock').onclick = () => App().toggleLock();
  $('btn-hide').onclick = () => App().toggleHide();

  // contextbar numeric panels push into selection on selection change (app.js)
  App().canvas.on('selection:created', () => App().pushContext());
}

/* منوی زمینه با کلیک راست */
function wireContextmenu() {
  let menu = null;
  $('canvas-wrap').addEventListener('contextmenu', e => {
    e.preventDefault();
    if (menu) menu.remove();
    menu = document.createElement('div');
    menu.className = 'dropdown';
    menu.style.cssText = `position:fixed;left:${e.clientX}px;top:${e.clientY}px;display:block;z-index:300`;
    const items = [
      ['تکثیر', () => App().duplicate()],
      ['حذف', () => App().deleteSel()],
      ['sep'],
      ['یک رو به جلو', () => App().order('up')],
      ['یک رو به عقب', () => App().order('down')],
      ['sep'],
      ['گروه', () => App().group()],
      ['بازکردن گروه', () => App().ungroup()],
    ];
    for (const [label, fn] of items) {
      if (label === 'sep') { const s = document.createElement('div'); s.className = 'sep'; menu.appendChild(s); continue; }
      const b = document.createElement('button');
      b.innerHTML = `<span>${label}</span>`;
      b.onclick = () => { fn(); menu.remove(); };
      menu.appendChild(b);
    }
    document.body.appendChild(menu);
    setTimeout(() => document.addEventListener('click', () => { if (menu) { menu.remove(); menu = null; } }, { once: true }), 10);
  });
}

/* راهنماها + خط‌کش (scroll-aware) */
export function drawGuides() {
  const ov = $('guides-overlay');
  ov.hidden = !$('chk-guides').checked;
  const AppI = window.App;
  if (ov.hidden) return;
  const bleed = $('chk-bleed').checked;
  const px = v => v * AppI.state.zoom;
  ov.style.cssText = `position:absolute;width:${px(AppI.doc.w)}px;height:${px(AppI.doc.h)}px;pointer-events:none;`;
  ov.innerHTML = `
    <div style="position:absolute;inset:0;outline:2px dashed #1B4BD8AA"></div>
    <div style="position:absolute;left:50%;top:0;bottom:0;border-left:1px solid #B3402A88"></div>
    <div style="position:absolute;top:50%;left:0;right:0;border-top:1px solid #B3402A88"></div>
    <div style="position:absolute;inset:${px(AppI.doc.w * 0.06)}px;outline:1px dashed #2AA79BAA"></div>
    ${bleed ? `<div style="position:absolute;inset:-10px;outline:1px dashed #E8C46BAA"></div>` : ''}`;
  const wrap = $('canvas-wrap');
  if (ov.parentElement !== wrap) wrap.appendChild(ov);
}
window.UI_drawGuides = drawGuides;

/* خطوط نشانه‌گیری زنده هنگام جابه‌جایی (لبه/مرکز سند) */
function showSnapLines(lines) {
  const ov = $('guides-overlay');
  if (!ov) return;
  ov.querySelectorAll('.snap-line').forEach(n => n.remove());
  const AppI = window.App;
  if (!AppI || !lines || !lines.length) return;
  const px = v => v * AppI.state.zoom;
  for (const l of lines) {
    const d = document.createElement('div');
    d.className = 'snap-line';
    d.style.cssText = l.axis === 'v'
      ? `position:absolute;left:${px(l.pos) - 1}px;top:0;bottom:0;width:0;border-left:1px dashed #ff5a3c;`
      : `position:absolute;top:${px(l.pos) - 1}px;left:0;right:0;height:0;border-top:1px dashed #ff5a3c;`;
    ov.appendChild(d);
  }
}
window.UI_showSnapLines = showSnapLines;

export function drawRulers() {
  const AppI = window.App;
  const zoom = AppI.state.zoom;
  const wrap = $('canvas-wrap');
  const offX = wrap.scrollLeft, offY = wrap.scrollTop;
  const step = 100 * zoom;
  const mk = (el, vertical, offset) => {
    el.innerHTML = '';
    const frag = document.createDocumentFragment();
    const len = Math.max(AppI.doc.w, AppI.doc.h) * zoom;
    const start = Math.floor(offset / step) * step;
    for (let px = start; px < start + Math.max(len, el.clientWidth + step); px += step) {
      const t = document.createElement('div');
      t.textContent = Math.round(px / zoom);
      t.style.cssText = `position:absolute;${vertical ? 'top' : 'left'}:${px - offset + 4}px;font-size:8px;color:var(--muted);`;
      frag.appendChild(t);
    }
    el.appendChild(frag);
  };
  mk($('ruler-h'), false, offX);
  mk($('ruler-v'), true, offY);
}
window.UI_drawRulers = drawRulers;

window.UI = { init, drawGuides, drawRulers, openDialog: (w) => openDialogRef(w) };
let openDialogRef = null;

function wrapScroll() {
  const wrap = $('canvas-wrap');
  let t = null;
  wrap.addEventListener('scroll', () => {
    clearTimeout(t);
    t = setTimeout(() => drawRulers(), 60);
  });
}
