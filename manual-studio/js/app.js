// app.js — Manual Studio core: canvas, tools, panels, undo, save/open, export.
// Non-AI by design: this module never calls any network service beyond the
// app's own static files. Documented scope: see docs/LIMITATIONS.md.
import { Fonts } from './fonts.js';
import { Assets } from './assets.js';
import { generatePattern } from './generators.js';
import { MiniPaintBridge, SvgEditBridge } from './bridges.js';

const $ = id => document.getElementById(id);
const F = window.fabric;

/* ---------- state ---------- */
const state = {
  doc: { w: 1080, h: 1350, bg: '#ffffff' },
  tool: 'select',
  zoom: 1,
  history: [], histIdx: -1,
  restoring: false,
  pendingDrawTool: null,
};

const canvas = new F.Canvas('c', {
  backgroundColor: state.doc.bg,
  preserveObjectStacking: true,
  selection: true,
  controlsAboveOverlay: true,
});

/* ---------- helpers ---------- */
function toast(msg, ms = 2200) {
  const t = $('toast');
  t.textContent = msg;
  t.hidden = false;
  clearTimeout(t._h);
  t._h = setTimeout(() => { t.hidden = true; }, ms);
}

function active() { return canvas.getActiveObject(); }

function resizeCanvas() {
  canvas.setWidth(state.doc.w);
  canvas.setHeight(state.doc.h);
  canvas.backgroundColor = state.doc.bg;
  canvas.setZoom(state.zoom);
  applyZoomViewport();
  $('status-size').textContent = `${state.doc.w}×${state.doc.h}`;
  canvas.requestRenderAll();
}

function applyZoomViewport() {
  canvas.setDimensions({width: state.doc.w * state.zoom, height: state.doc.h * state.zoom});
  canvas.calcOffset();
  canvas.requestRenderAll();
  $('status-zoom').textContent = `${Math.round(state.zoom * 100)}٪`;
}

function fitToScreen() {
  const wrap = $('canvas-wrap');
  const zw = (wrap.clientWidth - 60) / state.doc.w;
  const zh = (wrap.clientHeight - 60) / state.doc.h;
  state.zoom = Math.max(0.05, Math.min(zw, zh));
  applyZoomViewport();
}

/* ---------- undo / redo ---------- */
function snapshot() {
  if (state.restoring) return;
  try {
    var json = JSON.stringify(canvas.toJSON());
  } catch (e) { console.error('snapshot skipped:', e); return; }
  state.history = state.history.slice(0, state.histIdx + 1);
  state.history.push(json);
  if (state.history.length > 50) state.history.shift();
  state.histIdx = state.history.length - 1;
}

function restore(idx) {
  if (idx < 0 || idx >= state.history.length) return;
  state.restoring = true;
  canvas.loadFromJSON(state.history[idx], () => {
    canvas.requestRenderAll();
    state.restoring = false;
    refreshLayers();
  });
  state.histIdx = idx;
}

let snapTimer = null;
function scheduleSnapshot() {
  clearTimeout(snapTimer);
  snapTimer = setTimeout(snapshot, 350);
}

canvas.on('object:added', scheduleSnapshot);
canvas.on('object:modified', scheduleSnapshot);
canvas.on('object:removed', scheduleSnapshot);
canvas.on('path:created', scheduleSnapshot);
canvas.on('text:changed', scheduleSnapshot);

/* ---------- tools ---------- */
const PEN = { colors: ['#1d1a16', '#B3402A', '#16264C', '#2AA79B', '#E8C46B', '#F2EDE4', '#C4622D', '#8FD3A7', '#666055', '#ffffff'] };

function nextDefaults() {
  const fill = $('p-fill').value;
  const stroke = $('p-stroke').value;
  const sw = +$('p-strokew').value;
  return {fill, stroke, strokeWidth: sw};
}

