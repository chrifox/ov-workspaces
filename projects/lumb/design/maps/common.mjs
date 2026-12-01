export const VERSION = "world_map_v1";
export const PLAN_RIGHT = 1060;
export const COLUMN_X = 1072;

export const smooth = (pts, closed = false) => {
  const n = pts.length;
  const at = (i) => (closed ? pts[(i + n) % n] : pts[Math.max(0, Math.min(n - 1, i))]);
  const segs = closed ? n : n - 1;
  let d = `M${pts[0][0].toFixed(1)},${pts[0][1].toFixed(1)}`;
  for (let i = 0; i < segs; i++) {
    const [p0, p1, p2, p3] = [at(i - 1), at(i), at(i + 1), at(i + 2)];
    const c1 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6];
    const c2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
    d += ` C${c1[0].toFixed(1)},${c1[1].toFixed(1)} ${c2[0].toFixed(1)},${c2[1].toFixed(1)} ${p2[0].toFixed(1)},${p2[1].toFixed(1)}`;
  }
  return closed ? d + " Z" : d;
};

const seeded = (seed) => () => ((seed = (seed * 16807) % 2147483647) / 2147483647);

export const blob = (cx, cy, rx, ry, rot, seed, n = 16, jit = 0.14) => {
  const r = seeded(seed);
  const a = (rot * Math.PI) / 180;
  const pts = [];
  for (let i = 0; i < n; i++) {
    const t = (i / n) * Math.PI * 2;
    const k = 1 + (r() - 0.5) * 2 * jit;
    const x = Math.cos(t) * rx * k;
    const y = Math.sin(t) * ry * k;
    pts.push([cx + x * Math.cos(a) - y * Math.sin(a), cy + x * Math.sin(a) + y * Math.cos(a)]);
  }
  return smooth(pts, true);
};

export const length = (pts) => pts.slice(1).reduce((s, p, i) => s + Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1]), 0);

export const BASE_CSS = `
.bg{fill:#17191c}
.terr{fill:none;stroke-width:1.6;stroke-dasharray:2 7;stroke-opacity:.55}
.under{fill:none;stroke:#6fb1e8;stroke-width:2.5;stroke-dasharray:12 7;stroke-opacity:.9}
.river{fill:none;stroke:#2f6aa0;stroke-width:11;stroke-linecap:round}
.bank{fill:none;stroke:#86a58f;stroke-width:18;stroke-linecap:round;opacity:.5}
.stream{fill:none;stroke:#4a8fd0;stroke-width:4;stroke-linecap:round}
.wear{fill:none;stroke:#6f7a55;stroke-width:15;stroke-linecap:round;stroke-linejoin:round;opacity:.55}
.cliffh{fill:none;stroke:#d9cdb4;stroke-width:13;stroke-dasharray:1.5 5}
.cliffl{fill:none;stroke:#d9cdb4;stroke-width:2}
.cont{fill:none;stroke:#fff;stroke-opacity:.12;stroke-width:1.4}
.grid{fill:none;stroke:#fff;stroke-opacity:.07;stroke-width:1}
.bld{fill:#6a5642;stroke:#111;stroke-width:1.5}
.lb{font-size:12px;fill:#fff;paint-order:stroke;stroke:#111;stroke-width:3.2px}
.sl{font-size:11.5px;fill:#cfc2f5;paint-order:stroke;stroke:#111;stroke-width:3px;font-style:italic}
.sm{font-size:12px;fill:#aab}
.lg{font-size:13px;fill:#eee}
.ax{stroke:#555;stroke-width:1}
.prof{fill:none;stroke:#f1e8d0;stroke-width:3;stroke-linejoin:round}
.main{fill:none;stroke:#f1e8d0;stroke-width:4;stroke-linecap:round;stroke-linejoin:round}
.mainu{fill:none;stroke:#a9c4dc;stroke-width:4;stroke-linecap:round;stroke-linejoin:round}
.alt{fill:none;stroke:#f1e8d0;stroke-width:2.5;stroke-dasharray:2 7;stroke-linecap:round}
.short{fill:none;stroke:#4fc3f7;stroke-width:3;stroke-dasharray:10 5;stroke-linecap:round}
.sight{fill:none;stroke:#c3b1f0;stroke-width:2;stroke-dasharray:4 5;marker-end:url(#sa)}
.shrine{fill:#f2b84b;stroke:#111;stroke-width:1.6}
.sn{font-size:9px;font-weight:bold;fill:#111;text-anchor:middle}
.look{fill:#b39ddb;stroke:#111;stroke-width:1.5}
.boss{fill:#d32f2f;stroke:#111;stroke-width:1.5}
.npc{fill:#81c784;stroke:#111;stroke-width:1.5}
.lm{fill:#f1e8d0;stroke:#111;stroke-width:1.5}
`;

