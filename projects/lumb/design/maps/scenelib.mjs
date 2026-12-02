import { writeFileSync } from "node:fs";

export const STEP = 2;
const seeded = (seed) => () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
export const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
export const len = (p) => p.slice(1).reduce((s, q, i) => s + dist(q, p[i]), 0);
export const round = (p) => p.map((v) => Math.round(v * 100) / 100);

export const dense = (pts, step = STEP) => {
  const n = pts.length;
  const at = (i) => pts[Math.max(0, Math.min(n - 1, i))];
  const out = [];
  for (let i = 0; i < n - 1; i++) {
    const [p0, p1, p2, p3] = [at(i - 1), at(i), at(i + 1), at(i + 2)];
    const c1 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6];
    const c2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
    const k = Math.max(2, Math.ceil(dist(p1, p2) / step));
    for (let j = 0; j < k; j++) {
      const t = j / k;
      const u = 1 - t;
      out.push([0, 1].map((a) => u * u * u * p1[a] + 3 * u * u * t * c1[a] + 3 * u * t * t * c2[a] + t * t * t * p2[a]));
    }
  }
  out.push(pts[n - 1]);
  return out;
};

export const pointAt = (path, s) => {
  let c = 0;
  for (let i = 1; i < path.length; i++) {
    const d = dist(path[i], path[i - 1]);
    if (c + d >= s) {
      const u = (s - c) / d;
      return [path[i - 1][0] + (path[i][0] - path[i - 1][0]) * u, path[i - 1][1] + (path[i][1] - path[i - 1][1]) * u];
    }
    c += d;
  }
  return path[path.length - 1];
};

export const sub = (path, s0, s1) => {
  const out = [pointAt(path, s0)];
  let c = 0;
  for (let i = 1; i < path.length; i++) {
    c += dist(path[i], path[i - 1]);
    if (c > s0 && c < s1) out.push(path[i]);
  }
  out.push(pointAt(path, s1));
  return out;
};

export const nearest = (path, p) => path.reduce((b, q) => (dist(q, p) < dist(b, p) ? q : b), path[0]);

export const buffer = (path, half, seed, jit = 0.18) => {
  const r = seeded(seed);
  const pts = sub(path, 0, len(path));
  const n = pts.length;
  const stride = Math.max(1, Math.round(10 / STEP));
  const idx = [];
  for (let i = 0; i < n; i += stride) idx.push(i);
  if (idx[idx.length - 1] !== n - 1) idx.push(n - 1);
  const left = [];
  const right = [];
  idx.forEach((i) => {
    const a = pts[Math.max(0, i - 2)];
    const b = pts[Math.min(n - 1, i + 2)];
    const d = dist(a, b) || 1;
    const nx = -(b[1] - a[1]) / d;
    const ny = (b[0] - a[0]) / d;
    const wl = half * (1 + (r() - 0.5) * 2 * jit);
    const wr = half * (1 + (r() - 0.5) * 2 * jit);
    left.push([pts[i][0] + nx * wl, pts[i][1] + ny * wl]);
    right.push([pts[i][0] - nx * wr, pts[i][1] - ny * wr]);
  });
  const cap = (c, base) => {
    const o = [];
    for (let k = 1; k < 4; k++) {
      const ang = base - (k / 4) * Math.PI;
      const rr = half * (1 + (r() - 0.5) * jit);
      o.push([c[0] + Math.cos(ang) * rr, c[1] + Math.sin(ang) * rr]);
    }
    return o;
  };
  const e = pts[n - 1];
  const e0 = pts[Math.max(0, n - 3)];
  const s0 = pts[0];
  const s1 = pts[Math.min(n - 1, 2)];
  const dEnd = Math.atan2(e[1] - e0[1], e[0] - e0[0]);
  const dStart = Math.atan2(s0[1] - s1[1], s0[0] - s1[0]);
  return [...left, ...cap(e, dEnd + Math.PI / 2), ...right.reverse(), ...cap(s0, dStart + Math.PI / 2)].map(round);
};

