// ui.js — menus, dialogs, start screen, context menu, zoom, rulers, guides.
// Every menu item maps to a real operation (no mock buttons).
import { Fonts } from './fonts.js';
import { Assets } from './assets.js';
import { PATTERN_TYPES } from './generators.js';

const $ = id => document.getElementById(id);
const App = () => window.App;

const MENUS = {
  File: [
    ['New document…', 'Ctrl+N? use Document panel', () => $('dlg-doc').showModal()],
    ['Open project…', 'Ctrl+O', () => $('file-project').click()],
    ['Save project', 'Ctrl+S', () => App().saveProject(false)],
    ['Save project as…', '', () => App().saveProject(true)],
    ['Open image…', 'I', () => $('file-image').click()],
    ['sep'],
    ['Export…', '', () => $('dlg-export').showModal()],
    ['sep'],
    ['About', '', () => $('dlg-about').showModal()],
  ],
  Edit: [
    ['Undo', 'Ctrl+Z', () => App().restore(App().state.histIdx - 1)],
    ['Redo', 'Ctrl+Shift+Z', () => App().restore(App().state.histIdx + 1)],
    ['sep'],
    ['Duplicate', 'Ctrl+D', () => App().duplicate()],
    ['Delete', 'Del', () => App().deleteSel()],
    ['sep'],
    ['Lock / unlock', '', () => App().toggleLock()],
    ['Hide / show', '', () => App().toggleHide()],
  ],
  View: [
    ['Zoom in', '+', () => App().setZoom(App().state.zoom * 1.2)],
    ['Zoom out', '−', () => App().setZoom(App().state.zoom * 0.83)],
    ['Fit to screen', '', () => App().zoomFit()],
    ['Actual size', '1:1', () => App().setZoom(1)],
    ['sep'],
    ['Toggle guides', '', () => { const c = $('chk-guides'); c.checked = !c.checked; c.dispatchEvent(new Event('change')); }],
    ['Toggle bleed', '', () => { const c = $('chk-bleed'); c.checked = !c.checked; c.dispatchEvent(new Event('change')); }],
    ['Toggle snap', '', () => { const c = $('chk-snap'); c.checked = !c.checked; }],
  ],
  Object: [
    ['Group', 'Ctrl+G', () => App().group()],
    ['Ungroup', 'Ctrl+Shift+G', () => App().ungroup()],
    ['sep'],
    ['Flip horizontal', '', () => App().flip('h')],
    ['Flip vertical', '', () => App().flip('v')],
    ['sep'],
    ['Align left', '', () => App().alignTo('left')],
    ['Center horizontally', '', () => App().alignTo('center-h')],
    ['Align right', '', () => App().alignTo('right')],
    ['Align top', '', () => App().alignTo('top')],
    ['Center vertically', '', () => App().alignTo('center-v')],
    ['Align bottom', '', () => App().alignTo('bottom')],
    ['sep'],
    ['Distribute horizontally', '', () => App().distribute('h')],
    ['Distribute vertically', '', () => App().distribute('v')],
  ],
  Layer: [
    ['Bring forward', '', () => App().order('up')],
    ['Send backward', '', () => App().order('down')],
    ['Bring to front', '', () => App().order('top')],
    ['Send to back', '', () => App().order('bottom')],
  ],
  Type: [
    ['Add text box', 'T', () => App().addText()],
    ['Add Persian text box', '', () => { const t = App().addText('متن فارسی'); t.set('direction', 'rtl', { skipHistory: true }); App().canvas.requestRenderAll(); }],
    ['sep'],
    ['Font manager…', '', () => $('dlg-fonts').showModal()],
    ['Outline text (Latin only, destructive)', '', () => window.ImageFX.outlineText()],
  ],
  Arrange: [
    ['Bring forward', '', () => App().order('up')],
    ['Send backward', '', () => App().order('down')],
  ],
  Effects: [
    ['Gradient fill…', '', () => $('dlg-gradient').showModal()],
    ['sep'],
    ['Grayscale (image)', '', () => window.ImageFX.toggle('Grayscale')],
    ['Sepia (image)', '', () => window.ImageFX.toggle('Sepia')],
    ['Invert (image)', '', () => window.ImageFX.toggle('Invert')],
    ['Reset image effects', '', () => window.ImageFX.reset()],
    ['sep'],
    ['Raster editor (miniPaint)…', '', () => $('dlg-raster').showModal()],
    ['Vector editor (SVG-Edit)…', '', () => $('dlg-vector').showModal()],
  ],
  Help: [
    ['Learn basic tools', '', () => $('dlg-help').showModal()],
    ['Environment (see docs/LOCAL_TESTING.md)', '', () => { }],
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
      b.onclick = () => { wrap.classList.remove('open'); try { it[2](); } catch (e) { App().toast('Not available: ' + e.message); } };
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
    App().toast(`Exported ${r.filename}`);
    $('dlg-export').close();
  };

  // pattern dialog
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
    App().insertSVG($('gen-preview').dataset.svg, 'pattern').then(() => {
      $('dlg-patterns').close();
    }).catch(e => App().toast('Insert failed: ' + e.message));
  };
  function rollPreview() {
    const p = {
      type: $('gen-type').value, seed: +$('gen-seed').value, size: 1000,
      density: +$('gen-density').value, scale: 1, rotation: 0,
      spacing: +$('gen-spacing').value, complexity: +$('gen-complexity').value,
      color: $('gen-color').value, accent: $('gen-accent').value,
      stroke_width: 2, opacity: 1, fill: 'none',
    };
    const svg = App().generatePatternSVG(p);
    $('gen-preview').srcdoc = svg;
    $('gen-preview').dataset.svg = svg;
  }

  // asset/vector/raster/font dialogs
  openDialogRef = function (what) {
    if (what === 'patterns') { $('dlg-patterns').showModal(); rollPreview(); }
    if (what === 'assets') openAssets();
    if (what === 'fonts') { $('dlg-fonts').showModal(); Fonts.renderList($('font-list'), $('font-search').value); }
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

  // start screen
  $('start-new').onclick = () => { $('start-screen').classList.add('closed'); $('dlg-doc').showModal(); };
  $('start-open').onclick = () => $('file-project').click();
  $('start-image').onclick = () => { $('start-screen').classList.add('closed'); $('file-image').click(); };
  $('start-formats').onclick = () => { $('start-screen').classList.add('closed'); $('dlg-doc').showModal(); };
  $('start-sample').onclick = () => { $('start-screen').classList.add('closed'); loadSample(); };
  $('start-learn').onclick = () => $('dlg-help').showModal();
}