function addShape(kind) {
  const d = nextDefaults();
  const cx = state.doc.w / 2, cy = state.doc.h / 2;
  const s = Math.min(state.doc.w, state.doc.h) * 0.3;
  let obj = null;
  switch (kind) {
    case 'rect': obj = new F.Rect({width: s, height: s * 0.8, rx: 0, ...d}); break;
    case 'roundrect': obj = new F.Rect({width: s, height: s * 0.8, rx: s * 0.12, ry: s * 0.12, ...d}); break;
    case 'circle': obj = new F.Circle({radius: s / 2, ...d}); break;
    case 'ellipse': obj = new F.Ellipse({rx: s / 2, ry: s / 3, ...d}); break;
    case 'triangle': obj = new F.Triangle({width: s, height: s, ...d}); break;
    case 'line': obj = new F.Line([cx - s / 2, cy, cx + s / 2, cy],
      {stroke: d.fill, strokeWidth: Math.max(2, d.strokeWidth || 3)}); break;
    case 'arrow': {
      const x1 = cx - s / 2, x2 = cx + s / 2, y = cy;
      const head = new F.Triangle({width: 22, height: 22, angle: 90,
        left: x2, top: y, fill: d.fill, originX: 'center', originY: 'center'});
      obj = new F.Group([
        new F.Line([x1, y, x2, y], {stroke: d.fill, strokeWidth: Math.max(2, d.strokeWidth || 4)}),
        head]);
      break;
    }
    case 'star': {
      const pts = [];
      for (let i = 0; i < 10; i++) {
        const a = Math.PI * i / 5 - Math.PI / 2;
        const rr = i % 2 === 0 ? s / 2 : s / 5;
        pts.push({x: cx + rr * Math.cos(a), y: cy + rr * Math.sin(a)});
      }
      obj = new F.Polygon(pts, {...d});
      break;
    }
    case 'polygon': {
      const n = 6;
      const pts = [];
      for (let i = 0; i < n; i++) {
        const a = TAU * i / n - Math.PI / 2;
        pts.push({x: cx + s / 2 * Math.cos(a), y: cy + s / 2 * Math.sin(a)});
      }
      obj = new F.Polygon(pts, {...d});
      break;
    }
  }
  if (obj) {
    obj.set({left: cx - obj.getScaledWidth() / 2, top: cy - obj.getScaledHeight() / 2});
    canvas.add(obj);
    canvas.setActiveObject(obj);
    canvas.requestRenderAll();
  }
}
const TAU = Math.PI * 2;

function addTextbox() {
  const fam = $('t-family').value || 'Vazirmatn';
  const t = new F.Textbox('متن فارسی خود را بنویسید', {
    left: state.doc.w * 0.15, top: state.doc.h * 0.3,
    width: state.doc.w * 0.7,
    fontFamily: fam, fontSize: +$('t-size').value,
    lineHeight: +$('t-lh').value,
    textAlign: $('t-align').value,
    direction: $('t-direction').value,
    fill: $('t-color').value,
    splitByGrapheme: false,
  });
  t.set('fontWeight', $('t-weight').value);
  canvas.add(t);
  canvas.setActiveObject(t);
  canvas.requestRenderAll();
  t.enterEditing();
}

function addImageFile(file) {
  const reader = new FileReader();
  reader.onload = e => {
    F.Image.fromURL(e.target.result, img => {
      const maxW = state.doc.w * 0.8;
      if (img.width > maxW) img.scaleToWidth(maxW);
      if (img.height > state.doc.h * 0.85) img.scaleToHeight(state.doc.h * 0.85);
      img.set({left: state.doc.w / 2 - img.getScaledWidth() / 2,
               top: state.doc.h / 2 - img.getScaledHeight() / 2});
      canvas.add(img);
      canvas.setActiveObject(img);
      canvas.requestRenderAll();
      scheduleSnapshot();
    }, {crossOrigin: 'anonymous'});
  };
  reader.readAsDataURL(file);
}

/* drag-drop images onto canvas */
const wrap = $('canvas-wrap');
wrap.addEventListener('dragover', e => { e.preventDefault(); });
wrap.addEventListener('drop', e => {
  e.preventDefault();
  const f = [...e.dataTransfer.files].find(x => x.type.startsWith('image/'));
  if (f) addImageFile(f);
});

/* tool rail */
document.querySelectorAll('#toolrail .tool[data-tool]').forEach(btn => {
  btn.onclick = () => setTool(btn.dataset.tool);
});
function setTool(tool) {
  state.tool = tool;
  document.querySelectorAll('#toolrail .tool').forEach(b =>
    b.classList.toggle('active', b.dataset.tool === tool));
  canvas.isDrawingMode = tool === 'draw';
  if (tool === 'draw') {
    canvas.freeDrawingBrush = new F.PencilBrush(canvas);
    canvas.freeDrawingBrush.color = $('p-fill').value;
    canvas.freeDrawingBrush.width = 4;
  }
  if (tool === 'text') addTextbox();
  if (tool === 'image') $('file-image').click();
  if (['rect', 'roundrect', 'circle', 'ellipse', 'triangle', 'line', 'arrow', 'star', 'polygon'].includes(tool)) {
    addShape(tool);
    setTool('select');
  }
}
canvas.on('path:created', () => setTool('select'));

