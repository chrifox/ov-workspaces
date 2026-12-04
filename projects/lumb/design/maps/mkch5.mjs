import { writeFileSync } from "node:fs";

const STEP = 0.25;
const EXIT_RUN = 28;
const RAYS = 44;
const RIFT_ORIGIN = [180, 385];
const RIFT_DIR = [0.643, -0.766];
const RIFT_NORMAL = [0.766, 0.643];

const round = (p) => p.map((v) => Math.round(v * 100) / 100);
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
const rift = (u, v) => round([RIFT_ORIGIN[0] + u * RIFT_DIR[0] + v * RIFT_NORMAL[0], RIFT_ORIGIN[1] + u * RIFT_DIR[1] + v * RIFT_NORMAL[1]]);
const riftPts = (pts) => pts.map(([u, v]) => rift(u, v));

const seeded = (seed) => () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
const blob = (circles, centre, seed, wobble = 0.07) => {
  const r = seeded(seed);
  const out = [];
  for (let k = 0; k < RAYS; k++) {
    const ang = (2 * Math.PI * k) / RAYS;
    let far = 0;
    for (let d = 0; d < 200; d += 0.5) {
      const p = [centre[0] + Math.cos(ang) * d, centre[1] + Math.sin(ang) * d];
      if (circles.some(([x, y, rad]) => dist(p, [x, y]) <= rad)) far = d;
    }
    const d = far * (1 + (r() - 0.5) * 2 * wobble);
    out.push([centre[0] + Math.cos(ang) * d, centre[1] + Math.sin(ang) * d]);
  }
  return out.map(round);
};

const zone = (id, name, elevation, ceiling, tags, outline, major = false) => ({ id, name, major, elevation, ceiling, tags, outline });
const zones = [
  zone("Z01", "Collapse hall", 6, 36, ["shrine", "chase-start", "collapse"], blob([[60, 428, 36], [100, 420, 30], [62, 452, 24], [28, 408, 20]], [60, 428], 11)),
  zone("Z02", "Fault stairs (west)", 88, 30, ["shrine", "parallel", "stairs"], riftPts([[0, -16], [18, -30], [44, -36], [66, -28], [92, -42], [118, -38], [142, -26], [166, -34], [186, -22], [190, -8], [168, -12], [146, -8], [120, -15], [96, -10], [70, -14], [48, -9], [22, -11], [2, -4]])),
  zone("Z02B", "Fault stairs (east)", 92, 30, ["parallel", "stairs"], riftPts([[40, 6], [64, 12], [90, 8], [116, 14], [142, 10], [168, 16], [196, 10], [222, 12], [230, 30], [208, 42], [182, 36], [156, 46], [128, 40], [104, 48], [78, 38], [56, 42], [38, 26]])),
  zone("Z03", "The crack", 160, 26, ["shrine", "lookout", "sees-queue"], [[326, 172], [322, 156], [314, 148], [310, 134], [300, 126], [288, 124], [276, 114], [274, 100], [284, 92], [298, 94], [304, 104], [302, 114], [312, 120], [320, 132], [326, 142], [334, 152], [340, 160], [344, 172], [336, 180]]),
  zone("Z04", "Cistern climb", 228, 44, ["shrine", "vertical", "cisterns"], blob([[200, 125, 23], [184, 97, 21], [200, 70, 19]], [192, 98], 23, 0.05)),
  zone("Z05", "The surge", 280, 30, ["boss", "creature-guardian", "chase"], blob([[360, 36, 40], [332, 20, 24], [386, 12, 24]], [352, 28], 31), true),
  zone("Z06", "Daylight mouth", 318, 0, ["exit", "first-daylight", "shared-shrine"], [[442, 16], [446, -4], [460, -20], [482, -24], [500, -12], [504, 10], [496, 30], [476, 38], [456, 34], [444, 28]]),
];

const main = [[40, 430], [100, 422], [142, 408], ...riftPts([[8, -10], [30, -20], [60, -22], [92, -26], [120, -26], [146, -17], [168, -22], [186, -14]]), [335, 172], [327, 156], [318, 142], [308, 128], [294, 112], [288, 104], [250, 114], [215, 124], [200, 118], [190, 104], [188, 90], [195, 76], [200, 66], [232, 50], [290, 32], [310, 28], [335, 10], [372, 4], [395, 12], [420, 14], [470, 10], [504, 0], [522, -12]];
const stairB = [[100, 425], [150, 420], [196, 398], ...riftPts([[44, 18], [64, 26], [104, 28], [142, 26], [182, 25], [214, 18]]), [336, 172], [327, 156]];
const bridge = riftPts([[116, -26], [116, 28]]);
const s2 = rift(60, -22);
const s4 = [192, 88];
const shortcut = [s4, [168, 160], [178, 240], s2];

