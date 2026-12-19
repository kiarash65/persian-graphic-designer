// app.js — Manual Studio core. English/LTR UI; canvas content any language.
// Local-first, offline, non-AI: no network beyond this app's static files.
// Modules: ui.js (menus/dialogs), layers.js, imagefx.js, color.js, bridges.js.
import { Fonts } from './fonts.js';
import { Assets } from './assets.js';
import { generatePattern, PATTERN_TYPES } from './generators.js';
import { MiniPaintBridge, SvgEditBridge, wireFocusBadge } from './bridges.js';
import { init as uiInit } from './ui.js';
import { LayersMod } from './layers.js';
import { ImageFX } from './imagefx.js';
import { ColorMod } from './color.js';

const $ = id => document.getElementById(id);
const F = window.fabric;

const App = window.App = {
  canvas: null,
  doc: { w: 1080, h: 1350, bg: '#ffffff', name: 'untitled' },
  state: { tool: 'select', zoom: 1, history: [], histIdx: -1, restoring: false, projectName: null },
};
window.Fonts = Fonts;   // برای تست‌ها و اشکال‌زدایی؛ ماژول‌های دیگر از import استفاده می‌کنند

const canvas = App.canvas = new F.Canvas('c', {
  backgroundColor: App.doc.bg, preserveObjectStacking: true, controlsAboveOverlay: true,
});

/* ---------- helpers ---------- */
export function toast(msg, ms = 2400) {
  const t = $('toast'); t.textContent = msg; t.hidden = false;
  clearTimeout(t._h); t._h = setTimeout(() => { t.hidden = true; }, ms);
}
App.toast = toast;

function scheduleSnapshot() {
  clearTimeout(scheduleSnapshot._t);
  scheduleSnapshot._t = setTimeout(() => App.snapshot(), 300);
}
App.scheduleSnapshot = scheduleSnapshot;

App.snapshot = function () {
  if (App.state.restoring) return;
  let json;
  try { json = JSON.stringify(canvas.toJSON()); }
  catch (e) { console.error('snapshot skipped:', e); return; }
  const h = App.state.history;
  h.length = App.state.histIdx + 1;
  h.push(json);
  if (h.length > 60) h.shift();
  App.state.histIdx = h.length - 1;
  App.autosave();
};

App.restore = function (idx) {
  if (idx < 0 || idx >= App.state.history.length) return;
  App.state.restoring = true;
  canvas.loadFromJSON(App.state.history[idx], () => {
    canvas.requestRenderAll();
    App.state.restoring = false;
    App.refreshLayers();
    App.updateStatus();
  });
  App.state.histIdx = idx;
};

App.autosave = function () {
  if (!$('chk-autosave').checked) return;
  try {
    localStorage.setItem('pgd-autosave', JSON.stringify({
      doc: App.doc, fabric: canvas.toJSON(), savedAt: Date.now(),
    }));
  } catch (e) { /* storage full — non-fatal */ }
};

App.updateStatus = function () {
  $('status-doc').textContent = `${App.doc.w} × ${App.doc.h} px`;
  const o = App.sel();
  $('status-sel').textContent = o ? `${typeName(o)} انتخاب شده` : 'چیزی انتخاب نشده';
  $('status-zoom2').textContent = `بزرگ‌نمایی ${Math.round(App.state.zoom * 100)}%`;
  $('zoom-label').textContent = `${Math.round(App.state.zoom * 100)}%`;
  const cnt = $('status-count');
  if (cnt) cnt.textContent = `اشیاء: ${canvas.getObjects().length}`;
  $('empty-hint').hidden = canvas.getObjects().length > 0;
};

function typeName(o) {
  const names = { textbox: 'متن', 'i-text': 'متن', text: 'متن', image: 'تصویر',
    path: 'مسیر', group: 'گروه', rect: 'مستطیل', circle: 'دایره',
    ellipse: 'بیضی', triangle: 'مثلث', line: 'خط', polygon: 'چندضلعی' };
  return o.friendlyName || names[o.type] || o.type;
}
App.typeName = typeName;

App.sel = () => canvas.getActiveObject();

/* ---------- canvas sizing / zoom ---------- */
App.resizeCanvas = function () {
  canvas.setWidth(App.doc.w); canvas.setHeight(App.doc.h);
  canvas.backgroundColor = App.doc.bg;
  App.applyZoom();
};

App.applyZoom = function () {
  canvas.setZoom(App.state.zoom);   // viewport transform MUST match the element scale
  canvas.setDimensions({ width: App.doc.w * App.state.zoom, height: App.doc.h * App.state.zoom });
  canvas.calcOffset();
  canvas.requestRenderAll();
  App.updateStatus();
  window.UI && window.UI.drawGuides && window.UI.drawGuides();
  window.UI && window.UI.drawRulers && window.UI.drawRulers();
};