/* ---------- selection-driven panels ---------- */
function refreshLayers() {
  const list = $('layers-list');
  list.innerHTML = '';
  const objs = canvas.getObjects().slice().reverse();
  objs.forEach((o, i) => {
    const li = document.createElement('li');
    li.className = o === active() ? 'sel' : '';
    li.innerHTML = `<span>${i + 1}</span>
      <span class="ltype">${typeName(o)}</span><span class="spacer"></span>
      <button title="نمایش/مخفی">${o.visible ? '👁' : '—'}</button>
      <button title="قفل">${o.lockMovementX ? '🔒' : '🔓'}</button>`;
    li.onclick = e => {
      if (e.target.tagName === 'BUTTON') return;
      canvas.setActiveObject(o);
      canvas.requestRenderAll();
      refreshLayers();
    };
    const [bVis, bLock] = li.querySelectorAll('button');
    bVis.onclick = () => { o.visible = !o.visible; canvas.requestRenderAll(); refreshLayers(); scheduleSnapshot(); };
    bLock.onclick = () => {
      const lock = !o.lockMovementX;
      o.set({lockMovementX: lock, lockMovementY: lock, lockRotation: lock,
             lockScalingX: lock, lockScalingY: lock});
      refreshLayers(); scheduleSnapshot();
    };
    list.appendChild(li);
  });
}
function typeName(o) {
  const names = {textbox: 'متن', 'i-text': 'متن', text: 'متن', image: 'تصویر',
    path: 'مسیر', group: 'گروه', rect: 'مستطیل', circle: 'دایره', ellipse: 'بیضی',
    triangle: 'مثلث', line: 'خط', polygon: 'چندضلعی'};
  return names[o.type] || o.type;
}

function pushPropsToPanel() {
  const o = active();
  if (!o) return;
  const set = (id, v) => { $(id).value = Math.round(v * 100) / 100; };
  $('p-fill').value = rgbToHex(o.fill) || '#000000';
  $('p-stroke').value = rgbToHex(o.stroke) || '#000000';
  $('p-strokew').value = o.strokeWidth || 0;
  $('p-opacity').value = Math.round((o.opacity ?? 1) * 100);
  set('p-x', o.left); set('p-y', o.top);
  set('p-w', o.getScaledWidth()); set('p-h', o.getScaledHeight());
  set('p-angle', o.angle || 0);
  set('p-skewx', o.skewX || 0); set('p-skewy', o.skewY || 0);
  if (o.type === 'rect') set('p-rx', o.rx || 0);
  if (o.type === 'textbox' || o.type === 'i-text' || o.type === 'text') {
    $('t-family').value = o.fontFamily;
    $('t-size').value = o.fontSize;
    $('t-lh').value = o.lineHeight;
    $('t-align').value = o.textAlign;
    $('t-direction').value = o.direction || 'rtl';
    $('t-color').value = rgbToHex(o.fill) || '#000000';
    $('t-weight').value = String(o.fontWeight || 400);
    $('t-spacing').value = o.charSpacing || 0;
  }
}
function rgbToHex(c) {
  if (typeof c === 'string' && c.startsWith('#')) return c;
  if (!c) return null;
  try {
    const m = F.Color.fromName(c) || c;
    const src = Array.isArray(m) ? m : F.Color.sourceFromHex(c) || [0, 0, 0];
    return '#' + src.slice(0, 3).map(v => (+v).toString(16).padStart(2, '0')).join('');
  } catch { return null; }
}

canvas.on('selection:created', () => { pushPropsToPanel(); refreshLayers(); });
canvas.on('selection:updated', () => { pushPropsToPanel(); refreshLayers(); });
canvas.on('selection:cleared', refreshLayers);
canvas.on('object:modified', () => { pushPropsToPanel(); refreshLayers(); });

