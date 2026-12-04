import { writeFileSync } from "node:fs";

const STEP = 0.25;
const EXIT_RUN = 28;
const zone = (id, name, elevation, tags, outline, major = false) => ({ id, name, major, elevation, ceiling: 0, tags, outline });
const zones = [
  zone("Z01", "The gate court", 400, ["shrine", "arrival", "small-crowd"], [[484, 516], [520, 502], [576, 496], [621, 500], [666, 498], [711, 504], [732, 530], [735, 580], [730, 630], [711, 664], [666, 672], [621, 668], [576, 672], [520, 668], [490, 650], [480, 600], [478, 550]]),
  zone("Z02", "The keepsake hall", 406, ["shrine", "kept-memory"], [[455, 420], [470, 372], [500, 350], [540, 342], [600, 340], [650, 348], [680, 372], [690, 410], [676, 446], [640, 462], [580, 466], [530, 464], [480, 454]]),
  zone("Z03", "The Keeper's stair", 412, ["shrine", "boss", "person", "talk-down"], [[559, 300], [534, 290], [516, 262], [491, 220], [466, 185], [455, 150], [472, 128], [503, 122], [547, 130], [590, 134], [638, 130], [694, 138], [736, 170], [750, 230], [734, 282], [694, 306], [646, 308], [598, 310]], true),
  zone("Z04", "The arch", 418, ["no-shrine", "the-oh", "complicity"], [[306, 150], [311, 110], [330, 80], [348, 66], [385, 64], [410, 84], [429, 120], [436, 160], [429, 200], [404, 220], [367, 226], [330, 214], [311, 190]]),
];

const main = [[720, 648], [666, 640], [613, 622], [572, 598], [545, 565], [552, 528], [562, 490], [562, 442], [562, 368], [575, 350], [586, 328], [590, 300], [606, 282], [638, 262], [672, 240], [681, 210], [646, 188], [590, 180], [547, 176], [503, 170], [472, 160], [442, 158], [416, 160], [387, 158], [371, 135], [367, 108], [367, 70], [367, 40]];
const garden = [[613, 622], [591, 650], [540, 655], [500, 620], [510, 575], [545, 565]];
const stair = [[672, 240], [681, 210], [646, 188], [590, 180], [547, 176], [503, 170], [472, 160]];
const wallWest = [[490, 650], [480, 600], [478, 550], [484, 516], [520, 502], [548, 498]];
const wallNorth = [[574, 496], [621, 500], [666, 498], [711, 504], [732, 530], [735, 580], [733, 622]];
const wallSouth = [[730, 662], [711, 666], [666, 672], [621, 668], [576, 672], [520, 668], [490, 650]];

const inside = (p, o) => o.reduce((c, q, i) => { const r = o[(i + o.length - 1) % o.length]; return (q[1] > p[1]) !== (r[1] > p[1]) && p[0] < ((r[0] - q[0]) * (p[1] - q[1])) / (r[1] - q[1]) + q[0] ? !c : c; }, false);
const zoneAt = (p) => zones.findIndex((q) => inside(p, q.outline));
const samples = (path) => {
  const out = [];
  path.slice(1).forEach((b, i) => {
    const a = path[i];
    const n = Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / STEP);
    for (let k = 0; k < n; k++) out.push([a[0] + ((b[0] - a[0]) * k) / n, a[1] + ((b[1] - a[1]) * k) / n]);
  });
  return out.concat([path[path.length - 1]]);
};
const round = (p) => p.map((v) => Math.round(v * 100) / 100);
const crossings = (path) => {
  const out = [];
  let last = -1;
  let lastPoint = null;
  let leftAt = null;
  let from = null;
  samples(path).forEach((p) => {
    const at = zoneAt(p);
    if (at !== last) {
      if (last >= 0) { leftAt = lastPoint; from = zones[last].id; }
      if (at >= 0 && from && zones[at].id !== from) out.push({ from, to: zones[at].id, a: round(leftAt), b: round(p) });
      last = at;
    }
    lastPoint = p;
  });
  return out;
};
const exitFrom = (path) => {
  const pts = samples(path);
  const i = pts.length - 1 - [...pts].reverse().findIndex((p) => zoneAt(p) >= 0) + 1;
  const a = pts[i - 1];
  const prev = pts[i - 2];
  const len = Math.hypot(a[0] - prev[0], a[1] - prev[1]);
  return { from: zones[zoneAt(a)].id, a: round(a), b: round([a[0] + ((a[0] - prev[0]) / len) * EXIT_RUN, a[1] + ((a[1] - prev[1]) / len) * EXIT_RUN]) };
};

const order = (id) => zones.findIndex((q) => q.id === id);
const mainLinks = crossings(main).filter((l) => order(l.to) > order(l.from));
const links = mainLinks.map((l) => ({ ...l, width: 6 }));
const chain = mainLinks.map((l) => `${l.from}>${l.to}`).join(" ");
if (chain !== "Z01>Z02 Z02>Z03 Z03>Z04") throw new Error(`main road links: ${chain}`);
const exit = exitFrom(main);