export const inside = (p, o) => o.reduce((c, q, i) => { const r = o[(i + o.length - 1) % o.length]; return (q[1] > p[1]) !== (r[1] > p[1]) && p[0] < ((r[0] - q[0]) * (p[1] - q[1])) / (r[1] - q[1]) + q[0] ? !c : c; }, false);

export const build = (cfg) => {
  const { ox, oy } = cfg;
  const P = (x, y) => [(x - ox) * 2, (y - oy) * 2];
  const W = (pts) => pts.map((p) => P(p[0], p[1]));
  const main0 = dense(cfg.main(W, P));
  const baseLen = len(main0);
  const tailDir = (() => { const a = main0[main0.length - 1]; const b = main0[main0.length - 6]; const d = dist(a, b) || 1; return [(a[0] - b[0]) / d, (a[1] - b[1]) / d]; })();
  const tipEnd = main0[main0.length - 1];
  const main = main0.concat([[tipEnd[0] + tailDir[0] * 18, tipEnd[1] + tailDir[1] * 18], [tipEnd[0] + tailDir[0] * 40, tipEnd[1] + tailDir[1] * 40]]);
  const lenOfPath = (path) => (path === main ? baseLen : len(path));
  const mainAt = (frac) => pointAt(main, frac * baseLen);
  const paths = Object.fromEntries(Object.entries(cfg.paths ?? {}).map(([k, f]) => [k, dense(f(W, P, mainAt))]));
  paths.main = main;
  const zones = cfg.zones.map((z, i) => {
    const path = paths[z.path ?? "main"];
    const total = lenOfPath(path);
    const seg = sub(path, z.s0 * total, z.s1 * total);
    return { id: z.id, name: z.name, major: !!z.major, elevation: z.elev, ceiling: z.ceil ?? 0, tags: z.tags ?? [], outline: buffer(seg, z.w, 7 + i * 13), ...(z.params ? { params: z.params } : {}) };
  });
  const zoneAt = (p) => zones.findIndex((q) => inside(p, q.outline));
  const cross = (path, kind) => {
    const out = [];
    let last = -1;
    let lastI = 0;
    let from = null;
    let leftI = 0;
    const pts = dense(path, 0.5);
    pts.forEach((p, i) => {
      const at = zoneAt(p);
      if (at !== last) {
        if (last >= 0) { leftI = lastI; from = zones[last].id; }
        if (at >= 0 && from && zones[at].id !== from) {
          const mid = pts.slice(leftI + 1, i).filter((_, k) => k % 50 === 25).map(round);
          out.push({ from, to: zones[at].id, a: round(pts[leftI]), b: round(p), width: kind ? 4 : 6, ...(mid.length ? { waypoints: mid } : {}), ...(kind ? { kind } : {}) });
        }
        last = at;
      }
      lastI = i;
    });
    return out;
  };
  const mainLinks = cross(main).filter((l) => zones.findIndex((z) => z.id === l.to) > zones.findIndex((z) => z.id === l.from) || cfg.parallel);
  const chain = mainLinks.map((l) => `${l.from}>${l.to}`).join(" ");
  if (chain !== cfg.chain) throw new Error(`${cfg.slug} main links: ${chain}
 expected: ${cfg.chain}`);
  const extra = Object.entries(paths).filter(([k]) => k !== "main").flatMap(([k, p]) => cross(p, "optional").filter((l) => !mainLinks.some((m) => m.from === l.from && m.to === l.to)));
  const lastPts = dense(main.slice(-60), 0.25);
  const outs = lastPts.map((p, i) => [p, i]).filter(([p]) => zoneAt(p) >= 0);
  const eIdx = outs.length ? outs[outs.length - 1][1] : lastPts.length - 1;
  const ea = lastPts[eIdx];
  const eprev = lastPts[Math.max(0, eIdx - 16)];
  const ed = dist(ea, eprev) || 1;
  const exit = { from: zones[zoneAt(ea)].id, a: round(ea), b: round([ea[0] + ((ea[0] - eprev[0]) / ed) * 28, ea[1] + ((ea[1] - eprev[1]) / ed) * 28]), width: 8, elevation: cfg.exit.elev, label: cfg.exit.label };
  const feats = [];
  const at = (frac, pn) => round(pointAt(paths[pn ?? "main"], frac * lenOfPath(paths[pn ?? "main"])));
  const ctx = { P, W, main, paths, zones, zoneAt, nearest, pointAt, len, at };
  cfg.features(ctx).forEach((f) => feats.push(f));
  cfg.shrines.forEach(([frac, pn], i) => {
    const path = paths[pn ?? "main"];
    const at = round(pointAt(path, frac * lenOfPath(path)));
    const z = zoneAt(at);
    if (z < 0) throw new Error(`${cfg.slug} shrine S${i + 1} outside any zone`);
    feats.push({ type: "shrine", id: `S${i + 1}`, n: i + 1, zone: zones[z].id, at });
  });
  const centroid = (z) => [z.outline.reduce((t, p) => t + p[0], 0) / z.outline.length, z.outline.reduce((t, p) => t + p[1], 0) / z.outline.length];
  const nearZone = (p) => { const k = zoneAt(p); if (k >= 0) return zones[k].id; return zones.reduce((b, z) => (dist(centroid(z), p) < dist(centroid(b), p) ? z : b), zones[0]).id; };
  for (const f of feats) if (f.at && f.zone === "auto") f.zone = nearZone(f.at);
  for (const f of feats) if (f.at && !f.centre) f.centre = f.at;
  const all = zones.flatMap((z) => z.outline).concat(Object.values(paths).flat());
  const maxY = Math.max(...all.map((p) => p[1]));
  const minX = Math.min(...all.map((p) => p[0]));
  const minY = Math.min(...all.map((p) => p[1]));
  const scene = {
    version: 1,
    name: cfg.slug,
    map: { height: Math.ceil(maxY + 60), z_origin: Math.ceil(maxY + 60), units: "metres", origin_in_world_map_v1: [ox, oy], world_map_m_per_px: 2 },
    defaults: cfg.defaults ?? { door_width: 5.0, corridor_height: 5.0, max_ramp_grade: 0.4, max_ramp_length: 120.0 },
    zones,
    links: [...mainLinks, ...extra],
    exits: [exit],
    features: [
      ...(cfg.main_path_feature === false ? [] : [{ type: "path", role: "main", path: main.filter((_, i) => i % 3 === 0).map(round), width: 4 }]),
      ...Object.entries(paths).filter(([k]) => k !== "main").map(([k, p]) => ({ type: "path", role: cfg.pathRoles?.[k] ?? "alt", path: p.filter((_, i) => i % 3 === 0).map(round), width: 3 })),
      ...feats,
    ],
  };
  writeFileSync(new URL(`./${cfg.slug}.scene.json`, import.meta.url), JSON.stringify(scene, null, 1));
  const total = baseLen;
  const report = [`${cfg.slug}: main ${Math.round(total)} m, zones ${zones.length}, bbox x ${Math.round(minX)}..${Math.round(Math.max(...all.map((p) => p[0])))} y ${Math.round(minY)}..${Math.round(maxY)}`];
  zones.forEach((z) => report.push(`  ${z.id} ${z.name} (${z.outline.length} pts)`));
  feats.filter((f) => f.type === "shrine").forEach((f) => report.push(`  ${f.id} in ${f.zone}`));
  report.push(`  links ${[...mainLinks, ...extra].map((l) => `${l.from}>${l.to}${l.kind ? "*" : ""}`).join(" ")} exit from ${exit.from}`);
  return report.join(String.fromCharCode(10));
};

export const enc = (id, zone, at, count, role, creature, extra = {}) => ({ type: "marker", id, kind: "encounter", zone, at, count, role, creature, aggro_radius: 20, ...extra });
export const mk = (id, kind, zone, at, extra = {}) => ({ type: "marker", id, kind, zone, at, ...extra });