/* property inputs */
const propBindings = [
  ['p-fill', o => o.set('fill', $('p-fill').value)],
  ['p-stroke', o => o.set('stroke', $('p-stroke').value)],
  ['p-strokew', o => o.set('strokeWidth', +$('p-strokew').value)],
  ['p-opacity', o => o.set('opacity', +$('p-opacity').value / 100)],
  ['p-x', o => o.set('left', +$('p-x').value)],
  ['p-y', o => o.set('top', +$('p-y').value)],
  ['p-w', o => o.scaleToWidth(Math.max(4, +$('p-w').value))],
  ['p-h', o => o.scaleToHeight(Math.max(4, +$('p-h').value))],
  ['p-angle', o => o.rotate(+$('p-angle').value)],
  ['p-skewx', o => o.set('skewX', +$('p-skewx').value)],
  ['p-skewy', o => o.set('skewY', +$('p-skewy').value)],
  ['p-rx', o => o.type === 'rect' && o.set({rx: +$('p-rx').value, ry: +$('p-rx').value})],
];
for (const [id, fn] of propBindings) {
  $(id).addEventListener('change', () => {
    const o = active();
    if (!o) return;
    fn(o);
    canvas.requestRenderAll();
    scheduleSnapshot();   // property edits participate in undo history
  });
}

/* typography controls */
function applyType(fn) {
  const o = active();
  if (!o || !/text/.test(o.type)) return;
  fn(o);
  canvas.requestRenderAll();
  scheduleSnapshot();
}
$('t-family').addEventListener('change', () => applyType(o => o.set('fontFamily', $('t-family').value)));
$('t-weight').addEventListener('change', () => applyType(o => o.set('fontWeight', $('t-weight').value)));
$('t-size').addEventListener('change', () => applyType(o => o.set('fontSize', +$('t-size').value)));
$('t-lh').addEventListener('change', () => applyType(o => o.set('lineHeight', +$('t-lh').value)));
$('t-align').addEventListener('change', () => applyType(o => o.set('textAlign', $('t-align').value)));
$('t-direction').addEventListener('change', () => applyType(o => o.set('direction', $('t-direction').value)));
$('t-color').addEventListener('change', () => applyType(o => o.set('fill', $('t-color').value)));
$('t-spacing').addEventListener('change', () => {
  applyType(o => o.set('charSpacing', +$('t-spacing').value));
  $('spacing-warn').hidden = !(+$('t-spacing').value && ($('t-direction').value === 'rtl'));
});
document.addEventListener('font-picked', e => {
  const o = active();
  if (o && /text/.test(o.type)) {
    o.set('fontFamily', e.detail);
    canvas.requestRenderAll(); scheduleSnapshot(); toast(`قلم روی انتخاب: ${e.detail}`);
  } else {
    $('t-family').value = e.detail;
    toast(`قلم فعال برای متن بعدی: ${e.detail}`);
  }
});

/* swatches */
(function fillSwatches() {
  const box = $('swatches');
  for (const c of PEN.colors.concat(['#F6F1E7', '#0E3B2E', '#1B4BD8', '#E64980', '#12868F'])) {
    const b = document.createElement('button');
    b.style.background = c;
    b.title = c;
    b.onclick = () => {
      const o = active();
      if (o) { o.set('fill', c); canvas.requestRenderAll(); scheduleSnapshot(); }
      $('p-fill').value = c;
    };
    box.appendChild(b);
  }
})();

/* align buttons */
document.querySelectorAll('[data-align]').forEach(b => {
  b.onclick = () => {
    const o = active();
    if (!o) return;
    const w = o.getScaledWidth(), h = o.getScaledHeight();
    const m = {left: 0, 'center-h': (state.doc.w - w) / 2, right: state.doc.w - w,
               top: 0, 'center-v': (state.doc.h - h) / 2, bottom: state.doc.h - h}[b.dataset.align];
    if (['left', 'center-h', 'right'].includes(b.dataset.align)) o.set('left', m);
    else o.set('top', m);
    canvas.requestRenderAll(); scheduleSnapshot();
  };
});

