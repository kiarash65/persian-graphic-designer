// assets.js — searchable asset library (fa/en) from resources/metadata/assets.json.
// Insertion loads the SVG file and places it as an editable fabric group.
export const Assets = {
  db: [],
  cat: 'all',

  async load() {
    const res = await fetch('/resources/metadata/assets.json');
    this.db = (await res.json()).assets;
  },

  categories() {
    return [...new Set(this.db.map(a => a.category))];
  },

  search(q, cat) {
    q = (q || '').trim().toLowerCase();
    return this.db.filter(a => {
      if (cat && cat !== 'all' && a.category !== cat) return false;
      if (!q) return true;
      const hay = `${a.name_en} ${a.name_fa} ${a.tags.join(' ')} ${a.id}`.toLowerCase();
      return hay.includes(q);
    });
  },

  renderGrid(grid, items) {
    grid.innerHTML = '';
    for (const a of items.slice(0, 240)) {
      const card = document.createElement('div');
      card.className = 'asset';
      card.title = `${a.name_en} / ${a.name_fa} — ${a.license} — ${a.attribution}`;
      card.innerHTML = `<img loading="lazy" src="/resources/assets/${a.file}" alt="">
        <div class="nm">${a.name_fa || a.name_en}</div>
        <div class="lic">${a.license.split(' ')[0]}</div>`;
      card.onclick = () => (window.__studio?.insertAsset
        ? window.__studio.insertAsset(a)
        : document.dispatchEvent(new CustomEvent('asset-picked', {detail: a})));
      grid.appendChild(card);
    }
    if (!items.length) grid.innerHTML = '<p class="hint">چیزی پیدا نشد.</p>';
  },

  async insert(canvas, asset, docW) {
    const res = await fetch(`/resources/assets/${asset.file}`);
    const svg = await res.text();
    return new Promise((resolve, reject) => {
      window.fabric.loadSVGFromString(svg, (objects, options) => {
        try {
        if (!objects || !objects.length) {
          // defs-only pattern SVGs (e.g. PatternFills) have no drawable objects:
          // insert as an image and say so honestly (see docs/LIMITATIONS.md)
          window.fabric.Image.fromURL(
            'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(svg))),
            img => {
              img.scaleToWidth(docW * 0.4);
              img.set({left: docW / 2 - img.getScaledWidth() / 2, top: docW * 0.25});
              canvas.add(img);
              canvas.setActiveObject(img);
              canvas.requestRenderAll();
              resolve(img);
            }, {crossOrigin: 'anonymous'});
          return;
        }
        const group = window.fabric.util.groupSVGElements(objects, options);
        const maxW = docW * 0.4;
        if (group.width > maxW) {
          group.scaleToWidth(maxW);
        }
        group.set({left: docW / 2 - group.getScaledWidth() / 2, top: docW * 0.25});
        canvas.add(group);
        canvas.setActiveObject(group);
        canvas.requestRenderAll();
        resolve(group);
        } catch (e) { console.error('ASSET INSERT FAIL:', e); reject(e); }
      }, null, {crossOrigin: 'anonymous'});
    });
  },
};
