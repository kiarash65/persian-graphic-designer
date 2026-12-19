// color.js — palette manager, recent colors, gradient editor, eyedropper.
const $ = id => document.getElementById(id);

const PALETTES = {
  'Studio default': ['#1d1a16', '#B3402A', '#16264C', '#2AA79B', '#E8C46B', '#F2EDE4', '#C4622D', '#8FD3A7', '#666055', '#ffffff'],
  'Persian lapis & gold': ['#16264C', '#D9A441', '#F4EFE3', '#8C2F1B', '#3E6C8E', '#C4A35A', '#20263A', '#EFE3C4', '#7A6C5D', '#141414'],
  'Riso duotone': ['#F2EDE4', '#FF48B0', '#1B4BD8', '#101423', '#333', '#EEE', '#99a', '#2AA79B', '#5a4fcf', '#000'],
  'Dusk desert': ['#14120F', '#F26430', '#F2EDE4', '#8A8578', '#B9B4A5', '#2E2A24', '#57534A', '#D96C2C', '#EFE3C4', '#000'],
  'Editorial print': ['#111111', '#FFFFFF', '#C4453A', '#1D4ED8', '#059669', '#D97706', '#6B7280', '#F3F4F6', '#111827', '#9CA3AF'],
};

let recents = [];
try { recents = JSON.parse(localStorage.getItem('pgd-recents') || '[]'); } catch { }

function pushRecent(hex) {
  if (!hex || !hex.startsWith('#')) return;
  recents = [hex, ...recents.filter(c => c !== hex)].slice(0, 20);
  try { localStorage.setItem('pgd-recents', JSON.stringify(recents)); } catch { }
  renderRecents();
}

function renderSwatches(box, colors, titlePrefix) {
  box.innerHTML = '';
  for (const c of colors) {
    const b = document.createElement('button');
    b.style.background = c;
    b.title = (titlePrefix || '') + c;
    b.onclick = () => applyColor(c);
    box.appendChild(b);
  }
}

function applyColor(c) {
  pushRecent(c);
  const App = window.App;
  const o = App.sel();
  $('q-fill').value = c;
  if (o) {
    App.applyToSel(x => {
      if (/text/.test(x.type)) x.set('fill', c);
      else x.set('fill', c);
    });
    App.toast(`رنگ رویه: ${c}`);
  } else {
    App.toast(`رنگ اشیای بعدی: ${c}`);
  }
}

function renderRecents() {
  renderSwatches($('recents-box'), recents, 'recent ');
}

function init() {
  renderSwatches($('swatches'), PALETTES['Studio default']);
  renderRecents();

  $('btn-recents-toggle').onclick = () => { $('recents-box').hidden = !$('recents-box').hidden; renderRecents(); };
  $('btn-gradient').onclick = () => $('dlg-gradient').showModal();
  $('btn-palettes').onclick = () => {
    const box = $('palette-box');
    box.hidden = !box.hidden;
    if (!box.hidden) {
      const sel = $('palette-select');
      if (!sel.options.length) {
        for (const name of Object.keys(PALETTES)) {
          const o = document.createElement('option'); o.value = name; o.textContent = name;
          sel.appendChild(o);
        }
        sel.addEventListener('change', () =>
          renderSwatches($('palette-swatches'), PALETTES[sel.value]));
      }
      renderSwatches($('palette-swatches'), PALETTES[sel.value]);
    }
  };

  // gradient editor
  $('grad-ok').onclick = () => {
    const o = window.App.sel();
    if (!o) { window.App.toast('اول یک شیء انتخاب کنید'); return; }
    const from = $('grad-from').value, to = $('grad-to').value;
    const angle = +$('grad-angle').value;
    const rad = angle * Math.PI / 180;
    const w = o.width || o.getScaledWidth(), h = o.height || o.getScaledHeight();
    const coord = {
      x1: w / 2 - Math.cos(rad) * w / 2, y1: h / 2 - Math.sin(rad) * h / 2,
      x2: w / 2 + Math.cos(rad) * w / 2, y2: h / 2 + Math.sin(rad) * h / 2,
    };
    const grad = new fabric.Gradient({
      type: 'linear',
      gradientUnits: 'percentage',
      coords: { x1: 0, y1: 0, x2: 100, y2: 100 },
      colorStops: [
        { offset: 0, color: from },
        { offset: 1, color: to },
      ],
    });
    const target = $('grad-target').value;
    window.App.applyToSel(x => x.set(target === 'stroke' ? 'stroke' : 'fill', grad));
    $('dlg-gradient').close();
    window.App.toast(`طیف ${from} → ${to} با زاویه ${angle}°`);
  };
  $('grad-cancel').onclick = () => $('dlg-gradient').close();

  // eyedropper: pick a canvas pixel, apply as fill
  let armed = false;
  $('btn-eyedrop').onclick = () => {
    armed = !armed;
    $('btn-eyedrop').style.borderColor = armed ? 'var(--accent)' : '';
    window.App.toast(armed ? 'قطره‌چکان فعال است — روی بوم کلیک کنید' : 'قطره‌چکان خاموش شد');
    if (armed) {
      const canvas = window.App.canvas;
      const pick = ev => {
        const rect = canvas.lowerCanvasEl.getBoundingClientRect();
        const x = Math.floor((ev.clientX - rect.left) / window.App.state.zoom);
        const y = Math.floor((ev.clientY - rect.top) / window.App.state.zoom);
        const ctx = canvas.getContext();
        let d;
        try { d = ctx.getImageData(Math.max(0, Math.min(canvas.getWidth() - 1, x)),
                                    Math.max(0, Math.min(canvas.getHeight() - 1, y)), 1, 1).data; }
        catch { return; }
        const hex = '#' + [d[0], d[1], d[2]].map(v => v.toString(16).padStart(2, '0')).join('');
        applyColor(hex);
        window.App.toast(`رنگ برداشت‌شده: ${hex}`);
        armed = false;
        $('btn-eyedrop').style.borderColor = '';
        canvas.off('mouse:down', pick);
      };
      canvas.on('mouse:down', pick);
    }
  };
}

export const ColorMod = { init };
window.ColorMod = ColorMod;
