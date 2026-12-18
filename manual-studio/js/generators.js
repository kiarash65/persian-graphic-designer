// generators.js — client-side port of agent/scripts/patterns/generate_pattern.py
// (same parameter model; SVG is emitted client-side so the preview works fully
// offline). Params are embedded as data-pattern for reproducibility.
const TAU = Math.PI * 2;

export const PATTERN_TYPES = ['topographic', 'mandala', 'rosette', 'spirograph', 'guilloche',
  'blobs', 'waves', 'halftone', 'grid', 'tessellation', 'lattice', 'woven', 'stars',
  'isometric', 'dotted', 'moire', 'girih', 'radial'];

export function generatePattern(p) {
  const S = p.size || 1000;
  const rng = mulberry(p.seed || 1);
  let parts = [];
  switch (p.type) {
    case 'topographic': parts = topo(rng, S, p); break;
    case 'mandala': parts = mandala(rng, S, p); break;
    case 'rosette': parts = rosette(S, p); break;
    case 'spirograph': parts = spiro(rng, S, p); break;
    case 'guilloche': parts = guilloche(S, p); break;
    case 'blobs': parts = blobs(rng, S, p); break;
    case 'waves': parts = waves(S, p); break;
    case 'halftone': parts = halftone(S, p); break;
    case 'grid': parts = grid(S, p); break;
    case 'tessellation': parts = tess(S, p); break;
    case 'lattice': parts = lattice(S, p); break;
    case 'woven': parts = woven(S, p); break;
    case 'stars': parts = stars(rng, S, p); break;
    case 'isometric': parts = isometric(S, p); break;
    case 'dotted': parts = dotted(rng, S, p); break;
    case 'moire': parts = moire(S, p); break;
    case 'girih': parts = girih(S, p); break;
    case 'radial': parts = radial(rng, S, p); break;
  }
  const params = JSON.stringify(p);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${S}" height="${S}" viewBox="0 0 ${S} ${S}" data-pattern='${params}'>` +
    `<g transform="rotate(${p.rotation || 0} ${S / 2} ${S / 2}) scale(${p.scale || 1}) translate(${S * (1 - (p.scale || 1)) / 2} ${S * (1 - (p.scale || 1)) / 2})">` +
    parts.join('') + '</g></svg>';
}

