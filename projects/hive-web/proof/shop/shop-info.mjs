import { open, prepare, SHOP } from "./lib/shop.js";

export const target = SHOP;

const PAGES = [
  ["/info/", "Information"],
  ["/info/guides/", "Guides"],
  ["/info/guides/mythic-plus-boosts/", "How Mythic+ boosts work"],
  ["/info/guides/leveling/", "WoW character leveling"],
  ["/info/guides/rare-mounts/", "Rare mounts in World of Warcraft"],
  ["/terms/", "Terms of Service"],
  ["/privacy/", "Privacy Policy"],
  ["/refunds/", "Refund Policy"],
  ["/no-such-page/", "Page not found"],
];

export default async function run(qa) {
  await prepare(qa);
  for (const [route, heading] of PAGES) {
    await open(qa, route, heading);
    await qa.shot(`Shop, ${heading}`);
  }
}