const inside = (p, o) => o.reduce((c, q, i) => { const r = o[(i + o.length - 1) % o.length]; return (q[1] > p[1]) !== (r[1] > p[1]) && p[0] < ((r[0] - q[0]) * (p[1] - q[1])) / (r[1] - q[1]) + q[0] ? !c : c; }, false);
const zoneAt = (p) => zones.findIndex((q) => inside(p, q.outline));
const samples = (path) => {
  const out = [];
  path.slice(1).forEach((b, i) => {
    const a = path[i];
    const n = Math.ceil(dist(a, b) / STEP);
    for (let k = 0; k < n; k++) out.push({ p: [a[0] + ((b[0] - a[0]) * k) / n, a[1] + ((b[1] - a[1]) * k) / n], seg: i });
  });
  return out.concat([{ p: path[path.length - 1], seg: path.length - 1 }]);
};
const crossings = (path) => {
  const out = [];
  let last = -1;
  let prev = null;
  let leaving = null;
  let from = null;
  samples(path).forEach((s) => {
    const at = zoneAt(s.p);
    if (at !== last) {
      if (last >= 0) { leaving = prev; from = zones[last].id; }
      if (at >= 0 && from && zones[at].id !== from) {
        const mid = path.slice(leaving.seg + 1, s.seg + 1).filter((q) => zoneAt(q) < 0);
        out.push({ from, to: zones[at].id, a: round(leaving.p), b: round(s.p), ...(mid.length ? { waypoints: mid.map(round) } : {}) });
      }
      last = at;
    }
    prev = s;
  });
  return out;
};

const order = (id) => zones.findIndex((q) => q.id === id);
const mainLinks = crossings(main).filter((l) => order(l.to) > order(l.from));
const optional = (l, width) => ({ ...l, width, kind: "optional" });
const links = [
  ...mainLinks.map((l) => ({ ...l, width: 6 })),
  ...crossings(stairB).map((l) => optional(l, 4)),
  ...crossings(bridge).map((l) => optional(l, 3)),
];
const chain = mainLinks.map((l) => `${l.from}>${l.to}`).join(" ");
if (chain !== "Z01>Z02 Z02>Z03 Z03>Z04 Z04>Z05 Z05>Z06") throw new Error(`main links: ${chain}`);

const exitFrom = (path) => {
  const pts = samples(path).map((s) => s.p);
  const i = pts.length - 1 - [...pts].reverse().findIndex((p) => zoneAt(p) >= 0);
  const a = pts[i];
  const prev = pts[i - 8];
  const d = dist(a, prev);
  return { from: zones[zoneAt(a)].id, a: round(a), b: round([a[0] + ((a[0] - prev[0]) / d) * EXIT_RUN, a[1] + ((a[1] - prev[1]) / d) * EXIT_RUN]) };
};
const exit = exitFrom(main);

const enc = (id, zoneId, at, count, role, creature) => ({ type: "marker", id, kind: "encounter", zone: zoneId, at, count, role, creature, aggro_radius: 20 });
const mk = (id, kind, zoneId, at, extra = {}) => ({ type: "marker", id, kind, zone: zoneId, at, ...extra });
const shrine = (n, zoneId, at) => ({ type: "shrine", id: `S${n}`, n, zone: zoneId, at });