function mulberry(a) {
  return function () {
    a |= 0; a = a + 0x6D2B79F5 | 0;
    let t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
}

const L = (x, y) => `${x.toFixed(1)} ${y.toFixed(1)}`;
const P = pts => 'M ' + pts.map(([x, y]) => L(x, y)).join(' L ') + ' Z';

function topo(rng, S, p) {
  const out = [];
  const rings = Math.round(6 + p.density * 14);
  for (let r = 0; r < rings; r++) {
    const rad = p.spacing * (r + 1);
    const wob = 0.15 + rng() * 0.35;
    const mult = 2 + Math.floor(rng() * 4);
    const pts = [];
    const n = 44 + r * 3;
    for (let i = 0; i <= n; i++) {
      const a = TAU * i / n;
      const rr = rad * (1 + wob * Math.sin(a * mult + r)) + (rng() - 0.5) * rad * 0.12;
      pts.push([S / 2 + rr * Math.cos(a), S / 2 + rr * Math.sin(a)]);
    }
    out.push(`<path d="${P(pts)}" fill="none" stroke="${p.color}" stroke-width="${p.stroke_width}" opacity="${(p.opacity * 0.9).toFixed(2)}"/>`);
  }
  return out;
}

function mandala(rng, S, p) {
  const out = [];
  const petals = Math.round(8 + p.density * 24);
  const layers = Math.max(2, p.complexity);
  out.push(`<circle cx="${S / 2}" cy="${S / 2}" r="${S * 0.44}" fill="none" stroke="${p.color}" stroke-width="${p.stroke_width}"/>`);
  for (let l = 0; l < layers; l++) {
    const r = S * 0.42 * (l + 1) / layers;
    for (let i = 0; i < petals; i++) {
      const a = TAU * i / petals + l * Math.PI / petals;
      const c = (i + l) % 2 ? p.accent : p.color;
      out.push(`<circle cx="${(S / 2 + r * Math.cos(a)).toFixed(1)}" cy="${(S / 2 + r * Math.sin(a)).toFixed(1)}" r="${Math.max(3, S * 0.02 * (1 - 0.6 * l / layers)).toFixed(1)}" fill="${c}" opacity="${p.opacity}"/>`);
    }
  }
  return out;
}

function rosette(S, p) {
  const out = [];
  for (const lr of [0.44, 0.33, 0.22]) {
    const pts = [];
    for (let i = 0; i < 16; i++) {
      const a = TAU * i / 16;
      const rr = S * lr * (i % 2 === 0 ? 1 : 0.82);
      pts.push([S / 2 + rr * Math.cos(a), S / 2 + rr * Math.sin(a)]);
    }
    out.push(`<path d="${P(pts)}" fill="none" stroke="${p.color}" stroke-width="${p.stroke_width}" opacity="${p.opacity}"/>`);
  }
  out.push(`<circle cx="${S / 2}" cy="${S / 2}" r="${S * 0.09}" fill="${p.color}"/>`);
  return out;
}

function spiro(rng, S, p) {
  const out = [];
  const R = S * 0.4;
  for (let k = 0; k < Math.round(3 + p.density * 6); k++) {
    const r = R * (0.3 + rng() * 0.45);
    const d0 = rng() * r;
    const pts = [];
    for (let i = 0; i <= 320; i++) {
      const t = TAU * i / 320 * (1 + p.complexity);
      pts.push([S / 2 + (R - r) * Math.cos(t) + d0 * Math.cos((R - r) / r * t),
                S / 2 + (R - r) * Math.sin(t) - d0 * Math.sin((R - r) / r * t)]);
    }
    const c = k % 3 === 2 ? p.accent : p.color;
    out.push(`<path d="M ${pts.map(q => L(q[0], q[1])).join(' L ')} Z" fill="none" stroke="${c}" stroke-width="${p.stroke_width}" opacity="${(p.opacity * 0.85).toFixed(2)}"/>`);
  }
  return out;
}

function guilloche(S, p) {
  const out = [];
  for (let k = 0; k < 2; k++) {
    const pts = [];
    for (let i = 0; i <= 600; i++) {
      const t = TAU * i / 600;
      const a = S * 0.42, b = a * (0.4 + 0.25 * k);
      pts.push([S / 2 + a * Math.cos(t) + b * Math.cos(9 * t + k),
                S / 2 + a * Math.sin(t) + b * Math.sin(9 * t + k)]);
    }
    out.push(`<path d="M ${pts.map(q => L(q[0], q[1])).join(' L ')}" fill="none" stroke="${k ? p.accent : p.color}" stroke-width="${p.stroke_width}" opacity="${p.opacity}"/>`);
  }
  return out;
}

function blobs(rng, S, p) {
  const out = [];
  for (let k = 0; k < Math.round(3 + p.density * 8); k++) {
    const cx = S * (0.2 + rng() * 0.6), cy = S * (0.2 + rng() * 0.6);
    const r = S * (0.05 + rng() * 0.11);
    const n = 14, pts = [];
    for (let i = 0; i < n; i++) {
      const a = TAU * i / n;
      const rr = r * (0.75 + rng() * 0.5);
      pts.push([cx + rr * Math.cos(a), cy + rr * Math.sin(a)]);
    }
    let d = 'M ';
    for (let i = 0; i < n; i++) {
      const nx = pts[(i + 1) % n];
      d += `${L(pts[i][0], pts[i][1])} Q ${L((nx[0] + pts[i][0]) / 2, (nx[1] + pts[i][1]) / 2)} `;
    }
    d += ' Z';
    const c = k % 3 === 1 ? p.accent : p.color;
    out.push(`<path d="${d}" fill="${p.fill !== 'none' ? p.fill : c}" opacity="${(p.opacity * 0.7).toFixed(2)}"/>`);
  }
  return out;
}

function waves(S, p) {
  const out = [];
  const rows = Math.round(6 + p.density * 14);
  for (let r = 0; r < rows; r++) {
    const y0 = S * (r + 0.5) / rows;
    const pts = [];
    for (let x = 0; x <= S + 20; x += 20) {
      pts.push([x, y0 + p.spacing * 0.5 * Math.sin(x / p.spacing + r)]);
    }
    const c = r % 4 === 2 ? p.accent : p.color;
    out.push(`<path d="M ${pts.map(q => L(q[0], q[1])).join(' L ')}" fill="none" stroke="${c}" stroke-width="${p.stroke_width}" opacity="${p.opacity}"/>`);
  }
  return out;
}

function halftone(S, p) {
  const out = [];
  const n = Math.round(14 + p.density * 22);
  for (let r = 0; r < n; r++) {
    for (let c = 0; c < n; c++) {
      const x = S * (c + 0.5) / n, y = S * (r + 0.5) / n;
      const rad = Math.max(0.8, S * 0.012 * (n - r) * (1 + 0.3 * Math.sin(c)));
      out.push(`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${rad.toFixed(1)}" fill="${p.color}" opacity="${p.opacity}"/>`);
    }
  }
  return out;
}

function grid(S, p) {
  const out = [];
  for (let x = 0; x <= S; x += p.spacing) {
    out.push(`<line x1="${x}" y1="0" x2="${x}" y2="${S}" stroke="${p.color}" stroke-width="${p.stroke_width}" opacity="${p.opacity}"/>`);
    out.push(`<line x1="0" y1="${x}" x2="${S}" y2="${x}" stroke="${p.color}" stroke-width="${p.stroke_width}" opacity="${p.opacity}"/>`);
  }
  return out;
}

function tess(S, p) {
  const out = [];
  const r = p.spacing / 2, dx = r * Math.sqrt(3);
  let row = 0;
  for (let y = 0; y < S + r; y += r * 1.5, row++) {
    for (let x = row % 2 ? dx / 2 : 0; x < S + r; x += dx) {
      const pts = [];
      for (let i = 0; i < 6; i++) {
        pts.push([x + r * Math.cos(TAU * i / 6), y + r * Math.sin(TAU * i / 6)]);
      }
      const c = (row + Math.round(x / Math.max(1, dx))) % 5 === 0 ? p.accent : p.color;
      out.push(`<path d="${P(pts)}" fill="none" stroke="${c}" stroke-width="${p.stroke_width}" opacity="${p.opacity}"/>`);
    }
  }
  return out;
}

function lattice(S, p) {
  const out = [];
  for (let x = 0; x <= S; x += p.spacing) {
    out.push(`<line x1="${x}" y1="0" x2="0" y2="${x}" stroke="${p.color}" stroke-width="${p.stroke_width}" opacity="${p.opacity}"/>`);
    out.push(`<line x1="${S - x}" y1="0" x2="${S}" y2="${x}" stroke="${p.color}" stroke-width="${p.stroke_width}" opacity="${p.opacity}"/>`);
  }
  return out;
}

function woven(S, p) {
  const out = [];
  let i = 0;
  for (let y = 0; y < S; y += p.spacing, i++) {
    out.push(`<line x1="0" y1="${y}" x2="${S}" y2="${y}" stroke="${i % 2 ? p.accent : p.color}" stroke-width="${(p.spacing * 0.42).toFixed(0)}" opacity="${(p.opacity * 0.25).toFixed(2)}"/>`);
  }
  i = 0;
  for (let x = 0; x < S; x += p.spacing, i++) {
    out.push(`<line x1="${x}" y1="0" x2="${x}" y2="${S}" stroke="${i % 2 ? p.color : p.accent}" stroke-width="${(p.spacing * 0.42).toFixed(0)}" opacity="${(p.opacity * 0.25).toFixed(2)}"/>`);
  }
  return out;
}

function isometric(S, p) {
  const out = [];
  const dy = p.spacing * 0.58, dx = p.spacing;
  for (let y = -S; y < S * 2; y += dy) {
    for (let x = -dx; x < S * 2; x += dx * 2) {
      const up = ((Math.round(y / dy) + Math.round(x / (dx * 2))) % 2) === 0;
      const cx = x + (Math.round(y / dy) % 2 ? dx : 0);
      const pts = [[cx, y], [cx + dx, y + (up ? -dy : dy)], [cx + 2 * dx, y]];
      out.push('<path d="M ' + pts.map(q => L(q[0], q[1])).join(' L ') +
        '" fill="none" stroke="' + ((Math.round(y / dy) + Math.round(x / (dx * 2))) % 5 === 0 ? p.accent : p.color) +
        '" stroke-width="' + p.stroke_width + '" opacity="' + p.opacity + '"/>');
    }
  }
  return out;
}

function dotted(rng, S, p) {
  const out = [];
  const n = Math.round(16 + p.density * 40);
  for (let r = 0; r < n; r++) {
    for (let c = 0; c < n; c++) {
      const x = S * (c + 0.5) / n, y = S * (r + 0.5) / n;
      const size = 0.4 + rng() * 1.6;
      out.push('<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' +
        (S / n * 0.32 * size).toFixed(1) + '" fill="' + (rng() < 0.12 ? p.accent : p.color) +
        '" opacity="' + (p.opacity * (0.5 + rng() * 0.5)).toFixed(2) + '"/>');
    }
  }
  return out;
}

function moire(S, p) {
  const out = [];
  const rings = Math.round(24 + p.density * 40);
  for (let i = 0; i < rings; i++) {
    out.push('<circle cx="' + (S * 0.38).toFixed(0) + '" cy="' + (S * 0.42).toFixed(0) + '" r="' +
      (i * p.spacing * 0.24).toFixed(1) + '" fill="none" stroke="' + p.color +
      '" stroke-width="' + p.stroke_width + '" opacity="' + (p.opacity * 0.7).toFixed(2) + '"/>');
    out.push('<circle cx="' + (S * 0.62).toFixed(0) + '" cy="' + (S * 0.58).toFixed(0) + '" r="' +
      (i * p.spacing * 0.24).toFixed(1) + '" fill="none" stroke="' + p.accent +
      '" stroke-width="' + p.stroke_width + '" opacity="' + (p.opacity * 0.7).toFixed(2) + '"/>');
  }
  return out;
}

// Girih-INSPIRED algorithmic geometry (ten-fold star & bowtie scaffold) —
// generated pattern, NOT historically verified artwork.
function girih(S, p) {
  const out = [];
  const cx = S / 2, cy = S / 2, R = S * 0.42;
  const n = Math.max(5, Math.min(16, p.complexity));
  for (let k = 0; k < 3; k++) {
    const rr = R * (1 - k * 0.26);
    const pts = [];
    for (let i = 0; i < n * 2; i++) {
      const a = Math.PI * 2 * i / (n * 2);
      const r2 = i % 2 === 0 ? rr : rr * 0.42;
      pts.push([cx + r2 * Math.cos(a), cy + r2 * Math.sin(a)]);
    }
    out.push('<path d="' + P(pts) + '" fill="none" stroke="' + (k % 2 ? p.accent : p.color) +
      '" stroke-width="' + p.stroke_width + '" opacity="' + p.opacity + '"/>');
  }
  for (let i = 0; i < n; i++) {
    const a = Math.PI * 2 * i / n;
    const bow = [];
    for (let j = 0; j < 4; j++) {
      const aa = a + (j % 2 ? 0.45 : -0.45);
      const rr = (j < 2 ? R * 0.22 : R * 0.62);
      bow.push([cx + rr * Math.cos(a + (j < 2 ? 0 : 0.31) * (j % 2 ? 1 : -1) + (j % 2 ? 0.16 : -0.16)),
                cy + rr * Math.sin(a + (j < 2 ? 0 : 0.31) * (j % 2 ? 1 : -1) + (j % 2 ? 0.16 : -0.16))]);
    }
    out.push('<path d="M ' + bow.map(q => L(q[0], q[1])).join(' L ') + ' Z" fill="none" stroke="' +
      p.accent + '" stroke-width="' + p.stroke_width + '" opacity="' + (p.opacity * 0.9).toFixed(2) + '"/>');
  }
  out.push('<circle cx="' + cx + '" cy="' + cy + '" r="' + S * 0.045 + '" fill="' + p.color + '"/>');
  return out;
}

function radial(rng, S, p) {
  const out = [];
  const spokes = Math.round(12 + p.density * 48);
  for (let i = 0; i < spokes; i++) {
    const a = Math.PI * 2 * i / spokes;
    const wob = 1 + 0.2 * Math.sin(a * 3 + p.seed);
    out.push('<line x1="' + (S / 2).toFixed(0) + '" y1="' + (S / 2).toFixed(0) +
      '" x2="' + (S / 2 + S * 0.46 * wob * Math.cos(a)).toFixed(1) +
      '" y2="' + (S / 2 + S * 0.46 * wob * Math.sin(a)).toFixed(1) +
      '" stroke="' + (i % 6 === 0 ? p.accent : p.color) +
      '" stroke-width="' + p.stroke_width + '" opacity="' + p.opacity + '"/>');
    out.push('<circle cx="' + (S / 2 + S * 0.3 * wob * Math.cos(a)).toFixed(1) +
      '" cy="' + (S / 2 + S * 0.3 * wob * Math.sin(a)).toFixed(1) + '" r="' +
      Math.max(1.5, S * 0.008 * wob).toFixed(1) + '" fill="' + p.color + '"/>');
  }
  out.push('<circle cx="' + S / 2 + '" cy="' + S / 2 + '" r="' + S * 0.08 + '" fill="none" stroke="' + p.accent + '" stroke-width="' + p.stroke_width * 2 + '"/>');
  return out;
}

function stars(rng, S, p) {
  const out = [];
  for (let k = 0; k < Math.round(10 + p.density * 50); k++) {
    const cx = rng() * S, cy = rng() * S, r = S * (0.01 + rng() * 0.04);
    const pts = [];
    for (let i = 0; i < 10; i++) {
      const a = Math.PI * i / 5 - Math.PI / 2;
      const rr = i % 2 === 0 ? r : r * 0.42;
      pts.push([cx + rr * Math.cos(a), cy + rr * Math.sin(a)]);
    }
    const c = k % 4 === 1 ? p.accent : p.color;
    out.push(`<path d="${P(pts)}" fill="${p.fill !== 'none' ? p.fill : c}" opacity="${p.opacity}"/>`);
  }
  return out;
}
