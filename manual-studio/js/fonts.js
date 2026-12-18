// fonts.js — load the shared catalog (resources/metadata/fonts.json) into the
// Studio: inject @font-face, populate the family select, preview list.
export const Fonts = {
  families: [],
  byName: new Map(),

  async load() {
    const res = await fetch('/resources/metadata/fonts.json');
    const data = await res.json();
    this.families = data.families;
    const style = document.createElement('style');
    let css = '';
    for (const fam of this.families) {
      for (const f of fam.files) {
        css += `@font-face{font-family:"${fam.name}";src:url("${f.url}")` +
          `format(${f.file.endsWith('.otf') ? 'opentype' : 'truetype'});` +
          `font-weight:${f.weight};font-style:${f.italic ? 'italic' : 'normal'};font-display:swap;}`;
      }
      this.byName.set(fam.name, fam);
    }
    style.textContent = css;
    document.head.appendChild(style);
    await document.fonts.ready;
  },

  fillSelect(select) {
    const groups = {};
    for (const fam of this.families) {
      (groups[fam.category] ||= []).push(fam);
    }
    select.innerHTML = '';
    for (const cat of ['sans', 'serif', 'display', 'calligraphic', 'handwritten',
                       'pixel', 'monospace', 'latin']) {
      if (!groups[cat]) continue;
      const og = document.createElement('optgroup');
      og.label = cat;
      for (const fam of groups[cat]) {
        const o = document.createElement('option');
        o.value = fam.name;
        o.textContent = `${fam.fa || fam.name} — ${fam.name}`;
        og.appendChild(o);
      }
      select.appendChild(og);
    }
  },

  renderList(container, query = '') {
    container.innerHTML = '';
    const q = query.trim().toLowerCase();
    for (const fam of this.families) {
      const hay = `${fam.name} ${fam.fa} ${fam.category}`.toLowerCase();
      if (q && !hay.includes(q)) continue;
      const row = document.createElement('div');
      row.className = 'font-row';
      const badge = fam.persian ? '<span class="badge-fa">فارسی ✓</span>'
        : fam.latin ? '<span class="badge-en">لاتین — برای متن فارسی استفاده نشود</span>'
        : '<span class="badge-no">فارسی ⚠</span>';
      row.innerHTML = `<div class="fam" style="font-family:'${fam.name}'">` +
        `آینده را کسانی می‌سازند که متفاوت فکر می‌کنند — AaGg19</div>` +
        `<div class="meta"><b>${fam.fa || ''} ${fam.name}</b> ${badge}` +
        `<span>${fam.category}</span><span>${fam.files.length} فایل</span>` +
        `<span>${fam.license || ''}</span></div>`;
      row.onclick = () => document.dispatchEvent(new CustomEvent('font-picked', {detail: fam.name}));
      container.appendChild(row);
    }
  },
};