export const DEFS = `
<filter id="rough" x="-8%" y="-8%" width="116%" height="116%"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="3" seed="11"/><feDisplacementMap in="SourceGraphic" scale="16"/><feGaussianBlur stdDeviation="4"/></filter>
<filter id="wob" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
<pattern id="trees" width="15" height="15" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="3.4" fill="#223426"/><circle cx="11" cy="8" r="3.8" fill="#2b402f"/><circle cx="5" cy="12" r="2.8" fill="#1d2c20"/><circle cx="13" cy="1" r="2" fill="#26392a"/></pattern>
<pattern id="rock" width="12" height="12" patternUnits="userSpaceOnUse"><path d="M0,3 L5,1 L9,4 M3,9 L8,7 L12,10" stroke="#ffffff22" stroke-width="1" fill="none"/></pattern>
<pattern id="ter" width="10" height="14" patternUnits="userSpaceOnUse"><path d="M0,13 H10" stroke="#00000040" stroke-width="2"/></pattern>
<radialGradient id="shaft"><stop offset="0" stop-color="#fff3b0" stop-opacity=".95"/><stop offset="1" stop-color="#fff3b0" stop-opacity="0"/></radialGradient>
<marker id="sa" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 Z" fill="#c3b1f0"/></marker>
<marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#f1e8d0"/></marker>`;

