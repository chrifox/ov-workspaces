import { build } from "./scenelib.mjs";
import { r1 } from "./world2.mjs";

const enc = (id, zone, at, count, role, creature, extra = {}) => ({ type: "marker", id, kind: "encounter", zone, at, count, role, creature, aggro_radius: 20, ...extra });

export const cfg = {
  slug: "ch2-climb",
  ox: 580,
  oy: 440,
  main: (W) => W(r1.slice(15, 26)),
  paths: { branch: (W, P, m) => { const a = m(0.55); return [a, [a[0] + 34, a[1] + 8], [a[0] + 68, a[1] + 16], [a[0] + 100, a[1] + 14]]; } },
  pathRoles: { branch: "alt" },
  zones: [
    { id: "Z01", name: "Cliff foot ledge", elev: 12, s0: 0, s1: 0.08, w: 16, tags: ["shrine", "lookout", "deed-payoff"] },
    { id: "Z02", name: "Lower switchbacks", elev: 55, s0: 0.17, s1: 0.37, w: 14, tags: ["shrine", "climb"] },
    { id: "Z03", name: "Ledge settlement", elev: 96, s0: 0.45, s1: 1, w: 16, path: "branch", major: true, tags: ["optional", "shrine", "adapted-settlement", "elder"] },
    { id: "Z04", name: "Chimney stair", elev: 100, s0: 0.47, s1: 0.6, w: 14, tags: ["shrine", "vertical", "ambush"] },
    { id: "Z05", name: "Resting shrine (lookout)", elev: 152, s0: 0.68, s1: 0.82, w: 16, tags: ["shrine", "lookout", "fair-play-seed"] },
    { id: "Z06", name: "The nest (Herd-Mother)", elev: 180, s0: 0.91, s1: 1, w: 26, major: true, tags: ["boss", "creature-guardian"] },
  ],
  defaults: { door_width: 5.0, corridor_height: 5.0, max_ramp_grade: 1.2, max_ramp_length: 160.0 },
  chain: "Z01>Z02 Z02>Z04 Z04>Z05 Z05>Z06",
  exit: { elev: 180, label: "Ch 3 The Arches (rim road)" },
  shrines: [[0.04], [0.3], [0.52, "branch"], [0.53], [0.74]],
  features: ({ P, at, zoneAt }) => [
    { type: "cliff", path: [P(590, 600), P(586, 560), P(592, 520), P(588, 480), P(596, 450)] },
    { type: "cliff", path: [P(716, 560), P(722, 520), P(718, 480), P(722, 450)] },
    { type: "stream", path: [P(655, 470), P(650, 500), P(660, 540), P(672, 600)], width: 3, label: "cliff-foot spring runs down to the valley" },
    { type: "building", kind: "ruin", centre: P(758, 556), size: [30, 20, 4], yaw: 0, open: ["n"], label: "Settlement huts" },
    { type: "lookout", id: "L-switchback", zone: "Z01", at: at(0.07), sees: "the whole low road below, in the state the guide deed left it" },
    { type: "lookout", id: "L-rest", zone: "Z05", at: at(0.79), sees: "the valley at night" },
    { type: "boss", id: "B-herd-mother", zone: "Z06", at: at(0.96), label: "Herd-Mother (restore, kill, skip)" },
    { type: "climb", from: at(0.5), to: at(0.58) },
    { type: "marker", id: "spawn", kind: "spawn", zone: "Z01", at: at(0.01) },
    enc("E-Z01-goat", "Z01", at(0.06), 1, "weak", "cliff goat"),
    enc("E-Z02-goat", "Z02", at(0.22), 1, "standard", "cliff goat"),
    enc("E-Z02-pair", "Z02", at(0.3), 2, "weak", "cliff goat and cur"),
    enc("E-Z02-wolf", "Z02", at(0.35), 1, "standard", "ledge wolf"),
    enc("E-Z03-none", "Z03", at(0.9, "branch"), 0, "none", "no combat: the settlement", { aggro_radius: 0 }),
    enc("E-Z04-drop", "Z04", at(0.55), 1, "elite", "ledge wolf (drop ambush)", { patrol: null }),
    enc("E-Z04-goat", "Z04", at(0.58), 1, "standard", "cliff goat"),
    enc("E-Z05-pair", "Z05", at(0.76), 2, "standard", "cliff goat and ledge wolf"),
    enc("E-Z06-brood", "Z06", at(0.96), 3, "brood", "brood-chicks (Herd-Mother adds)"),
    { type: "marker", id: "deed-settlement", kind: "deed", zone: "Z03", at: at(0.9, "branch"), options: ["restore", "leave", "skip"], note: "the elder; restoring ends the harvest and hurts a named family" },
    { type: "marker", id: "npc-elder", kind: "npc", zone: "Z03", at: at(0.8, "branch") },
    { type: "marker", id: "npc-counter-pilgrim-1", kind: "npc", zone: "Z03", at: at(0.66, "branch"), note: "first Counter-Pilgrim, at the fire" },
    { type: "marker", id: "seed-still-pilgrim", kind: "fair-play-seed", zone: "Z05", at: at(0.77), note: "a pilgrim sitting very still, answers only 'rest here'" },
    { type: "marker", id: "child-name-lintel", kind: "lore", zone: "Z03", at: at(0.95, "branch"), note: "the child's name, revealed here in a lullaby or lintel carving" },
    { type: "marker", id: "arena-herd", kind: "arena", zone: "Z06", at: at(0.97), radius: 24 },
    { type: "marker", id: "bastion-glow", kind: "sky-glow", at: P(650, -300) },
  ],
};
if (process.argv[1].endsWith("mkch2.mjs")) console.log(build(cfg));