/* layers ops */
$('btn-layer-up').onclick = () => { const o = active(); if (o) { canvas.bringForward(o); refreshLayers(); scheduleSnapshot(); } };
$('btn-layer-down').onclick = () => { const o = active(); if (o) { canvas.sendBackwards(o); refreshLayers(); scheduleSnapshot(); } };
$('btn-group').onclick = () => {
  const sel = canvas.getActiveObjects();
  if (sel.length > 1) {
    const g = new F.Group(sel);
    sel.forEach(o => canvas.remove(o));
    canvas.add(g); canvas.setActiveObject(g);
    refreshLayers(); scheduleSnapshot();
  } else toast('بیش از یک شیء انتخاب کنید');
};
$('btn-ungroup').onclick = () => {
  const o = active();
  if (o && o.type === 'group') {
    o.getObjects().forEach(child => canvas.add(child));
    canvas.remove(o);
    refreshLayers(); scheduleSnapshot();
  } else if (o && o.type === 'activeSelection') {
    canvas.discardActiveObject();
    o.getObjects().forEach(x => canvas.add(x));
    refreshLayers(); scheduleSnapshot();
  } else toast('یک گروه انتخاب کنید');
};
$('btn-dup').onclick = () => {
  const o = active();
  if (!o) return;
  o.clone(c => {
    c.set({left: o.left + 40, top: o.top + 40});
    canvas.add(c); canvas.setActiveObject(c);
    refreshLayers(); scheduleSnapshot();
  });
};
$('btn-del').onclick = () => {
  const o = active();
  if (!o) return;
  canvas.remove(o);
  refreshLayers(); scheduleSnapshot();
};
document.addEventListener('keydown', e => {
  if (e.key === 'Delete' && active() && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) {
    canvas.remove(active()); refreshLayers(); scheduleSnapshot();
  }
});

/* ---------- zoom / pan / rulers / guides / snap ---------- */
wrap.addEventListener('wheel', e => {
  if (!e.ctrlKey && !e.metaKey) return;
  e.preventDefault();
  state.zoom = Math.max(0.05, Math.min(4, state.zoom * (e.deltaY < 0 ? 1.1 : 0.9)));
  applyZoomViewport();
}, {passive: false});
$('btn-fit').onclick = fitToScreen;

wrap.addEventListener('mousemove', e => {
  const r = wrap.getBoundingClientRect();
  const x = Math.round((e.clientX - r.left + wrap.scrollLeft) / state.zoom);
  const y = Math.round((e.clientY - r.top + wrap.scrollTop) / state.zoom);
  $('status-pos').textContent = `${x} , ${y}`;
});

function drawRulers() {
  const step = 100 * state.zoom;
  const mk = (el, vertical) => {
    el.innerHTML = '';
    const frag = document.createDocumentFragment();
    for (let px = 0; px < Math.max(state.doc.w, state.doc.h) * state.zoom; px += step) {
      const t = document.createElement('div');
      t.textContent = Math.round(px / state.zoom);
      t.style.cssText = `position:absolute;${vertical ? 'top' : 'inset-inline-start'}:${px + 4}px;font-size:8px;color:var(--muted);`;
      frag.appendChild(t);
    }
    el.style.position = 'relative';
    el.appendChild(frag);
  };
  mk($('ruler-h'), false);
  mk($('ruler-v'), true);
}
drawRulers();

function drawGuides() {
  const ov = $('guides-overlay');
  ov.hidden = !$('chk-guides').checked;
  if (ov.hidden) return;
  const bleed = $('chk-bleed').checked;
  const px = v => v * state.zoom;
  ov.style.cssText = `position:absolute;width:${px(state.doc.w)}px;height:${px(state.doc.h)}px;pointer-events:none;`;
  ov.innerHTML = `
    <div style="position:absolute;inset:0;outline:2px dashed #1B4BD8AA"></div>
    <div style="position:absolute;left:50%;top:0;bottom:0;border-inline-start:1px solid #B3402A88"></div>
    <div style="position:absolute;top:50%;left:0;right:0;border-top:1px solid #B3402A88"></div>
    <div style="position:absolute;inset:${px(state.doc.w * 0.06)}px;outline:1px dashed #2AA79BAA"></div>
    ${bleed ? `<div style="position:absolute;inset:-10px;outline:1px dashed #E8C46BAA"></div>` : ''}`;
  wrap.querySelectorAll('.guides-overlay').forEach(() => {});
  if (!ov.parentElement) wrap.appendChild(ov);
}
$('chk-guides').addEventListener('change', drawGuides);
$('chk-bleed').addEventListener('change', drawGuides);

