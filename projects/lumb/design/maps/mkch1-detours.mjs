import { subzoneFeatures } from "./mkch1-subzones.mjs";
const mark = (id, kind, zone, at, rest = {}) => ({ type: "marker", id, kind, zone, at, ...rest });
const enc = (id, zone, at, rest) => mark(id, "encounter", zone, at, { aggro_radius: 16, ...rest });
const ridge = (path, crest_width, height, left, right) => ({ type: "ridge", path, crest_width, height, left, right });
const relief = (path, width, height) => ({ type: "relief", path, width, height });
const round = (v) => Math.round(v * 10) / 10;

const FAR_BANK_OFFSET = 14;
const FAR_BANK_BOTTOM = [[760, 418], [650, 432], [530, 426], [410, 434], [290, 430], [190, 422], [132, 404]];

export const farBankZone = (river) => {
  const bank = river.filter((p) => p[0] >= 132 && p[0] <= 760).sort((a, b) => a[0] - b[0]);
  const top = bank.map((p) => [p[0], round(p[1] + FAR_BANK_OFFSET)]);
  return { id: "Z07", name: "Far bank", major: false, elevation: 0.5, ceiling: 0, tags: ["optional", "far-bank"], outline: [...top, ...FAR_BANK_BOTTOM], params: { hills_in_zone: 0.8 } };
};

const snap = (p, outline) => {
  let best = null;
  outline.forEach((q, i) => {
    const r = outline[(i + 1) % outline.length];
    const dx = r[0] - q[0];
    const dy = r[1] - q[1];
    const u = Math.max(0, Math.min(1, ((p[0] - q[0]) * dx + (p[1] - q[1]) * dy) / (dx * dx + dy * dy)));
    const c = [q[0] + dx * u, q[1] + dy * u];
    if (!best || Math.hypot(c[0] - p[0], c[1] - p[1]) < Math.hypot(best[0] - p[0], best[1] - p[1])) best = c;
  });
  return best.map((v) => Math.round(v * 100) / 100);
};
const LINKS = [
  { from: "Z02", to: "Z07", a: [316, 255], b: [316, 277], width: 4, kind: "optional" },
  { from: "Z03", to: "Z07", a: [700, 237], b: [702, 301], width: 3, kind: "optional" },
];
export const detourLinks = (zones) => {
  const outline = (id) => zones.find((z) => z.id === id).outline;
  return LINKS.map((l) => ({ ...l, a: snap(l.a, outline(l.from)), b: snap(l.b, outline(l.to)) }));
};