const relief = (path, width, height) => ({ type: "relief", path, width, height });
const marker = (id, kind, zoneId, at, extra = {}) => ({ type: "marker", id, kind, ...(zoneId ? { zone: zoneId } : {}), at, ...extra });
const topiary = (n, at) => ({ type: "topiary", id: `topiary-${n}`, zone: "Z01", centre: at, radius: 2.5, label: "topiary" });
const scene = {
  version: 1,
  name: "ch7-bastion-gate",
  map: { height: 720, z_origin: 720, units: "metres", origin_in_world_map_v1: [560, -560], world_map_m_per_px: 2 },
  defaults: { door_width: 5.0, corridor_height: 5.0, max_ramp_grade: 0.4, max_ramp_length: 120.0 },
  zones,
  links,
  exits: [{ ...exit, width: 8, elevation: 420, label: "The road runs on toward the centre (end of game 1)" }],
  features: [
    relief([[472, 120], [678, 108]], 60, 5),
    relief([[292, 40], [447, 36]], 80, 7),
    relief([[299, 70], [297, 230]], 50, 5),
    relief([[447, 70], [442, 240]], 40, 3),
    relief([[470, 690], [741, 700]], 50, 3),
    { type: "palisade", path: wallWest, height: 5, label: "court wall west" },
    { type: "palisade", path: wallNorth, height: 5, label: "court wall north and east" },
    { type: "palisade", path: wallSouth, height: 5, label: "court wall south" },
    { type: "path", role: "main", path: main, width: 4 },
    { type: "path", role: "alt", path: garden, width: 2.5 },
    { type: "path", role: "stair", path: stair, width: 16 },
    { type: "garden", id: "rose-beds", kind: "rose-beds", zone: "Z01", centre: [678, 548], size: [96, 44], label: "rose beds" },
    { type: "garden", id: "knot-garden", kind: "knot-garden", zone: "Z01", centre: [621, 540], size: [52, 34], label: "knot garden" },
    { type: "garden", id: "orchard", kind: "orchard", zone: "Z01", centre: [516, 614], size: [48, 96], rows: 5, label: "orchard rows" },
    topiary(1, [636, 652]),
    topiary(2, [589, 652]),
    topiary(3, [699, 612]),
    topiary(4, [591, 558]),
    topiary(5, [520, 530]),
    { type: "building", kind: "ruin", centre: [562, 405], size: [36, 74, 9], yaw: 0, open: ["s", "n"], label: "Keepsake hall" },
    { type: "building", kind: "ruin", centre: [367, 100], size: [30, 14, 16], yaw: 0, open: ["s", "n"], label: "Gate arch" },
    { type: "shrine", id: "S1", n: 1, zone: "Z01", at: [696, 626] },
    { type: "shrine", id: "S2", n: 2, zone: "Z02", at: [634, 432] },
    { type: "shrine", id: "S3", n: 3, zone: "Z03", at: [608, 292] },
    { type: "lookout", id: "L-arch", zone: "Z04", at: [367, 78], sees: "rings of kept streets and standing citizens, and the road running on to the centre" },
    { type: "boss", id: "B-keeper", zone: "Z03", at: [672, 226], label: "The Keeper of the Gate (restore, kill, skip, speak the truth)" },
    marker("spawn", "spawn", "Z01", [700, 650]),
    marker("O7", "obelisk", "Z01", [606, 582], { height: 25, note: "chapter obelisk, a far landmark for bearings that stands above the treeline or cavern roof" }),
    marker("E-Z03-hounds", "encounter", "Z03", [638, 266], { count: 2, role: "elite", aggro_radius: 22, note: "warden hound pair, attacks in sequence (light only)" }),
    marker("boss-arena", "arena", "Z03", [672, 226], { radius: 36 }),
    marker("citizens-court", "lore", "Z01", [642, 598], { count: 4, note: "a small crowd of stilled citizens, never more; banners have no cross" }),
    marker("living-dog", "npc", "Z01", [666, 620], { note: "one living dog at the gate: the 'oh' animal" }),
    marker("kept-garden", "lore", "Z01", [636, 540], { note: "garden with no leaf litter: topiary, rose beds, orchard rows" }),
    marker("keepsake-shelf-w1", "keepsake", "Z02", [545, 392], { note: "shelves of keepsakes and the memories tied to them" }),
    marker("keepsake-shelf-w2", "keepsake", "Z02", [545, 422]),
    marker("keepsake-shelf-e1", "keepsake", "Z02", [579, 392]),
    marker("keepsake-shelf-e2", "keepsake", "Z02", [579, 422]),
    marker("kept-memory", "lore", "Z02", [562, 380], { note: "the memory kept at the Ch6 tithe, shown again if paid" }),
    marker("talk-down", "deed", "Z03", [662, 238], { options: ["speak-truth", "fight", "skip"], note: "lets the ruler grieve rather than only lose; reads at most 3 deeds (guide, apprentice, tithe)" }),
    marker("the-oh", "oh-view", "Z04", [367, 84], { note: "the standing citizens mirror the player's deeds and lean: complicity" }),
    marker("bastion-wall", "landmark", null, [367, -300], { note: "the wall and ring city lie beyond the arch, north, off this map" }),
  ],
};
for (const f of scene.features) if (f.at && !f.centre) f.centre = f.at;
writeFileSync(new URL("./ch7-bastion-gate.scene.json", import.meta.url), JSON.stringify(scene, null, 1));
const len = main.slice(1).reduce((s, b, i) => s + Math.hypot(b[0] - main[i][0], b[1] - main[i][1]), 0);
console.log(chain, "| route", Math.round(len), "m | exit from", exit.from);
