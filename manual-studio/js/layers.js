// layers.js — professional layers panel: drag reorder, inline rename,
// thumbnails, visibility, lock, per-layer opacity.
const $ = id => document.getElementById(id);

function init() {
  window.App.refreshLayers = refresh;   // bound once App exists
  const list = $('layers-list');
  list.addEventListener('dragover', e => {
    e.preventDefault();
    const li = e.target.closest('li');
    list.querySelectorAll('li').forEach(x => x.classList.remove('drag-over'));
    if (li) li.classList.add('drag-over');
  });
  list.addEventListener('drop', e => {
    e.preventDefault();
    const li = e.target.closest('li');
    list.querySelectorAll('li').forEach(x => x.classList.remove('drag-over'));
    if (!li || !dragging) return;
    reorder(dragging, li);
  });
}

let dragging = null;

function reorder(srcObj, targetLi) {
  const canvas = window.App.canvas;
  const objs = canvas.getObjects();
  // display order is reversed (top layer first)
  const targetIdxDisplay = [...list().children].indexOf(targetLi);
  const objsLen = objs.length;
  const targetIdx = objsLen - 1 - targetIdxDisplay;
  const srcIdx = objs.indexOf(srcObj);
  if (targetIdx < 0 || srcIdx < 0) return;
  canvas.remove(srcObj);
  const insertAt = targetIdx > srcIdx ? targetIdx : targetIdx;
  const others = canvas.getObjects();
  others.splice(Math.max(0, insertAt), 0, srcObj);
  // rebuild canvas stack
  for (const o of others) { /* fabric keeps internal order; re-add via moveTo */ }
  canvas.insertAt(srcObj, Math.max(0, insertAt), false);
  canvas.requestRenderAll();
  window.App.scheduleSnapshot();
  refresh();
}

function list() { return $('layers-list'); }

function thumbHTML(o) {
  if (o.type === 'image') {
    const src = (o.getSrc && o.getSrc()) || o.toDataURL();
    return `<span class="thumb"><img src="${src}" alt=""></span>`;
  }
  if (/text/.test(o.type)) {
    const fam = o.direction === 'rtl' ? 'أب' : 'Aa';
    return `<span class="thumb"><span class="gl" style="font-family:'${o.fontFamily || 'sans-serif'}'">${fam}</span></span>`;
  }
  const c = window.App.toHex(o.fill) || '#888';
  return `<span class="thumb"><span class="sw" style="background:${c}"></span></span>`;
}

function refresh() {
  const App = window.App;
  const canvas = App.canvas;
  const listEl = list();
  listEl.innerHTML = '';
  const sel = App.sel();
  canvas.getObjects().slice().reverse().forEach((o, i) => {
    const li = document.createElement('li');
    li.className = o === sel ? 'sel' : '';
    li.draggable = true;
    li.dataset.type = o.type;
    li.innerHTML = `
      ${thumbHTML(o)}
      <span class="lname" title="double-click to rename">${o.friendlyName || o.name || App.typeName(o) + ' ' + (canvas.getObjects().length - i)}</span>
      <button data-act="vis" title="Show/hide">${o.visible ? '👁' : '—'}</button>
      <button data-act="lock" title="Lock/unlock">${o.lockMovementX ? '🔒' : '🔓'}</button>
      <input type="number" data-act="op" value="${Math.round((o.opacity ?? 1) * 100)}"
             title="Layer opacity %" style="width:46px">`;
    li.addEventListener('dragstart', () => { dragging = o; });
    li.addEventListener('dragend', () => { dragging = null; });
    li.addEventListener('click', e => {
      if (e.target.tagName === 'BUTTON' || e.target.tagName === 'INPUT') return;
      canvas.setActiveObject(o);
      canvas.requestRenderAll();
      // update selection highlight WITHOUT rebuilding the list —
      // a rebuild would swallow the second click of a dblclick (rename)
      listEl.querySelectorAll('li').forEach(x => x.classList.remove('sel'));
      li.classList.add('sel');
    });
    li.addEventListener('dblclick', e => {
      if (e.target.tagName !== 'SPAN' || !e.target.classList.contains('lname')) return;
      const span = e.target;
      const inp = document.createElement('input');
      inp.value = span.textContent;
      span.replaceWith(inp);
      inp.focus(); inp.select();
      const commit = () => {
        o.friendlyName = inp.value.trim() || o.friendlyName;
        o.name = o.friendlyName;
        refresh();
        App.scheduleSnapshot();
      };
      inp.addEventListener('blur', commit);
      inp.addEventListener('keydown', ev => { if (ev.key === 'Enter') inp.blur(); });
    });
    const [bVis, bLock] = li.querySelectorAll('button');
    bVis.onclick = () => { o.visible = !o.visible; App.canvas.requestRenderAll(); refresh(); App.scheduleSnapshot(); };
    bLock.onclick = () => {
      const lock = !o.lockMovementX;
      o.set({ lockMovementX: lock, lockMovementY: lock, lockRotation: lock, lockScalingX: lock, lockScalingY: lock });
      refresh(); App.scheduleSnapshot();
    };
    li.querySelector('[data-act="op"]').addEventListener('change', e => {
      o.set('opacity', Math.max(0, Math.min(1, +e.target.value / 100)));
      App.canvas.requestRenderAll(); App.scheduleSnapshot();
    });
    listEl.appendChild(li);
  });
}

export const LayersMod = { init, refresh };
window.LayersMod = LayersMod;
