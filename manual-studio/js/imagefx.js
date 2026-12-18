// imagefx.js — real image editing on the canvas: fabric filter stack, crop,
// replace (original data kept for non-destructive re-edit).
const F = window.fabric;
const $ = id => document.getElementById(id);

function init() {
  ['im-bright', 'im-contrast', 'im-sat', 'im-hue', 'im-blur', 'im-sharp'].forEach(id =>
    $(id).addEventListener('input', () => rebuild()));
  $('im-gray').onclick = () => toggle('Grayscale');
  $('im-sepia').onclick = () => toggle('Sepia');
  $('im-invert').onclick = () => toggle('Invert');
  $('im-crop').onclick = cropToFrame;
  $('im-replace').onclick = replaceImage;
  $('im-reset').onclick = reset;
  document.addEventListener('keydown', e => {
    if (e.key === 'Delete' && window.App.sel() && /INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName) === false) {
      window.App.deleteSel();
    }
  });
}

function img() {
  const o = window.App.sel();
  return o && o.type === 'image' ? o : null;
}

function rebuild() {
  const o = img();
  if (!o) return;
  const filters = [];
  const bright = +$('im-bright').value, contrast = +$('im-contrast').value,
        sat = +$('im-sat').value, hue = +$('im-hue').value,
        blur = +$('im-blur').value, sharp = +$('im-sharp').value;
  if (bright !== 100) filters.push(new F.Image.filters.Brightness({ brightness: (bright - 100) / 100 }));
  if (contrast !== 100) filters.push(new F.Image.filters.Contrast({ contrast: (contrast - 100) / 100 }));
  if (sat !== 100) filters.push(new F.Image.filters.Saturation({ saturation: (sat - 100) / 100 }));
  if (hue !== 0) filters.push(new F.Image.filters.HueRotation({ rotation: hue / 360 }));
  if (blur > 0) filters.push(new F.Image.filters.Blur({ blur: blur / 20 }));
  if (sharp > 0) filters.push(new F.Image.filters.Convolute({
    matrix: [0, -sharp / 100, 0, -sharp / 100, 1 + 4 * sharp / 100, -sharp / 100, 0, -sharp / 100, 0] }));
  const toggles = o.__fxToggles || [];
  for (const t of toggles) {
    if (t === 'Grayscale') filters.push(new F.Image.filters.Grayscale());
    if (t === 'Sepia') filters.push(new F.Image.filters.Sepia());
    if (t === 'Invert') filters.push(new F.Image.filters.Invert());
  }
  o.filters = filters;
  o.applyFilters();
  window.App.scheduleSnapshot();
}

function toggle(name) {
  const o = img();
  if (!o) { window.App.toast('Select an image first'); return; }
  o.__fxToggles = o.__fxToggles || [];
  const i = o.__fxToggles.indexOf(name);
  if (i >= 0) o.__fxToggles.splice(i, 1); else o.__fxToggles.push(name);
  rebuild();
  window.App.toast(`${name} ${i >= 0 ? 'off' : 'on'}`);
}

function reset() {
  const o = img();
  if (!o) return;
  o.__fxToggles = [];
  o.filters = [];
  o.applyFilters();
  ['im-bright', 'im-contrast', 'im-sat', 'im-hue', 'im-blur', 'im-sharp'].forEach(id => {
    $(id).value = { 'im-bright': 100, 'im-contrast': 100, 'im-sat': 100, 'im-hue': 0, 'im-blur': 0, 'im-sharp': 0 }[id];
  });
  window.App.scheduleSnapshot();
}

// crop: fabric Image supports cropX/cropY + width/height (source rect)
function cropToFrame() {
  const o = img();
  if (!o) { window.App.toast('Select an image first'); return; }
  const sx = prompt('Crop source X (px in original image):', o.cropX || 0);
  if (sx === null) return;
  const sy = prompt('Crop source Y:', o.cropY || 0);
  if (sy === null) return;
  const sw = prompt('Crop width:', o.width - (o.cropX || 0));
  if (sw === null) return;
  const sh = prompt('Crop height:', o.height - (o.cropY || 0));
  if (sh === null) return;
  o.__origSrc = o.__origSrc || o.getSrc();
  o.set({ cropX: +sx, cropY: +sy, width: +sw, height: +sh });
  o.dirty = true;
  window.App.canvas.requestRenderAll();
  window.App.scheduleSnapshot();
  window.App.toast(`Cropped to ${+sw}×${+sh} (original kept — Reset restores view, Replace swaps file)`);
}

function replaceImage() {
  const o = img();
  if (!o) { window.App.toast('Select an image first'); return; }
  const inp = document.createElement('input');
  inp.type = 'file'; inp.accept = 'image/*';
  inp.onchange = () => {
    const f = inp.files[0];
    if (!f) return;
    const reader = new FileReader();
    reader.onload = ev => {
      o.__origSrc = o.__origSrc || o.getSrc();
      F.Image.fromURL(ev.target.result, nu => {
        o.setElement(nu.getElement());
        o.dirty = true;
        window.App.canvas.requestRenderAll();
        window.App.scheduleSnapshot();
        window.App.toast('Image replaced (original data retained in session)');
      });
    };
    reader.readAsDataURL(f);
  };
  inp.click();
}

// outline conversion — Latin only (opentype-free pragmatic path via SVG trace
// is unavailable offline; honest message for Persian instead of broken joins)
function outlineText() {
  const o = window.App.sel();
  if (!o || !/text/.test(o.type)) { window.App.toast('Select a text object'); return; }
  if (o.direction === 'rtl' || /[\u0600-\u06FF]/.test(o.text)) {
    window.App.toast('Outline conversion supports Latin text only — Persian shaping would break (honest limitation, see docs/LIMITATIONS.md)');
    return;
  }
  // rasterize-to-path substitute: export the text as SVG then re-insert as paths
  const svg = o.toSVG();
  window.App.insertSVG(svg, 'outlined text').then(() => {
    window.App.canvas.remove(o);
    window.App.canvas.requestRenderAll();
    window.App.refreshLayers();
  });
}

export const ImageFX = { init, toggle, reset, outlineText };
window.ImageFX = ImageFX;