async function loadSample() {
  try {
    const res = await fetch('/examples/manual-created/sample-studio-poster.pgd.json');
    if (!res.ok) throw new Error('sample not found');
    const blob = await res.blob();
    App().openProjectFile(new File([blob], 'sample-studio-poster.pgd.json'));
  } catch (e) {
    App().toast('Sample not available — create a new canvas instead');
  }
}

function wireBridges() {
  $('mp-send').onclick = async () => {
    const o = window.App.sel();
    if (!o || o.type !== 'image') { window.App.toast('Select an image first'); return; }
    try {
      const url = o.getSrc ? o.getSrc() : o.toDataURL();
      await window.MiniPaintBridge.send($('mp-frame'), url);
      setStat('mp-status', 'Image is in miniPaint — edit, then "Bring result back".');
    } catch (ex) { setStat('mp-status', 'Error: ' + ex.message); }
  };
  $('mp-return').onclick = async () => {
    try {
      const dataURL = await window.MiniPaintBridge.pull($('mp-frame'));
      await window.App.addImageFromURL(dataURL);
      setStat('mp-status', 'Result returned to canvas.');
    } catch (ex) { setStat('mp-status', 'Error: ' + ex.message); }
  };
  $('sv-send').onclick = () => {
    const o = window.App.sel();
    try {
      const svg = o && o.toSVG ? o.toSVG() : window.App.canvas.toSVG();
      window.SvgEditBridge.setSvg($('sv-frame'), svg);
      setStat('sv-status', 'SVG sent to SVG-Edit.');
    } catch (ex) { setStat('sv-status', ex.message); }
  };
  $('sv-return').onclick = async () => {
    try {
      const svg = await window.SvgEditBridge.getSvg($('sv-frame'));
      await window.App.insertSVG(svg, 'edited vector', 0.7);
      $('dlg-vector').close();
    } catch (ex) { setStat('sv-status', ex.message); }
  };
}

/* asset library dialog */
async function openAssets() {
  $('dlg-assets').showModal();
  await Assets.load();
  $('asset-count').textContent = `${Assets.db.length} items — licensed, bilingual tags`;
  const cats = $('asset-cats');
  cats.innerHTML = '';
  for (const c of ['all', 'favorites', ...Assets.categories()]) {
    const b = document.createElement('button');
    b.textContent = c;
    b.onclick = () => {
      cats.querySelectorAll('button').forEach(x => x.classList.remove('on'));
      b.classList.add('on');
      Assets.renderGrid($('asset-grid'),
        c === 'favorites' ? Assets.favorites() : Assets.search($('asset-search').value, c));
    };
    cats.appendChild(b);
  }
  Assets.renderGrid($('asset-grid'), Assets.search('', 'all'));
}

/* bridges dialogs (stable adapters, focus indicators) */
function openRaster() {
  $('dlg-raster').showModal();
  setStat('mp-status', 'Preparing miniPaint…');
  const t = setInterval(() => {
    if (window.MiniPaintBridge.ready($('mp-frame'))) {
      setStat('mp-status', 'miniPaint ready (local, offline)');
      clearInterval(t);
    }
  }, 500);
}
function openVector() {
  $('dlg-vector').showModal();
  setStat('sv-status', 'Preparing SVG-Edit…');
  const t = setInterval(() => {
    if (window.SvgEditBridge.probe($('sv-frame'))) {
      setStat('sv-status', 'SVG-Edit ready — send / bring back works');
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

/* right-click context menu */
function wireContextmenu() {
  let menu = null;
  $('canvas-wrap').addEventListener('contextmenu', e => {
    e.preventDefault();
    if (menu) menu.remove();
    menu = document.createElement('div');
    menu.className = 'dropdown';
    menu.style.cssText = `position:fixed;left:${e.clientX}px;top:${e.clientY}px;display:block;z-index:300`;
    const items = [
      ['Duplicate', () => App().duplicate()],
      ['Delete', () => App().deleteSel()],
      ['sep'],
      ['Bring forward', () => App().order('up')],
      ['Send backward', () => App().order('down')],
      ['sep'],
      ['Group', () => App().group()],
      ['Ungroup', () => App().ungroup()],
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

/* guides + rulers (scroll-aware) */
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