export const svgDoc = ({ title, w, h, defs = "", css = "", body }) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" font-family="sans-serif">
<title>${title}</title>
<defs>${DEFS}
${defs}
<style>${BASE_CSS}${css}</style>
</defs>
<rect class="bg" width="${w}" height="${h}"/>
${body}
</svg>
`;

export const titleBlock = (name, lines) => `<g transform="translate(${COLUMN_X},30)">
<text font-size="22" font-weight="bold" fill="#eee">${name}</text>
<text class="sm" y="20">Lumb game 1, ${VERSION}. Plan view, balanced state.</text>
${lines.map((l, i) => `<text class="sm" y="${36 + i * 16}">${l}</text>`).join("\n")}
</g>`;

export const legend = () => `<g transform="translate(${COLUMN_X},140)">
<rect x="-12" y="-22" width="330" height="300" rx="6" fill="#0d0e10" fill-opacity=".75"/>
<text class="lg" font-weight="bold">Key</text>
<path class="main" d="M0,24 L50,24"/><text class="lg" x="62" y="29">Main path (surface)</text>
<path class="mainu" d="M0,50 L50,50"/><text class="lg" x="62" y="55">Main path (underground)</text>
<path class="alt" d="M0,76 L50,76"/><text class="lg" x="62" y="81">Optional branch or loop</text>
<path class="short" d="M0,102 L50,102"/><text class="lg" x="62" y="107">Shortcut (inside one chapter)</text>
<path class="sight" d="M0,128 L50,128"/><text class="lg" x="62" y="133">Sightline (points at what is seen)</text>
<circle class="shrine" cx="10" cy="154" r="7"/><text class="sn" x="10" y="157">3</text><text class="lg" x="62" y="159">Waymark shrine (number = order in chapter)</text>
<circle class="look" cx="10" cy="180" r="8"/><text class="lg" x="62" y="185">Lookout</text>
<circle class="boss" cx="10" cy="206" r="8"/><text class="lg" x="62" y="211">Boss or choice point</text>
<circle class="npc" cx="10" cy="232" r="8"/><text class="lg" x="62" y="237">Person</text>
<circle class="lm" cx="10" cy="258" r="5"/><text class="lg" x="62" y="263">Landmark seen from elsewhere</text>
</g>`;

export const scaleBar = ({ y, metresPerBar, pxPerBar, note }) => `<g transform="translate(40,${y})">
<rect x="-10" y="-22" width="${pxPerBar * 2 + 240}" height="48" rx="5" fill="#0d0e10" fill-opacity=".75"/>
<rect x="0" y="0" width="${pxPerBar}" height="6" fill="#f1e8d0"/><rect x="${pxPerBar}" y="0" width="${pxPerBar}" height="6" fill="#17191c" stroke="#f1e8d0"/>
<g class="lg"><text x="0" y="-6" text-anchor="middle">0</text><text x="${pxPerBar}" y="-6" text-anchor="middle">${metresPerBar} m</text><text x="${pxPerBar * 2}" y="-6" text-anchor="middle">${metresPerBar * 2} m</text></g>
<text class="sm" x="${pxPerBar * 2 + 16}" y="6">${note}</text>
<text class="sm" x="0" y="21">grid squares are ${metresPerBar} m</text>
</g>`;

export const pillSize = (text, size = 19) => [text.length * size * 0.55 + 18, size + 10];

export const pill = (x, y, text, size = 19) => {
  const [w, h] = pillSize(text, size);
  return `<g><rect x="${(x - w / 2).toFixed(0)}" y="${(y - h / 2).toFixed(0)}" width="${w.toFixed(0)}" height="${h}" rx="5" fill="#0d0e10" fill-opacity=".85" stroke="#f1e8d0" stroke-opacity=".5"/><text x="${x}" y="${y + size * 0.35}" font-size="${size}" font-weight="bold" fill="#fff" text-anchor="middle">${text}</text></g>`;
};

export const markerGroups = ({ shrines = [], lookouts = [], bosses = [], people = [], landmarks = [] }) => `
${bosses.map((b) => `<circle class="boss" cx="${b[0]}" cy="${b[1]}" r="9"/>`).join("")}
${people.map((b) => `<circle class="npc" cx="${b[0]}" cy="${b[1]}" r="8"/>`).join("")}
${landmarks.map((b) => `<circle class="lm" cx="${b[0]}" cy="${b[1]}" r="5"/>`).join("")}
${lookouts.map((b) => `<circle class="look" cx="${b[0]}" cy="${b[1]}" r="8"/>`).join("")}
${shrines.map((ch) => ch.map((p, i) => `<circle class="shrine" cx="${p[0]}" cy="${p[1]}" r="7"/><text class="sn" x="${p[0]}" y="${p[1] + 3}">${i + 1}</text>`).join("")).join("\n")}`;

export const makeLayout = (bounds) => {
  const boxes = [];
  const add = (b, tag = "") => boxes.push({ b, tag });
  const circle = (p, r, tag) => add([p[0] - r, p[1] - r, p[0] + r, p[1] + r], tag);
  const line = (pts, tag, half = 4, step = 5) => {
    for (let i = 1; i < pts.length; i++) {
      const [a, b] = [pts[i - 1], pts[i]];
      const n = Math.max(1, Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / step));
      for (let k = 0; k <= n; k++) {
        const x = a[0] + ((b[0] - a[0]) * k) / n;
        const y = a[1] + ((b[1] - a[1]) * k) / n;
        add([x - half, y - half, x + half, y + half], tag);
      }
    }
  };
  const hit = (b, ignore = () => false) => boxes.some((o) => !ignore(o.tag) && b[0] < o.b[2] && b[2] > o.b[0] && b[1] < o.b[3] && b[3] > o.b[1]);
  const inside = (b) => b[0] >= bounds[0] && b[1] >= bounds[1] && b[2] <= bounds[2] && b[3] <= bounds[3];
  const offsets = [];
  for (let r = 0; r <= 200; r += 6) for (let a = 0; a < 360; a += r === 0 ? 360 : 20) offsets.push([Math.cos((a * Math.PI) / 180) * r, Math.sin((a * Math.PI) / 180) * r]);
  const place = (box, ignore = () => false) => {
    for (const [dx, dy] of offsets) {
      const b = [box[0] + dx, box[1] + dy, box[2] + dx, box[3] + dy];
      if (inside(b) && !hit(b, ignore)) {
        add(b, "label");
        return [dx, dy];
      }
    }
    return null;
  };
  const warnings = [];
  const label = (text, x, y) => {
    const w = text.length * 6.6;
    const off = place([x - 2, y - 12, x + w + 2, y + 4]);
    if (!off) warnings.push(`label not placed: ${text}`);
    const [dx, dy] = off ?? [0, 0];
    return `<text class="lb" x="${(x + dx).toFixed(0)}" y="${(y + dy).toFixed(0)}">${text}</text>`;
  };
  const chapterPill = (cx, cy, text) => {
    const [w, h] = pillSize(text);
    const off = place([cx - w / 2 - 2, cy - h / 2 - 2, cx + w / 2 + 2, cy + h / 2 + 2]);
    if (!off) warnings.push(`pill not placed: ${text}`);
    const [dx, dy] = off ?? [0, 0];
    return pill(cx + dx, cy + dy, text);
  };
  const bezier = (d) => {
    const n = d.match(/-?\d+(\.\d+)?/g).map(Number);
    const [p0, c1, c2, p3] = [[n[0], n[1]], [n[2], n[3]], [n[4], n[5]], [n[6], n[7]]];
    const pts = [];
    for (let i = 0; i <= 80; i++) {
      const t = i / 80;
      const u = 1 - t;
      pts.push([0, 1].map((k) => u * u * u * p0[k] + 3 * u * u * t * c1[k] + 3 * u * t * t * c2[k] + t * t * t * p3[k]));
    }
    return pts;
  };
  const sightLabel = (s) => {
    const pts = bezier(s.d);
    const cum = [0];
    pts.slice(1).forEach((p, i) => cum.push(cum[i] + Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1])));
    const total = cum[cum.length - 1];
    const span = s.label.length * 6.3;
    const maxStart = Math.max(0, total - span - 14);
    const tryStart = (start, dy) => {
      const bs = [];
      for (let a = start; a <= start + span; a += 7) {
        const i = cum.findIndex((c) => c >= a);
        const p = pts[i < 0 ? pts.length - 1 : i];
        bs.push([p[0] - 7, p[1] - 12 + dy, p[0] + 7, p[1] + 5 + dy]);
      }
      return bs.every((b) => inside(b) && !hit(b, (t) => t === "route" || /^p[0-9]+$/.test(t))) ? bs : null;
    };
    const wanted = (s.off / 100) * total;
    const starts = [];
    for (let a = 0; a <= maxStart; a += 6) starts.push(a);
    starts.sort((a, b) => Math.abs(a - wanted) - Math.abs(b - wanted));
    for (const dy of [0, 14, -14, 26, -26]) {
      for (const st of starts) {
        const bs = tryStart(st, dy);
        if (bs) {
          bs.forEach((b) => add(b, "label"));
          return `<text class="sl" dy="${dy}"><textPath href="#${s.id}" startOffset="${((st / total) * 100).toFixed(1)}%">${s.label}</textPath></text>`;
        }
      }
    }
    warnings.push(`sight label not placed: ${s.label}`);
    return `<text class="sl"><textPath href="#${s.id}" startOffset="${s.off}%">${s.label}</textPath></text>`;
  };
  return { add, circle, line, label, chapterPill, sightLabel, warnings, bezier };
};
