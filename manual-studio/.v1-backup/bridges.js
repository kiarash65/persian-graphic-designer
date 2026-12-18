// bridges.js — same-origin editors: miniPaint (raster) and SVG-Edit (vector).
// Integration notes (verified against upstream docs during this build):
// - miniPaint: documented API = direct JS access to iframe globals
//   (contentWindow.Layers.insert / convert_layers_to_canvas, FileOpen.load_json).
//   No postMessage protocol exists upstream.
// - SVG-Edit 7: ships setSvgString/getSvgString on the editor's svgCanvas;
//   no documented cross-origin postMessage. We probe the iframe for the
//   editor instance; if the upstream API moved, we say so honestly and fall
//   back to manual SVG copy/paste inside the dialog.
export const MiniPaintBridge = {
  status: '',

  ready(frame) {
    return !!frame.contentWindow && !!frame.contentWindow.Layers;
  },

  async send(frame, dataURL) {
    const w = frame.contentWindow;
    if (!w || !w.Layers) throw new Error('miniPaint هنوز آماده نیست');
    return new Promise((resolve, reject) => {
      const img = new Image();
      img.onload = async () => {
        try {
          await w.Layers.insert({type: 'image', data: img, width: img.width,
                                 height: img.height, name: 'from-studio'});
          setTimeout(() => resolve(true), 400);
        } catch (e) { reject(e); }
      };
      img.onerror = () => reject(new Error('بارگذاری تصویر ناموفق'));
      img.src = dataURL;
    });
  },

  async pull(frame) {
    const w = frame.contentWindow;
    if (!w || !w.Layers) throw new Error('miniPaint هنوز آماده نیست');
    const dims = w.Layers.get_dimensions();
    const ctx = document.createElement('canvas').getContext('2d');
    ctx.canvas.width = dims.width; ctx.canvas.height = dims.height;
    w.Layers.convert_layers_to_canvas(ctx);
    return ctx.canvas.toDataURL('image/png');
  },
};

export const SvgEditBridge = {
  editor: null,

  probe(frame) {
    const w = frame.contentWindow;
    if (!w) return false;
    this.editor = w.svgEditor || w.Editor || (w.editorInstance ?? null);
    const sc = this.editor?.svgCanvas;
    return !!(sc && typeof sc.setSvgString === 'function'
              && typeof sc.getSvgString === 'function');
  },

  setSvg(frame, svg) {
    const sc = this.editor?.svgCanvas;
    if (!sc) throw new Error('API ویرایشگر پیدا نشد — از درون‌ریزی دستی استفاده کنید');
    return sc.setSvgString(svg);
  },

  async getSvg(frame) {
    const sc = this.editor?.svgCanvas;
    if (!sc) throw new Error('API ویرایشگر پیدا نشد — از برون‌بری دستی استفاده کنید');
    const res = await sc.getSvgString();
    return res?.svg || res;
  },
};
