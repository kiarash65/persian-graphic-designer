// fonts.js — نسخه ۲: بارگذاری کاتالوگ مشترک (resources/metadata/fonts.json)
// در استودیو: @font-face، پرکردن select خانواده، و مدیر فونت با چیپ دسته،
// جست‌وجو، پیش‌نمایش درشت و دکمه «اعمال روی انتخاب». آفلاین، بدون AI.
export const Fonts = {
  families: [],
  byName: new Map(),
  _renderCap: 60,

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
    const catFa = { sans: 'بی‌تزئین (sans)', serif: 'سریف', display: 'نمایشی',
      calligraphic: 'خوشنویسی', handwritten: 'دست‌نویس', pixel: 'پیکسلی',
      monospace: 'هم‌عرض', latin: 'لاتین' };
    select.innerHTML = '';
    for (const cat of ['sans', 'serif', 'display', 'calligraphic', 'handwritten',
                       'pixel', 'monospace', 'latin']) {
      if (!groups[cat]) continue;
      const og = document.createElement('optgroup');
      og.label = `${catFa[cat] || cat} (${groups[cat].length})`;
      for (const fam of groups[cat]) {
        const o = document.createElement('option');
        o.value = fam.name;
        o.textContent = `${fam.fa || fam.name} — ${fam.name}`;
        og.appendChild(o);
      }
      select.appendChild(og);
    }
  },

  /* مدیر فونت نسخه ۲ */
  buildCats(container, onpick) {
    const catFa = { all: 'همه', fa: 'فارسی', latin: 'لاتین', sans: 'بی‌تزئین',
      serif: 'سریف', display: 'نمایشی', calligraphic: 'خوشنویسی',
      handwritten: 'دست‌نویس', pixel: 'پیکسلی', monospace: 'هم‌عرض' };
    const cats = ['all', 'fa', 'display', 'calligraphic', 'sans', 'serif',
                  'handwritten', 'pixel', 'monospace', 'latin'];
    container.innerHTML = '';
    for (const c of cats) {
      const n = c === 'all' ? this.families.length
        : c === 'fa' ? this.families.filter(f => f.persian).length
        : c === 'latin' ? this.families.filter(f => f.latin).length
        : this.families.filter(f => f.category === c).length;
      if (!n) continue;
      const b = document.createElement('button');
      b.textContent = `${catFa[c] || c} (${n})`;
      b.dataset.cat = c;
      b.onclick = () => {
        container.querySelectorAll('button').forEach(x => x.classList.remove('on'));
        b.classList.add('on');
        onpick();
      };
      if (c === 'all') b.classList.add('on');
      container.appendChild(b);
    }
  },

  activeCat(container) {
    const on = container.querySelector('button.on');
    return on ? on.dataset.cat : 'all';
  },

  renderList(container, query = '', cat = 'all', cap = this._renderCap) {
    container.innerHTML = '';
    const q = (query || '').trim().toLowerCase();
    let shown = 0, total = 0;
    for (const fam of this.families) {
      if (cat === 'fa' && !fam.persian) continue;
      if (cat === 'latin' && !fam.latin) continue;
      if (cat !== 'all' && cat !== 'fa' && cat !== 'latin' && fam.category !== cat) continue;
      const hay = `${fam.name} ${fam.fa || ''} ${fam.category}`.toLowerCase();
      if (q && !hay.includes(q)) continue;
      total++;
      if (shown >= cap) continue;
      shown++;
      const row = document.createElement('div');
      row.className = 'font-row';
      const badge = fam.persian ? '<span class="badge-fa">فارسی ✓</span>'
        : fam.latin ? '<span class="badge-en">لاتین — برای متن فارسی استفاده نشود</span>'
        : '<span class="badge-no">فارسی ⚠</span>';
      row.innerHTML =
        `<div class="fam" style="font-family:'${fam.name}'">` +
        `آینده را کسانی می‌سازند که متفاوت فکر می‌کنند — AaGg19</div>` +
        `<div class="meta"><b>${fam.fa || ''} ${fam.name}</b> ${badge}` +
        `<span>${fam.category}</span><span>${fam.files.length} فایل</span>` +
        `<span>${fam.license || ''}</span>` +
        `<span class="fam-btns">` +
        `<button class="apply" data-fam="${fam.name}" title="روی متن انتخاب‌شده اعمال می‌شود">اعمال روی انتخاب</button>` +
        `<button class="mkdef" data-fam="${fam.name}" title="فونت پیش‌فرض متن‌های بعدی">پیش‌فرض بعدی</button>` +
        `</span></div>`;
      row.querySelector('button.apply').onclick = e => {
        e.stopPropagation();
        document.dispatchEvent(new CustomEvent('font-apply', { detail: fam.name }));
      };
      row.querySelector('button.mkdef').onclick = e => {
        e.stopPropagation();
        document.dispatchEvent(new CustomEvent('font-default', { detail: fam.name }));
      };
      row.onclick = () => document.dispatchEvent(new CustomEvent('font-picked', { detail: fam.name }));
      container.appendChild(row);
    }
    if (total > shown) {
      const more = document.createElement('button');
      more.className = 'font-more';
      more.textContent = `نمایش ${Math.min(cap * 2, total)} از ${total}…`;
      more.onclick = () => this.renderList(container, query, cat, cap * 2);
      container.appendChild(more);
    }
    if (!total) container.innerHTML = '<p class="hint">چیزی یافت نشد — جست‌وجو را ساده‌تر کنید.</p>';
  },
};
