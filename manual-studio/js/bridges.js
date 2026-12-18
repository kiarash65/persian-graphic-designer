// bridges.js — STABLE adapters for the vendored editors (pinned copies).
// miniPaint (MIT, vendored master@2026-12): documented same-origin API is
//   direct access to iframe globals (examples/open-edit-save.html + wiki):
//   contentWindow.Layers.insert / get_dimensions / convert_layers_to_canvas.
//   No postMessage protocol exists upstream.
// SVG-Edit (MIT, vendored 7.5.0 dist): setSvgString/getSvgString on the editor
//   instance; probed once, cached. If upstream moves, status says so honestly.
export const MiniPaintBridge = {
  ready(frame) { return !!frame.contentWindow && !!frame.contentWindow.Layers; },
  async send(frame, dataURL) {
    const w = frame.contentWindow;
    if (!w || !w.Layers) throw new Error('miniPaint not ready yet');
    return new Promise((resolve, reject) => {
      const img = new Image();
      img.onload = async () => {
        try {
          await w.Layers.insert({type: 'image', data: img, width: img.width,
                                 height: img.height, name: 'from-studio'});
          setTimeout(() => resolve(true), 400);
        } catch (e) { reject(e); }
      };
      img.onerror = () => reject(new Error('image load failed'));
      img.src = dataURL;
    });
  },
  async pull(frame) {
    const w = frame.contentWindow;
    if (!w || !w.Layers) throw new Error('miniPaint not ready yet');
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
    if (!this.editor) {
      this.editor = w.svgEditor || w.Editor || null;
      if (this.editor && this.editor.svgCanvas) window.__svgeditContract = 'instance.svgCanvas';
    }
    const sc = this.editor && this.editor.svgCanvas;
    return !!(sc && typeof sc.setSvgString === 'function' && typeof sc.getSvgString === 'function');
  },
  setSvg(frame, svg) {
    const sc = this.editor && this.editor.svgCanvas;
    if (!sc) throw new Error('SVG-Edit API not found — edit manually inside the frame and export via its own File menu');
    return sc.setSvgString(svg);
  },
  async getSvg(frame) {
    const sc = this.editor && this.editor.svgCanvas;
    if (!sc) throw new Error('SVG-Edit API not found — use manual export');
    const res = await sc.getSvgString();
    return (res && res.svg) ? res.svg : res;
  },
};

// focus indicator contract (brief 17): user must see which editor owns keys
export function wireFocusBadge(frameId, badgeId) {
  const frame = document.getElementById(frameId);
  const badge = document.getElementById(badgeId);
  if (!frame || !badge) return;
  window.addEventListener('blur', () => { badge.hidden = true; }, true);
  frame.contentWindow && frame.contentWindow.addEventListener('focus', () => { badge.hidden = false; }, true);
  frame.addEventListener('load', () => {
    try {
      frame.contentWindow.addEventListener('focus', () => { badge.hidden = false; }, true);
      frame.contentWindow.addEventListener('blur', () => { badge.hidden = true; }, true);
    } catch { }
  });
}