canvas.on('object:moving', e => {
  if (!$('chk-snap').checked) return;
  const o = e.target;
  const cx = state.doc.w / 2, cy = state.doc.h / 2;
  const snap = (v, target) => Math.abs(v - target) < 8 ? target : v;
  o.set({left: snap(o.left + o.getScaledWidth() / 2, cx) - o.getScaledWidth() / 2,
         top: snap(o.top + o.getScaledHeight() / 2, cy) - o.getScaledHeight() / 2});
});

/* ---------- document dialog ---------- */
$('btn-new').onclick = () => $('dlg-doc').showModal();
$('doc-cancel').onclick = () => $('dlg-doc').close();
$('doc-preset').addEventListener('change', () => {
  const v = $('doc-preset').value;
  if (v !== 'custom') {
    const [w, h] = v.split('x');
    $('doc-w').value = w; $('doc-h').value = h;
  }
});
$('doc-ok').onclick = () => {
  state.doc = {w: +$('doc-w').value, h: +$('doc-h').value, bg: $('doc-bg').value};
  canvas.clear();
  resizeCanvas();
  drawGuides();
  drawRulers();
  snapshot();
  $('dlg-doc').close();
  toast(`سند جدید: ${state.doc.w}×${state.doc.h}`);
};
$('btn-doc').onclick = () => $('dlg-doc').showModal();

/* ---------- undo / redo buttons ---------- */
$('btn-undo').onclick = () => restore(state.histIdx - 1);
$('btn-redo').onclick = () => restore(state.histIdx + 1);
document.addEventListener('keydown', e => {
  if ((e.ctrlKey || e.metaKey) && e.key === 'z' && !e.shiftKey) { e.preventDefault(); restore(state.histIdx - 1); }
  if ((e.ctrlKey || e.metaKey) && (e.key === 'y' || (e.key === 'z' && e.shiftKey))) { e.preventDefault(); restore(state.histIdx + 1); }
});

/* ---------- save / open project ---------- */
$('btn-save').onclick = () => {
  const project = {
    format: 'pgd-project', version: 1,
    doc: state.doc,
    fabric: canvas.toJSON(),
  };
  const blob = new Blob([JSON.stringify(project, null, 1)], {type: 'application/json'});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'poster.pgd.json';
  a.click();
  toast('پروژه ذخیره شد (پوستر.pgd.json)');
};
$('btn-open').onclick = () => $('file-project').click();
$('file-project').addEventListener('change', e => {
  const f = e.target.files[0];
  if (!f) return;
  f.text().then(txt => {
    const p = JSON.parse(txt);
    if (p.format !== 'pgd-project') { toast('قالب پروژه معتبر نیست'); return; }
    state.doc = p.doc;
    state.restoring = true;
    canvas.loadFromJSON(p.fabric, () => {
      resizeCanvas(); drawGuides(); drawRulers();
      state.restoring = false;
      snapshot();
      refreshLayers();
      toast('پروژه باز شد');
    });
  });
  e.target.value = '';
});

/* ---------- export ---------- */
$('btn-export').onclick = () => $('dlg-export').showModal();
$('ex-cancel').onclick = () => $('dlg-export').close();
$('ex-ok').onclick = () => {
  const fmt = $('ex-format').value;
  const mult = +$('ex-scale').value;
  canvas.discardActiveObject().requestRenderAll();
  // neutralize zoom so exports are exactly doc-size × multiplier
  const z0 = state.zoom;
  canvas.setZoom(1);
  canvas.setDimensions({width: state.doc.w, height: state.doc.h});
  canvas.requestRenderAll();
  if (fmt === 'svg') {
    const svg = canvas.toSVG({viewport: {x: 0, y: 0, width: state.doc.w, height: state.doc.h}});
    download(new Blob([svg], {type: 'image/svg+xml'}), `poster-${state.doc.w}x${state.doc.h}.svg`);
  } else if (fmt === 'pdf') {
    const data = canvas.toDataURL({format: 'png', multiplier: 2});
    const {jsPDF} = window.jspdf;
    const pdf = new jsPDF({unit: 'px', format: [state.doc.w, state.doc.h],
                           orientation: state.doc.w > state.doc.h ? 'landscape' : 'portrait',
                           hotfixes: ['px_scaling'], compress: true});
    pdf.addImage(data, 'PNG', 0, 0, state.doc.w, state.doc.h);
    pdf.save(`poster-${state.doc.w}x${state.doc.h}.pdf`);
  } else {
    const data = canvas.toDataURL({format: fmt, multiplier: mult, quality: 0.94});
    const a = document.createElement('a');
    a.href = data;
    a.download = `poster-${state.doc.w}x${state.doc.h}@${mult}x.${fmt}`;
    a.click();
  }
  // restore zoom
  state.zoom = z0;
  applyZoomViewport();
  toast('خروجی ساخته شد');
  $('dlg-export').close();
};
function download(blob, name) {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = name;
  a.click();
}