export const detourFeatures = () => [
  ...subzoneFeatures(),
  { type: "path", role: "alt", path: [[316, 277], [322, 292], [334, 300]], width: 2.5 },
  { type: "path", role: "alt", path: [[334, 300], [300, 322], [250, 338], [196, 346]], width: 2.5 },
  { type: "path", role: "alt", path: [[334, 300], [380, 322], [450, 340], [520, 320]], width: 2.5 },
  { type: "building", kind: "ruin", centre: [340, 306], size: [8, 6, 3.2], yaw: 15, open: ["n"], label: "Ferryman's hut" },
  { type: "building", kind: "ruin", centre: [196, 352], size: [14, 9, 0.6], yaw: -10, label: "Field-hospital footing, war camp" },
  mark("ferry-hut", "landmark", "Z07", [340, 306], { model: "ferry-hut", note: "ferryman's hut: coin jar of city-minted coins only, a window light seen from the road" }),
  mark("cue-ferry-light", "detour-cue", "Z07", [336, 302], { cue: "window-light" }),
  mark("cue-far-bank-rope", "detour-cue", "Z02", [313, 262], { cue: "broken-ferry-rope" }),
  { type: "shrine", id: "S2d", n: 12, zone: "Z07", at: [330, 312] },
  mark("war-camp", "hollow", "Z07", [196, 340], { radius: 18, contains: ["tent-footings", "flags-removed", "chiselled-name-stone", "two-hand-tally", "keepsake"], note: "war camp: the war is forgotten because it was removed, shown by objects only" }),
  mark("marsh-corpse-road", "marsh", "Z07", [600, 352], { radius: 34, contains: ["plank-walkway", "cart-ruts-in-not-out", "peat-preserved-dead", "still-leak", "island-cache"], note: "who was dumped; one small leak of the Still" }),
  enc("E-Z07-marsh-walker", "Z07", [604, 366], { count: 1, species: "marsh-walker", role: "mini-boss", kneel: 1, fog_only: 1, aggro_radius: 24, note: "a corrupted person; moves only in fog; kneeling Draw target" }),
  mark("bridge-drop", "bridge", "Z03", [701, 270], { drop_from: "far", note: "plank bridge that can only be dropped from the far bank; lands near the Z03 yard" }),
  enc("E-Z07-camp-ghoul", "Z07", [190, 357], { count: 1, species: "ghoul", role: "standard", note: "among the field-hospital footing, where the dead were left" }),
  enc("E-Z07-woods-boars", "Z07", [452, 340], { count: 2, species: "boar", role: "standard", aggro_radius: 14, note: "boar group in the far-bank woods, off the ferry track" }),
  mark("ruts-marsh", "glimpse", "Z07", [556, 342], { prop: "cart-ruts" }),
  mark("cellar-entry", "dungeon-entry", "Z03", [668, 180], { map: "ch1-cellar", via: "collapsed-yard-floor", also: [688, 200], note: "A1 plague cellar; well shaft ladder is the second way in" }),
  mark("cellar-exit", "dungeon-exit", "Z03", [731, 158], { map: "ch1-cellar", note: "cracked cellar wall into the hollow-way east of the yard; stays open once used" }),
  { type: "cliff", path: [[852, 152], [866, 144], [884, 141], [900, 148]], tiers: [{ rise: 5, run: 2.4 }, { rise: 3, run: 4, ledge: 3, ledge_slope: 0.45 }], breakup: 0.35, foot_noise: 2.5, tier_noise: 3, scree: { width: 14, extent: 9, angle: 35, at: 0.5, tongues: 0.4 }, boulders: { count: 8, spread: 10, scale: [1.2, 2.2] } },
  mark("mine-entry", "dungeon-entry", "Z05", [876, 143], { map: "ch1-mine", note: "A2 drift mine adit in the rock face on the Z04 to Z05 approach, before the arena" }),
  mark("mine-exit-gate", "dungeon-exit", "Z04", [836, 120], { map: "ch1-mine", note: "the loop: a bar lifted from inside opens a gate onto the Z04 rim path; stays open" }),
  { type: "water", centre: [818, 100], radii: [8, 5], depth: 0.4 },
  mark("bone-pit", "hollow", "Z04", [838, 108], { radius: 6, contains: ["pit-bones", "lime-scatter", "lore-find"], note: "what actually happened; the unaged hand at (790,86) is never touched or framed" }),
  mark("pilgrim-camp-tally", "glimpse", "Z01", [157, 211], { prop: "tally-marks" }),
  mark("pilgrim-camp-charms", "glimpse", "Z01", [162, 209], { prop: "rag-charms" }),
  enc("E-Z01-camp-ghoul", "Z01", [166, 204], { count: 1, species: "ghoul", role: "standard", sleeping: 1, wakes_on_loot: 1, note: "sleeping ghoul; wakes if the body is looted; tell visible on approach" }),
  { type: "building", kind: "ruin", centre: [92, 268], size: [16, 12, 1.1], yaw: 6, label: "Sheepfold" },
  mark("sheepfold-tally", "glimpse", "Z01", [95, 270], { prop: "sheep-tally" }),
  enc("E-Z01-sheepfold", "Z01", [100, 272], { count: 1, species: "boar", role: "standard", note: "a boar has rooted into the fold in the south forest; the torn turf and snort are the tell" }),
  mark("cutbank-cave", "cave", "Z02", [476, 232], { depth: 8, note: "undercut cave in the cut bank; one-way drop from the rim at (478,216), exits to the road" }),
  mark("cutbank-drop", "one-way-drop", "Z02", [478, 216], { to: [476, 232] }),
  enc("E-Z02-cutbank", "Z02", [476, 236], { count: 2, species: "spider", role: "standard", note: "spider pair" }),
  mark("tor-war-remnants", "glimpse", "Z06", [476, 74], { prop: "pike-heads" }),
  mark("tor-name-stone", "glimpse", "Z06", [490, 70], { prop: "name-stone-cut-away" }),
  mark("tor-chambers", "hollow", "Z06", [485, 62], { contains: ["muster-cairn", "passive-tree-shard"], note: "one-room passage in the tor" }),
];
