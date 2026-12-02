import { build, enc, mk } from "./scenelib.mjs";
import { r7 } from "./world2.mjs";

export const cfg = {
  slug: "ch7-bastion-gate",
  ox: 560,
  oy: -560,
  main: (W) => W(r7),
  zones: [
    { id: "Z01", name: "The gate court", elev: 400, s0: 0, s1: 0.2, w: 30, tags: ["shrine", "arrival", "small-crowd"] },
    { id: "Z02", name: "The keepsake hall", elev: 406, s0: 0.3, s1: 0.45, w: 26, tags: ["shrine", "kept-memory"] },
    { id: "Z03", name: "The Keeper's stair", elev: 412, s0: 0.55, s1: 0.72, w: 26, major: true, tags: ["shrine", "boss", "person", "talk-down"] },
    { id: "Z04", name: "The arch", elev: 418, s0: 0.84, s1: 1, w: 24, tags: ["no-shrine", "the-oh", "complicity"] },
  ],
  chain: "Z01>Z02 Z02>Z03 Z03>Z04",
  exit: { elev: 420, label: "The road runs on toward the centre (end of game 1)" },
  shrines: [[0.08], [0.38], [0.62]],
  features: ({ P, at }) => [
    { type: "building", kind: "ruin", centre: at(0.375), size: [34, 22, 8], yaw: 0, open: ["s", "n"], label: "Keepsake hall" },
    { type: "building", kind: "ruin", centre: at(0.9), size: [16, 10, 14], yaw: 0, open: ["s", "n"], label: "Gate arch" },
    { type: "lookout", id: "L-arch", zone: "Z04", at: at(0.95), sees: "rings of kept streets and standing citizens, and the road running on to the centre" },
    { type: "boss", id: "B-keeper", zone: "Z03", at: at(0.66), label: "The Keeper of the Gate (restore, kill, skip, speak the truth)" },
    mk("spawn", "spawn", "Z01", at(0.01)),
    enc("E-Z03-hounds", "Z03", at(0.6), 2, "elite", "warden hound pair, attacks in sequence (light only)"),
    mk("citizens-court", "lore", "Z01", at(0.12), { count: 4, note: "a small crowd of stilled citizens, never more; banners have no cross" }),
    mk("kept-memory", "lore", "Z02", at(0.38), { note: "the memory kept at the Ch6 tithe, shown again if paid" }),
    mk("living-dog", "npc", "Z01", at(0.16), { note: "one living dog at the gate: the 'oh' animal" }),
    mk("talk-down", "deed", "Z03", at(0.66), { options: ["speak-truth", "fight", "skip"], note: "lets the ruler grieve rather than only lose; reads at most 3 deeds (guide, apprentice, tithe) and the player's reason for walking" }),
    mk("the-oh", "oh-view", "Z04", at(0.95), { note: "the standing citizens mirror the player's deeds and lean: complicity" }),
    mk("kept-garden", "lore", "Z01", at(0.05), { note: "garden with no leaf litter: topiary, rose beds, orchard rows" }),
    mk("bastion-wall", "landmark", null, P(540, -600), { note: "the wall and ring city lie beyond the arch, north, off this map" }),
  ],
};
if (process.argv[1].endsWith("mkch7.mjs")) console.log(build(cfg));