/* ---------- image file input ---------- */
$('file-image').addEventListener('change', e => {
  const f = e.target.files[0];
  if (f) { addImageFile(f); setTool('select'); }
  e.target.value = '';
});

/* ---------- pattern generator modal ---------- */
$('btn-patterns').onclick = () => { $('dlg-patterns').showModal(); rollPreview(); };
$('gen-roll').onclick = () => {
  $('gen-seed').value = Math.floor(Math.random() * 9999);
  rollPreview();
};
['gen-type', 'gen-seed', 'gen-density', 'gen-spacing', 'gen-complexity',
 'gen-color', 'gen-accent'].forEach(id => $(id).addEventListener('change', rollPreview));
function genParams() {
  return {type: $('gen-type').value, seed: +$('gen-seed').value, size: 1000,
          density: +$('gen-density').value, scale: 1, rotation: 0,
          spacing: +$('gen-spacing').value, complexity: +$('gen-complexity').value,
          color: $('gen-color').value, accent: $('gen-accent').value,
          stroke_width: 2, opacity: 1, fill: 'none'};
}
function rollPreview() {
  const svg = generatePattern(genParams());
  $('gen-preview').srcdoc = svg;
  $('gen-preview').dataset.svg = svg;
}
$('gen-insert').onclick = () => {
  const svg = $('gen-preview').dataset.svg;
  F.loadSVGFromString(svg, (objs, opt) => {
    const g = F.util.groupSVGElements(objs, opt);
    g.scaleToWidth(state.doc.w * 0.5);
    g.set({left: state.doc.w / 2 - g.getScaledWidth() / 2,
           top: state.doc.h * 0.15});
    canvas.add(g); canvas.setActiveObject(g);
    canvas.requestRenderAll(); scheduleSnapshot();
    $('dlg-patterns').close();
    toast('الگو در بوم درج شد');
  });
};

/* ---------- assets modal ---------- */
$('btn-assets').onclick = async () => {
  $('dlg-assets').showModal();
  await Assets.load();
  const cats = $('asset-cats');
  cats.innerHTML = '';
  for (const c of ['all', ...Assets.categories()]) {
    const b = document.createElement('button');
    b.textContent = c === 'all' ? 'همه' : c;
    b.onclick = () => {
      Assets.cat = c;
      [...cats.children].forEach(x => x.classList.remove('on'));
      b.classList.add('on');
      Assets.renderGrid($('asset-grid'), Assets.search($('asset-search').value, c));
    };
    cats.appendChild(b);
  }
  Assets.renderGrid($('asset-grid'), Assets.search('', 'all'));
};
$('asset-search').addEventListener('input', e =>
  Assets.renderGrid($('asset-grid'), Assets.search(e.target.value, Assets.cat)));
async function insertAsset(a) {
  const obj = await Assets.insert(canvas, a, state.doc.w);
  scheduleSnapshot();
  $('dlg-assets').close();
  toast(`${a.name_fa || a.name_en} درج شد — ${a.license}`);
  return obj;
}
document.addEventListener('asset-picked', e => insertAsset(e.detail));

/* ---------- fonts modal ---------- */
$('btn-fonts').onclick = async () => {
  $('dlg-fonts').showModal();
  Fonts.renderList($('font-list'), $('font-search').value);
};
$('font-search').addEventListener('input', e =>
  Fonts.renderList($('font-list'), e.target.value));