const features = [
  { type: "path", role: "main", path: main, width: 4 },
  { type: "path", role: "alt", path: stairB, width: 3 },
  { type: "path", role: "alt", path: bridge, width: 2.5 },
  { type: "path", role: "shortcut", path: shortcut, width: 2 },
  { type: "water", zone: "Z01", centre: [48, 438], radii: [24, 16], surface_below: 1, depth: 4 },
  { type: "water", zone: "Z04", centre: [200, 128], radii: [12, 10], surface_below: 2, depth: 5 },
  { type: "water", zone: "Z04", centre: [184, 98], radii: [10, 9], surface_below: 2, depth: 5 },
  { type: "water", zone: "Z05", centre: [362, 40], radii: [22, 15], surface_below: 1, depth: 8 },
  { type: "shaft", zone: "Z01", centre: [96, 412], radius: 6, height: 36 },
  { type: "shaft", zone: "Z03", centre: [288, 104], radius: 5, height: 26 },
  { type: "shaft", zone: "Z04", centre: [184, 98], radius: 9, height: 44 },
  { type: "shaft", zone: "Z04", centre: [200, 70], radius: 6, height: 30 },
  { type: "shaft", zone: "Z05", centre: [392, 12], radius: 7, height: 30 },
  { type: "pillar", diameter: 4, points: [[40, 455], [75, 458], [110, 430], [78, 404], [30, 420]] },
  { type: "pillar", diameter: 2.5, points: [rift(48, -22), rift(124, -30), rift(104, 30), rift(160, 30)] },
  { type: "pillar", diameter: 5, points: [[338, 52], [388, 34], [346, 4]] },
  { type: "ledge", from: rift(70, -16), to: rift(104, -12) },
  { type: "ledge", from: rift(150, 14), to: rift(190, 12) },
  { type: "ledge", from: [310, 128], to: [296, 112] },
  { type: "blocked", from: [30, 396], to: [56, 390] },
  { type: "blocked", from: rift(196, -4), to: rift(200, 10) },
  { type: "blocked", from: [178, 128], to: [188, 148] },
  { type: "blocked", from: [330, 60], to: [350, 74] },
  { type: "climb", from: [326, 156], to: [300, 126] },
  { type: "climb", from: [203, 112], to: [188, 102] },
  { type: "climb", from: [184, 86], to: [198, 72] },
  shrine(1, "Z01", [50, 412]),
  shrine(2, "Z02", s2),
  shrine(3, "Z03", [322, 150]),
  shrine(4, "Z04", s4),
  shrine(5, "Z05", [318, 26]),
  shrine(6, "Z06", [476, 12]),
  { type: "lookout", id: "L-crack", zone: "Z03", at: [288, 104], sees: "the queue overhead, and the old surface road with its few living pilgrims" },
  { type: "boss", id: "B-surge", zone: "Z05", at: [366, 32], label: "The Drowned Surge (restore, kill, skip)" },
  mk("spawn", "spawn", "Z01", [36, 420]),
  mk("O5", "obelisk", "Z04", [208, 105], { height: 34, note: "chapter obelisk, a far landmark for bearings that stands above the treeline or cavern roof" }),
  enc("E-Z01-hound", "Z01", [90, 416], 1, "weak", "drift hound, pursues during the chase"),
  enc("E-Z02-rats", "Z02", rift(95, -26), 2, "weak", "rot-fed rats (dark)"),
  enc("E-Z02B-bats", "Z02B", rift(120, 28), 2, "standard", "bats fleeing upward, then cornered"),
  enc("E-Z03-hound", "Z03", [312, 128], 1, "standard", "drift hound"),
  enc("E-Z04-rats", "Z04", [198, 122], 3, "standard", "rat swarm on the cisterns"),
  enc("E-Z04-hound", "Z04", [196, 70], 1, "elite", "drift hound, faster as the water rises"),
  mk("flood-stage-1", "flood-line", "Z01", [72, 430], { note: "water starts here; a choked outlet fills the passage from below in pulses; the drift sets the pace" }),
  mk("flood-stage-2", "flood-line", "Z02", rift(130, -24), { note: "a caught player is downed and swept to the last stair landing; water never kills outright" }),
  mk("flood-stage-3", "flood-line", "Z04", [176, 102]),
  mk("deed-trapped-pilgrim", "deed", "Z02B", rift(150, 28), { options: ["free", "take-supplies", "leave"], note: "free the pilgrim and they appear on the Ch6 queue" }),
  mk("seed-animals-leave", "fair-play-seed", "Z01", [100, 408], { note: "bats and rats flee upward ahead of the flood: the animals leave first" }),
  mk("arena-surge", "arena", "Z05", [362, 34], { radius: 26 }),
];
for (const f of features) if (f.at && !f.centre) f.centre = f.at;
for (const f of features) {
  const z = zones.find((q) => q.id === f.zone);
  const pts = f.at ? [f.at] : f.centre ? [f.centre] : [];
  if (z) pts.forEach((p) => { if (!inside(p, z.outline)) throw new Error(`${f.id ?? f.type} outside ${f.zone}: ${p}`); });
  if (f.type === "pillar") f.points.forEach((p) => { if (zoneAt(p) < 0) throw new Error(`pillar outside any zone: ${p}`); });
}

const all = zones.flatMap((z) => z.outline).concat(features.flatMap((f) => f.path ?? []));
const maxY = Math.max(...all.map((p) => p[1]));
const scene = {
  version: 1,
  name: "ch5-escape",
  map: { height: Math.ceil(maxY + 60), z_origin: Math.ceil(maxY + 60), units: "metres", origin_in_world_map_v1: [560, 285], world_map_m_per_px: 2 },
  defaults: { door_width: 5.0, corridor_height: 5.0, max_ramp_grade: 1.6, max_ramp_length: 160.0 },
  zones,
  links,
  exits: [{ ...exit, width: 8, elevation: 320, label: "Ch 6 The Tithe and the Terraces (queue foot)" }],
  features,
};
writeFileSync(new URL("./ch5-escape.scene.json", import.meta.url), JSON.stringify(scene, null, 1));
const len = main.slice(1).reduce((s, p, i) => s + dist(p, main[i]), 0);
console.log(`main ${Math.round(len)} m`, links.map((l) => `${l.from}>${l.to}${l.kind ? "*" : ""} ${Math.round(dist(l.a, l.b))}m`).join(", "), "| exit from", exit.from);