App.setZoom = function (z) { App.state.zoom = Math.max(0.05, Math.min(6, z)); App.applyZoom(); };
App.zoomFit = function () {
  const wrap = $('canvas-wrap');
  App.state.zoom = Math.max(0.05, Math.min((wrap.clientWidth - 80) / App.doc.w, (wrap.clientHeight - 80) / App.doc.h));
  App.applyZoom();
};

/* ---------- document ---------- */
App.newDoc = function (w, h, bg) {
  App.doc = { w, h, bg, name: App.doc.name };
  canvas.clear();
  App.resizeCanvas();
  App.snapshot();
  App.refreshLayers();
  toast(`سند جدید ${w}×${h}`);
};

App.saveProject = async function (asNew) {
  let name = App.state.projectName;
  if (asNew || !name) {
    name = await window.askProjectName(name);   // دیالوگ واقعی به‌جای prompt() مسدودکننده
    if (!name) return;                          // کاربر انصراف داد
  }
  App.state.projectName = name;
  const project = {
    format: 'pgd-project', version: 2, name,
    doc: App.doc, fabric: canvas.toJSON(),
  };
  const blob = new Blob([JSON.stringify(project, null, 1)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `${name}.pgd.json`;
  a.click();
  toast(`پروژه ذخیره شد: ${name}.pgd.json`);
};

App.openProjectFile = function (file) {
  file.text().then(txt => {
    let p;
    try { p = JSON.parse(txt); } catch { toast('فایل پروژه نامعتبر است'); return; }
    if (p.format !== 'pgd-project') { toast('این یک پروژه‌ی .pgd.json نیست'); return; }
    App.doc = p.doc;
    App.state.projectName = p.name || null;
    App.state.restoring = true;
    canvas.loadFromJSON(p.fabric, () => {
      App.resizeCanvas();
      App.state.restoring = false;
      App.snapshot(); App.refreshLayers(); App.updateStatus();
      toast(`پروژه باز شد — ${canvas.getObjects().length} شیء`);
    });
  });
};

/* پوستر نمونه فارسی — قالب شروع واقعی (همه‌ی اشیا ویرایش‌پذیر) */
App.insertStarterTemplate = function () {
  const W = App.doc.w, H = App.doc.h;
  const bg = new F.Gradient({
    type: 'linear', gradientUnits: 'percentage',
    coords: { x1: 0, y1: 0, x2: 0.25, y2: 1 },
    colorStops: [{ offset: 0, color: '#16264C' }, { offset: 1, color: '#0c1530' }],
  });
  const backdrop = new F.Rect({ left: 0, top: 0, width: W, height: H, fill: bg, selectable: true });
  const frame = new F.Rect({ left: W * 0.055, top: H * 0.045, width: W * 0.89, height: H * 0.91,
    fill: 'rgba(0,0,0,0)', stroke: '#E8C46B', strokeWidth: 3, rx: 4, ry: 4 });
  const title = new F.Textbox('جشنواره\nفیلم کوتاه', {
    left: W * 0.12, top: H * 0.14, width: W * 0.76, direction: 'rtl', textAlign: 'right',
    fontFamily: 'Lalezar', fontSize: Math.round(W * 0.135), lineHeight: 1.12, fill: '#f6efdd' });
  const rule = new F.Rect({ left: W * 0.12, top: H * 0.55, width: W * 0.28, height: 10,
    fill: '#E8C46B', rx: 5, ry: 5 });
  const sub = new F.Textbox('دوره‌ی هفتم · ده‌های هنری تهران', {
    left: W * 0.12, top: H * 0.60, width: W * 0.76, direction: 'rtl', textAlign: 'right',
    fontFamily: 'Vazirmatn', fontSize: Math.round(W * 0.042), lineHeight: 1.5, fill: '#c9d4ea' });
  const badge = new F.Textbox('مهلت ثبت اثر: ۳۱ خرداد ۱۴۰۵', {
    left: W * 0.12, top: H * 0.80, width: W * 0.6, direction: 'rtl', textAlign: 'right',
    fontFamily: 'Vazirmatn', fontSize: Math.round(W * 0.033), fill: '#E8C46B',
    textBackgroundColor: 'rgba(12,21,48,.6)', lineHeight: 1.8 });
  canvas.add(backdrop, frame, title, rule, sub, badge);
  canvas.requestRenderAll();
  App.snapshot(); App.refreshLayers(); App.updateStatus(); App.zoomFit();
  toast('پوستر نمونه اضافه شد — هر لایه جداگانه ویرایش‌پذیر است');
};

/* ---------- shapes / text / images ---------- */
function defaults() {
  return { fill: $('q-fill').value, stroke: $('q-stroke').value, strokeWidth: 0 };
}

App.addShape = function (kind, opts = {}) {
  const d = defaults();
  const cx = App.doc.w / 2, cy = App.doc.h / 2;
  const s = Math.min(App.doc.w, App.doc.h) * 0.3;
  let obj = null;
  switch (kind) {
    case 'rect': obj = new F.Rect({ width: s, height: s * 0.8, ...d, ...opts }); break;
    case 'roundrect': obj = new F.Rect({ width: s, height: s * 0.8, rx: s * 0.12, ry: s * 0.12, ...d, ...opts }); break;
    case 'circle': obj = new F.Circle({ radius: s / 2, ...d, ...opts }); break;
    case 'ellipse': obj = new F.Ellipse({ rx: s / 2, ry: s / 3, ...d, ...opts }); break;
    case 'triangle': obj = new F.Triangle({ width: s, height: s, ...d, ...opts }); break;
    case 'line': obj = new F.Line([cx - s / 2, cy, cx + s / 2, cy],
      { stroke: d.fill, strokeWidth: 4, ...opts }); break;
    case 'arrow': {
      const x1 = cx - s / 2, x2 = cx + s / 2, y = cy;
      const head = new F.Triangle({ width: 22, height: 22, angle: 90, left: x2, top: y,
        fill: d.fill, originX: 'center', originY: 'center' });
      obj = new F.Group([
        new F.Line([x1, y, x2, y], { stroke: d.fill, strokeWidth: 4 }), head], opts);
      break;
    }
    case 'speech': {
      const r = new F.Rect({ width: s, height: s * 0.55, rx: 18, ry: 18, ...d, ...opts });
      const tail = new F.Polygon([{ x: cx, y: cy + s * 0.27 }, { x: cx + s * 0.12, y: cy + s * 0.27 },
        { x: cx, y: cy + s * 0.42 }], { fill: d.fill });
      obj = new F.Group([r, tail], opts);
      break;
    }
    case 'frame': {
      const outer = new F.Rect({ width: s, height: s, ...d });
      const inner = new F.Rect({ width: s * 0.82, height: s * 0.82,
        left: s * 0.09, top: s * 0.09, fill: 'rgba(0,0,0,0)', stroke: d.fill, strokeWidth: Math.max(2, s * 0.02) });
      obj = new F.Group([outer, inner], opts);
      break;
    }
    case 'star': {
      const pts = [];
      for (let i = 0; i < 10; i++) {
        const a = Math.PI * i / 5 - Math.PI / 2;
        const rr = i % 2 === 0 ? s / 2 : s / 5;
        pts.push({ x: cx + rr * Math.cos(a), y: cy + rr * Math.sin(a) });
      }
      obj = new F.Polygon(pts, { ...d, ...opts });
      break;
    }
    case 'polygon': {
      const n = 6, pts = [];
      for (let i = 0; i < n; i++) {
        const a = Math.PI * 2 * i / n - Math.PI / 2;
        pts.push({ x: cx + s / 2 * Math.cos(a), y: cy + s / 2 * Math.sin(a) });
      }
      obj = new F.Polygon(pts, { ...d, ...opts });
      break;
    }
    case 'svgpath': {
      const dAttr = prompt('مقدار d مسیر SVG:', 'M 0 0 L 100 0 L 50 100 Z');
      if (!dAttr) return null;
      obj = new F.Path(dAttr, { ...d, ...opts });
      break;
    }
  }
  if (obj) {
    obj.set({ left: cx - obj.getScaledWidth() / 2, top: cy - obj.getScaledHeight() / 2 });
    canvas.add(obj); canvas.setActiveObject(obj);
    canvas.requestRenderAll(); scheduleSnapshot();
  }
  return obj;
};

App.addText = function (text, opts = {}) {
  const fam = $('t-family').value || 'Vazirmatn';
  const t = new F.Textbox(text || 'متن شما اینجا', {
    left: App.doc.w * 0.15, top: App.doc.h * 0.3, width: App.doc.w * 0.7,
    fontFamily: fam, fontSize: +$('t-size').value, lineHeight: +$('t-lh').value,
    textAlign: $('t-align').value, direction: $('t-direction').value,
    fill: $('t-color').value, ...opts,
  });
  t.set('fontWeight', $('t-weight').value);
  canvas.add(t); canvas.setActiveObject(t);
  canvas.requestRenderAll(); scheduleSnapshot();
  // enter editing on the next tick — fabric needs the object rendered first
  setTimeout(() => {
    try {
      t.enterEditing();
      if (t.selectAll) t.selectAll();
    } catch (e) { /* user can double-click to edit */ }
  }, 60);
  return t;
};

App.addImageFromURL = function (url, opts = {}) {
  return new Promise(resolve => {
    F.Image.fromURL(url, img => {
      const maxW = App.doc.w * 0.8;
      if (img.width > maxW) img.scaleToWidth(maxW);
      if (img.height > App.doc.h * 0.85) img.scaleToHeight(App.doc.h * 0.85);
      img.set({ left: App.doc.w / 2 - img.getScaledWidth() / 2,
                top: App.doc.h / 2 - img.getScaledHeight() / 2, ...opts });
      canvas.add(img); canvas.setActiveObject(img);
      canvas.requestRenderAll(); scheduleSnapshot();
      resolve(img);
    }, { crossOrigin: 'anonymous' });
  });
};
App.addImageFile = function (file) {
  const reader = new FileReader();
  reader.onload = e => App.addImageFromURL(e.target.result)
    .then(() => toast('تصویر اضافه شد'));
  reader.readAsDataURL(file);
};

/* ---------- object operations ---------- */
App.duplicate = function () {
  const o = App.sel();
  if (!o) return;
  o.clone(c => {
    c.set({ left: o.left + 40, top: o.top + 40 });
    canvas.add(c); canvas.setActiveObject(c);
    App.refreshLayers(); scheduleSnapshot();
  });
};
App.clipboard = null;
App.copySel = function () {
  const o = App.sel(); if (!o) return;
  o.clone(c => { App.clipboard = c; toast('کپی شد — با Ctrl+V جای‌گذاری کنید'); });
};
App.cutSel = function () {
  const o = App.sel(); if (!o) return;
  App.copySel(); App.deleteSel();
};
App.paste = function () {
  if (!App.clipboard) { toast('کلیپ‌بورد خالی است — اول با Ctrl+C کپی کنید'); return; }
  App.clipboard.clone(c => {
    c.set({ left: (c.left || 0) + 40, top: (c.top || 0) + 40 });
    canvas.add(c); canvas.setActiveObject(c);
    App.refreshLayers(); scheduleSnapshot();
  });
};
App.deleteSel = function () {
  const o = App.sel(); if (!o) return;
  canvas.remove(o);
  App.refreshLayers(); scheduleSnapshot();
  App.updateStatus();
};
App.group = function () {
  const sel = canvas.getActiveObjects();
  if (sel.length > 1) {
    const g = new F.Group(sel);
    sel.forEach(o => canvas.remove(o));
    canvas.add(g); canvas.setActiveObject(g);
    App.refreshLayers(); scheduleSnapshot();
  } else toast('بیش از یک شیء انتخاب کنید');
};
App.ungroup = function () {
  const o = App.sel();
  if (o && (o.type === 'group' || o.type === 'activeSelection')) {
    canvas.discardActiveObject();
    o.getObjects().forEach(x => canvas.add(x));
    canvas.remove(o);
    App.refreshLayers(); scheduleSnapshot();
  } else toast('اول یک گروه انتخاب کنید');
};
App.flip = function (axis) {
  const o = App.sel(); if (!o) return;
  o.set(axis === 'h' ? 'flipX' : 'flipY', !o[axis === 'h' ? 'flipX' : 'flipY']);
  canvas.requestRenderAll(); scheduleSnapshot();
};
App.alignTo = function (mode, target = 'canvas') {
  const o = App.sel(); if (!o) return;
  let W = App.doc.w, H = App.doc.h, X = 0, Y = 0;
  if (target === 'selection') {
    const sel = canvas.getActiveObject();
    if (sel && sel.type === 'activeSelection') { W = sel.getScaledWidth(); H = sel.getScaledHeight(); }
  }
  const w = o.getScaledWidth(), h = o.getScaledHeight();
  const map = { left: X, 'center-h': X + (W - w) / 2, right: X + W - w,
                top: Y, 'center-v': Y + (H - h) / 2, bottom: Y + H - h };
  if (['left', 'center-h', 'right'].includes(mode)) o.set('left', map[mode]);
  else o.set('top', map[mode]);
  canvas.requestRenderAll(); scheduleSnapshot();
};
App.distribute = function (axis) {
  const objs = canvas.getActiveObjects();
  if (objs.length < 3) { toast('برای توزیع، ۳ شیء یا بیشتر انتخاب کنید'); return; }
  const key = axis === 'h' ? 'left' : 'top';
  const size = axis === 'h' ? 'getScaledWidth' : 'getScaledHeight';
  const sorted = objs.slice().sort((a, b) => a[key] - b[key]);
  const first = sorted[0], last = sorted[sorted.length - 1];
  const span = (last[key] + last[size]()) - (first[key] + first[size]());
  let acc = first[key] + first[size]();
  for (let i = 1; i < sorted.length - 1; i++) {
    const o = sorted[i];
    acc += (span - sorted.reduce((s, x) => s + x[size](), 0)) / (sorted.length - 1);
    o.set(key, acc);
    acc += o[size]();
  }
  canvas.requestRenderAll(); scheduleSnapshot();
};
App.order = function (dir) {
  const o = App.sel(); if (!o) return;
  if (dir === 'up') canvas.bringForward(o);
  else if (dir === 'down') canvas.sendBackwards(o);
  else if (dir === 'top') canvas.bringToFront(o);
  else canvas.sendToBack(o);
  App.refreshLayers(); scheduleSnapshot();
};
App.toggleLock = function () {
  const o = App.sel(); if (!o) return;
  const lock = !o.lockMovementX;
  o.set({ lockMovementX: lock, lockMovementY: lock, lockRotation: lock, lockScalingX: lock, lockScalingY: lock });
  App.refreshLayers();
};
App.toggleHide = function () {
  const o = App.sel(); if (!o) return;
  o.visible = !o.visible;
  canvas.requestRenderAll(); App.refreshLayers(); scheduleSnapshot();
};
App.applyToSel = function (fn) {
  const o = App.sel(); if (!o) return null;
  fn(o);
  canvas.requestRenderAll(); scheduleSnapshot();
  return o;
};

/* ---------- SVG / patterns / assets ---------- */
App.insertSVG = function (svg, name, maxWf = 0.4) {
  return new Promise((resolve, reject) => {
    F.loadSVGFromString(svg, (objects, options) => {
      try {
        if (!objects || !objects.length) {
          // defs-only SVG (e.g. PatternFills): insert rasterized + honest toast
          App.addImageFromURL('data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(svg))))
            .then(img => { toast(`${name} به‌صورت رستری درج شد (SVG فقط-defs)`); resolve(img); });
          return;
        }
      const group = F.util.groupSVGElements(objects, options);
      if (group.width > App.doc.w * maxWf) group.scaleToWidth(App.doc.w * maxWf);
      group.set({ left: App.doc.w / 2 - group.getScaledWidth() / 2, top: App.doc.h * 0.25 });
      canvas.add(group); canvas.setActiveObject(group);
      canvas.requestRenderAll(); scheduleSnapshot();
      resolve(group);
      } catch (e) { reject(e); }
    }, null, { crossOrigin: 'anonymous' });
  });
};
App.generatePatternSVG = function (params) { return generatePattern(params); };

App.insertAsset = function (a) {
  return fetch(`/resources/assets/${a.file}`)
    .then(r => { if (!r.ok) throw new Error('asset fetch failed'); return r.text(); })
    .then(svg => App.insertSVG(svg, a.name_en || a.id))
    .then(() => {
      const dlg = document.getElementById('dlg-assets');
      if (dlg && dlg.open) dlg.close();
      App.toast(`${a.name_fa || a.name_en} درج شد — ${a.license}`);
    })
    .catch(e => App.toast('درج ناموفق: ' + e.message));
};

/* ---------- export ---------- */
App.exportAs = function (fmt, scale = 2, area = 'canvas', transparent = false) {
  const z0 = App.state.zoom;
  canvas.setZoom(1);
  const dims0 = { w: canvas.getWidth(), h: canvas.getHeight() };
  let filename = `${App.state.projectName || 'poster'}`;
  if (area === 'selection') {
    const o = App.sel();
    if (!o) { canvas.setZoom(z0); App.applyZoom(); toast('چیزی انتخاب نشده'); return; }
    const w = Math.round(o.getScaledWidth()), h = Math.round(o.getScaledHeight());
    const data = o.toDataURL({ multiplier: scale, format: 'png' });
    canvas.setZoom(z0); App.applyZoom();
    return { data, w: w * scale, h: h * scale, filename: `${filename}-selection` };
  }
  canvas.setDimensions({ width: App.doc.w, height: App.doc.h });
  canvas.requestRenderAll();
  let result;
  if (fmt === 'svg') {
    const svg = canvas.toSVG({ viewport: { x: 0, y: 0, width: App.doc.w, height: App.doc.h } });
    result = { blob: new Blob([svg], { type: 'image/svg+xml' }), filename: `${filename}.svg` };
  } else if (fmt === 'pdf') {
    const data = canvas.toDataURL({ format: 'png', multiplier: 2 });
    const { jsPDF } = window.jspdf;
    const pdf = new jsPDF({ unit: 'px', format: [App.doc.w, App.doc.h],
      orientation: App.doc.w > App.doc.h ? 'landscape' : 'portrait',
      hotfixes: ['px_scaling'], compress: true });
    pdf.addImage(data, 'PNG', 0, 0, App.doc.w, App.doc.h);
    result = { blob: pdf.output('blob'), filename: `${filename}.pdf` };
  } else {
    if (transparent) { canvas.backgroundColor = 'rgba(0,0,0,0)'; canvas.requestRenderAll(); }
    const data = canvas.toDataURL({ format: fmt, multiplier: scale, quality: 0.94 });
    canvas.backgroundColor = App.doc.bg; canvas.requestRenderAll();
    result = { data, w: Math.round(App.doc.w * scale), h: Math.round(App.doc.h * scale),
               filename: `${filename}-${App.doc.w * scale}x${App.doc.h * scale}.${fmt}` };
  }
  canvas.setZoom(z0);
  canvas.setDimensions({ width: dims0.w, height: dims0.h });
  canvas.requestRenderAll();
  App.updateStatus();
  return result;
};

/* ---------- tools ---------- */
const TOOLS = [
  { id: 'select', icon: 'pointer', label: 'انتخاب (V)' },
  { sep: true },
  { id: 'templates', icon: 'layout-grid', label: 'قالب‌های آماده — ۲۳ پلت' },
  { id: 'rect', icon: 'square', label: 'مستطیل (R)' },
  { id: 'roundrect', icon: 'rounded', label: 'مستطیل گردگوشه' },
  { id: 'circle', icon: 'circle', label: 'دایره (O)' },
  { id: 'ellipse', icon: 'ellipse', label: 'بیضی' },
  { id: 'triangle', icon: 'triangle', label: 'مثلث' },
  { id: 'polygon', icon: 'hexagon', label: 'شش‌ضلعی' },
  { id: 'star', icon: 'star', label: 'ستاره' },
  { id: 'line', icon: 'line', label: 'خط (L)' },
  { id: 'arrow', icon: 'arrow', label: 'پیکان' },
  { id: 'speech', icon: 'bubble', label: 'حباب گفتار' },
  { id: 'frame', icon: 'frame', label: 'کادر تزئینی' },
  { id: 'svgpath', icon: 'path', label: 'مسیر دلخواه SVG' },
  { id: 'draw', icon: 'pencil', label: 'قلم آزاد (P)' },
  { sep: true },
  { id: 'text', icon: 'text', label: 'متن (T)' },
  { id: 'image', icon: 'photo', label: 'تصویر (I)' },
  { sep: true },
  { id: 'raster', icon: 'filters', label: 'ویرایشگر رستری (miniPaint)' },
  { id: 'vector', icon: 'scissors', label: 'ویرایشگر برداری (SVG-Edit)' },
  { id: 'patterns', icon: 'patterns', label: 'مولدهای الگو' },
  { id: 'assets', icon: 'shapes', label: 'کتابخانه دارایی' },
  { id: 'fonts', icon: 'fonts', label: 'مدیر فونت' },
];

App.buildToolbar = function () {
  const rail = $('toolrail');
  rail.innerHTML = '';
  for (const t of TOOLS) {
    if (t.sep) { const s = document.createElement('div'); s.className = 'sep'; rail.appendChild(s); continue; }
    const b = document.createElement('button');
    b.className = 'tool'; b.dataset.tool = t.id; b.title = t.label;
    const ic = `/resources/assets/icons/tabler/${t.icon}.svg`;
    b.innerHTML = `<img src="${ic}" alt="" onerror="this.replaceWith(document.createTextNode('·'))">`;
    b.onclick = () => App.setTool(t.id);
    rail.appendChild(b);
  }
};

App.setTool = function (tool) {
  App.state.tool = tool;
  document.querySelectorAll('#toolrail .tool').forEach(b =>
    b.classList.toggle('active', b.dataset.tool === tool));
  $('ctx-tool-label').textContent = { select: 'ابزار انتخاب', templates: 'قالب‌های آماده',
    rect: 'مستطیل', roundrect: 'مستطیل گرد',
    circle: 'دایره', ellipse: 'بیضی', triangle: 'مثلث', polygon: 'شش‌ضلعی', star: 'ستاره',
    line: 'خط', arrow: 'پیکان', speech: 'حباب گفتار', frame: 'کادر', svgpath: 'مسیر SVG',
    draw: 'قلم آزاد', text: 'متن', image: 'تصویر' }[tool] || tool;
  canvas.isDrawingMode = tool === 'draw';
  if (tool === 'draw') {
    canvas.freeDrawingBrush = new F.PencilBrush(canvas);
    canvas.freeDrawingBrush.color = $('q-fill').value;
    canvas.freeDrawingBrush.width = 4;
  }
  if (tool === 'text') App.addText();
  if (tool === 'image') $('file-image').click();
  if (['rect', 'roundrect', 'circle', 'ellipse', 'triangle', 'line', 'arrow',
       'star', 'polygon', 'speech', 'frame', 'svgpath'].includes(tool)) {
    App.addShape(tool);
    App.setTool('select');
  }
  if (tool === 'raster' || tool === 'vector' || tool === 'patterns' || tool === 'assets' || tool === 'fonts' || tool === 'templates') {
    window.UI.openDialog(tool);
    App.setTool('select');
  }
};

/* ---------- events ---------- */
canvas.on('object:added', scheduleSnapshot);
canvas.on('object:modified', () => { App.pushContext(); App.refreshLayers(); scheduleSnapshot(); });
canvas.on('object:removed', scheduleSnapshot);
canvas.on('path:created', () => App.setTool('select'));
canvas.on('text:changed', scheduleSnapshot);
canvas.on('selection:created', () => { App.pushContext(); App.refreshLayers(); App.updateStatus(); });
canvas.on('selection:updated', () => { App.pushContext(); App.refreshLayers(); App.updateStatus(); });
canvas.on('selection:cleared', () => { App.refreshLayers(); App.updateStatus(); });

/* snapping + pan + zoom */
let spaceDown = false;
/* نشانه‌گیری هوشمند: لبه و مرکز سند + خط راهنمای زنده */
let snapLinesActive = false;
const clearSnapLines = () => {
  if (!snapLinesActive) return;
  snapLinesActive = false;
  window.UI_showSnapLines && window.UI_showSnapLines([]);
};
canvas.on('object:moving', e => {
  if (!$('chk-snap').checked) return;
  const o = e.target;
  const w = o.getScaledWidth(), h = o.getScaledHeight();
  const tol = 8 / Math.max(0.2, App.state.zoom);
  const lines = [];
  for (const [v, t] of [[o.left, 0], [o.left + w / 2, App.doc.w / 2], [o.left + w, App.doc.w]]) {
    if (Math.abs(v - t) < tol) { o.set('left', o.left + (t - v)); lines.push({ axis: 'v', pos: t }); break; }
  }
  for (const [v, t] of [[o.top, 0], [o.top + h / 2, App.doc.h / 2], [o.top + h, App.doc.h]]) {
    if (Math.abs(v - t) < tol) { o.set('top', o.top + (t - v)); lines.push({ axis: 'h', pos: t }); break; }
  }
  snapLinesActive = lines.length > 0;
  window.UI_showSnapLines && window.UI_showSnapLines(lines);
});
canvas.on('object:modified', clearSnapLines);
canvas.on('mouse:up', clearSnapLines);

const wrap = $('canvas-wrap');
wrap.addEventListener('wheel', e => {
  if (!e.ctrlKey && !e.metaKey) return;
  e.preventDefault();
  App.setZoom(App.state.zoom * (e.deltaY < 0 ? 1.1 : 0.9));
}, { passive: false });
wrap.addEventListener('mousemove', e => {
  const r = wrap.getBoundingClientRect();
  const x = Math.round((e.clientX - r.left + wrap.scrollLeft) / App.state.zoom);
  const y = Math.round((e.clientY - r.top + wrap.scrollTop) / App.state.zoom);
  $('status-pos').textContent = `${x}, ${y}`;
});
wrap.addEventListener('dragover', e => e.preventDefault());
wrap.addEventListener('drop', e => {
  e.preventDefault();
  const f = [...e.dataTransfer.files].find(x => x.type.startsWith('image/'));
  if (f) App.addImageFile(f);
});
document.addEventListener('keydown', e => {
  if (e.code === 'Space') spaceDown = true;
  const tag = document.activeElement.tagName;
  if (/INPUT|TEXTAREA|SELECT/.test(tag)) return;
  const editing = canvas.getActiveObject() && canvas.getActiveObject().isEditing;
  if (editing) return;  // never fire tool shortcuts while typing inside a text object
  if (e.key === 'Delete') App.deleteSel();
  if ((e.ctrlKey || e.metaKey) && e.key === 'd') { e.preventDefault(); App.duplicate(); }
  if ((e.ctrlKey || e.metaKey) && e.key === 'z' && !e.shiftKey) { e.preventDefault(); App.restore(App.state.histIdx - 1); }
  if ((e.ctrlKey || e.metaKey) && (e.key === 'y' || (e.key === 'z' && e.shiftKey))) { e.preventDefault(); App.restore(App.state.histIdx + 1); }
  if ((e.ctrlKey || e.metaKey) && e.key === 'g') { e.preventDefault(); e.shiftKey ? App.ungroup() : App.group(); }
  if ((e.ctrlKey || e.metaKey) && e.key === 's') { e.preventDefault(); App.saveProject(false); }
  if ((e.ctrlKey || e.metaKey) && e.key === 'c') { e.preventDefault(); App.copySel(); }
  if ((e.ctrlKey || e.metaKey) && e.key === 'x') { e.preventDefault(); App.cutSel(); }
  if ((e.ctrlKey || e.metaKey) && e.key === 'v') { e.preventDefault(); App.paste(); }
  if ((e.ctrlKey || e.metaKey) && e.key === '0') { e.preventDefault(); App.zoomFit(); }
  if ((e.ctrlKey || e.metaKey) && e.key === '1') { e.preventDefault(); App.setZoom(1); }
  if ((e.ctrlKey || e.metaKey) && e.key === ']') { e.preventDefault(); App.order('up'); }
  if ((e.ctrlKey || e.metaKey) && e.key === '[') { e.preventDefault(); App.order('down'); }
  const k = e.key.toLowerCase();
  if (!e.ctrlKey && !e.metaKey) {
    if (k === 'v' || k === 'escape') App.setTool('select');
    if (k === 't') App.setTool('text');
    if (k === 'r') App.addShape('rect');
    if (k === 'o') App.addShape('circle');
    if (k === 'l') App.addShape('line');
    if (k === 'p') App.setTool('draw');
    if (k === '+' || k === '=') App.setZoom(App.state.zoom * 1.2);
    if (k === '-') App.setZoom(App.state.zoom * 0.83);
  }
  if (App.sel() && ['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown'].includes(e.key)) {
    e.preventDefault();
    const step = e.shiftKey ? 10 : 1;
    const o = App.sel();
    if (e.key === 'ArrowLeft') o.set('left', o.left - step);
    if (e.key === 'ArrowRight') o.set('left', o.left + step);
    if (e.key === 'ArrowUp') o.set('top', o.top - step);
    if (e.key === 'ArrowDown') o.set('top', o.top + step);
    canvas.requestRenderAll(); App.pushContext();
  }
});
document.addEventListener('keyup', e => { if (e.code === 'Space') spaceDown = false; });

/* context push → contextbar fields */
App.pushContext = function () {
  const o = App.sel();
  if (!o) return;
  const set = (id, v) => { $(id).value = Math.round(v * 100) / 100; };
  set('q-w', o.getScaledWidth()); set('q-h', o.getScaledHeight());
  set('q-x', o.left); set('q-y', o.top); set('q-angle', o.angle || 0);
  $('q-fill').value = toHex(o.fill) || '#1d1a16';
  $('q-stroke').value = toHex(o.stroke) || '#1d1a16';
  $('p-opacity').value = Math.round((o.opacity ?? 1) * 100);
  set('p-skewx', o.skewX || 0); set('p-skewy', o.skewY || 0);
  if (o.type === 'rect') set('p-rx', o.rx || 0);
  $('p-strokew2').value = o.strokeWidth || 0;
  if (/text/.test(o.type)) {
    $('t-family').value = o.fontFamily; $('t-size').value = o.fontSize;
    $('t-lh').value = o.lineHeight; $('t-align').value = o.textAlign;
    $('t-direction').value = o.direction || 'ltr';
    $('t-color').value = toHex(o.fill) || '#1d1a16';
    $('t-weight').value = String(o.fontWeight || 400);
    $('t-spacing').value = o.charSpacing || 0;
    $('spacing-warn').hidden = !(+o.charSpacing && (o.direction === 'rtl'));
  }
};
function toHex(c) {
  if (typeof c === 'string' && c.startsWith('#')) return c;
  if (!c || typeof c === 'object') return null;
  try {
    const src = F.Color.sourceFromHex(c) || F.Color.fromName(c);
    if (!src) return null;
    return '#' + src.slice(0, 3).map(v => (+v).toString(16).padStart(2, '0')).join('');
  } catch { return null; }
}
App.toHex = toHex;

/* ---------- boot ---------- */
(async () => {
  App.buildToolbar();
  await Fonts.load();
  Fonts.fillSelect($('t-family'));
  App.resizeCanvas();
  App.zoomFit();
  window.UI.init = uiInit;  // extend, never overwrite (ui.js registers openDialog/guides)
  window.MiniPaintBridge = MiniPaintBridge; window.SvgEditBridge = SvgEditBridge;
  window.UI.init();
  window.LayersMod.init();
  window.ImageFX.init();
  window.ColorMod.init();
  window.BridgesUI = { init() { wireFocusBadge('mp-frame', 'mp-focus'); wireFocusBadge('sv-frame', 'sv-focus'); } };
  window.BridgesUI.init();
  App.snapshot();
  App.refreshLayers();
  App.updateStatus();
  // restore autosave session — with an HONEST notice + easy fresh start
  let restored = false;
  try {
    const auto = localStorage.getItem('pgd-autosave');
    if (auto) {
      const p = JSON.parse(auto);
      if (p && p.fabric && p.fabric.objects && p.fabric.objects.length) {
        App.doc = p.doc;
        App.state.restoring = true;
        canvas.loadFromJSON(p.fabric, () => {
          App.resizeCanvas(); App.state.restoring = false;
          App.snapshot(); App.refreshLayers(); App.updateStatus();
          restored = true;
          toast('نشست قبلی بازیابی شد — برای شروع تازه: پنل سند ← جدید', 5000);
        });
      }
    }
  } catch (e) { /* ignore */ }
  if (!restored) setTimeout(() => { $('start-screen').classList.remove('closed'); }, 250);
  App.updateStatus();
})();