/* ---------- miniPaint bridge modal ---------- */
$('btn-raster').onclick = () => {
  $('dlg-raster').showModal();
  setStatus('mp-status', 'در حال آماده‌سازی miniPaint…');
  const probe = setInterval(() => {
    if (MiniPaintBridge.ready($('mp-frame'))) {
      setStatus('mp-status', 'miniPaint آماده است (API محلی، آفلاین)');
      clearInterval(probe);
    }
  }, 500);
};
function setStatus(id, msg) { $(id).textContent = msg; }
$('mp-send').onclick = async () => {
  const o = active();
  if (!o || o.type !== 'image') { toast('یک تصویر را انتخاب کنید'); return; }
  try {
    const url = o.getSrc ? o.getSrc() : o.toDataURL();
    await MiniPaintBridge.send($('mp-frame'), url);
    setStatus('mp-status', 'تصویر به miniPaint منتقل شد — ویرایش کنید و «بازگرداندن» را بزنید');
  } catch (ex) { setStatus('mp-status', 'خطا: ' + ex.message); }
};
$('mp-return').onclick = async () => {
  try {
    const dataURL = await MiniPaintBridge.pull($('mp-frame'));
    F.Image.fromURL(dataURL, img => {
      img.scaleToWidth(state.doc.w * 0.7);
      img.set({left: state.doc.w / 2 - img.getScaledWidth() / 2,
               top: state.doc.h / 2 - img.getScaledHeight() / 2});
      canvas.add(img);
      canvas.setActiveObject(img);
      canvas.requestRenderAll(); scheduleSnapshot();
      setStatus('mp-status', 'نتیجه به بوم بازگشت');
      toast('تصویر ویرایش‌شده اضافه شد');
    }, {crossOrigin: 'anonymous'});
  } catch (ex) { setStatus('mp-status', 'خطا: ' + ex.message); }
};

/* ---------- SVG-Edit bridge modal ---------- */
$('btn-svgedit').onclick = () => {
  $('dlg-vector').showModal();
  setStatus('sv-status', 'در حال آماده‌سازی SVG-Edit…');
  const probe = setInterval(() => {
    if (SvgEditBridge.probe($('sv-frame'))) {
      setStatus('sv-status', 'SVG-Edit آماده است — ارسال/بازگرداندن کار می‌کند');
      clearInterval(probe);
    }
  }, 600);
  setTimeout(() => {
    clearInterval(probe);
    if (!SvgEditBridge.editor) {
      setStatus('sv-status', 'API خودکار پیدا نشد — ویرایش دستی داخل قاب انجام دهید؛ ' +
        'SVG نهایی را از دکمه‌های خود SVG-Edit برون‌بگیرید و دوباره بازکردن پروژه در بوم ممکن است لازم باشد.');
    }
  }, 9000);
};
function selectionOrCanvasSvg() {
  const o = active();
  if (o && o.toSVG) return o.toSVG();
  return canvas.toSVG();
}
$('sv-send').onclick = () => {
  try {
    SvgEditBridge.setSvg($('sv-frame'), selectionOrCanvasSvg());
    setStatus('sv-status', 'SVG به ویرایشگر رفت');
  } catch (ex) { setStatus('sv-status', ex.message); }
};
$('sv-return').onclick = async () => {
  try {
    const svg = await SvgEditBridge.getSvg($('sv-frame'));
    F.loadSVGFromString(svg, (objs, opt) => {
      const g = F.util.groupSVGElements(objs, opt);
      g.scaleToWidth(Math.min(state.doc.w * 0.7, g.width));
      g.set({left: state.doc.w / 2 - g.getScaledWidth() / 2,
             top: state.doc.h / 2 - g.getScaledHeight() / 2});
      canvas.add(g); canvas.setActiveObject(g);
      canvas.requestRenderAll(); scheduleSnapshot();
      $('dlg-vector').close();
      toast('SVG ویرایش‌شده به بوم بازگشت');
    });
  } catch (ex) { setStatus('sv-status', ex.message); }
};

/* ---------- boot ---------- */
(async () => {
  await Fonts.load();
  Fonts.fillSelect($('t-family'));
  resizeCanvas();
  fitToScreen();
  drawGuides();
  drawRulers();
  snapshot();
  refreshLayers();
  toast('استودیوی دستی آماده است — مستقل و بدون هوش مصنوعی');
})();

/* test hooks (documented): used by tests/manual-studio/gui_test.py only */
window.__studio = {
  canvas, state, addImageFile, snapshot, restore, scheduleSnapshot, insertAsset,
  ready: () => document.fonts.status === 'loaded' && !!$('t-family').options.length,
};
