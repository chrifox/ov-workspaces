import { addMount, FEATURE, openBuilder, openHome, prepare, SHOP, shotAt } from "./lib/shop.js";

export const target = SHOP;

export default async function run(qa) {
  const { page } = qa;
  await prepare(qa);
  await openHome(qa);
  await qa.shot("Shop home");
  await shotAt(qa, "Shop, Mythic+ boosts", page.locator("#mythic-plus"));

  await shotAt(qa, "Shop, bundles", page.locator("#bundles"));
  await shotAt(qa, "Shop, mounts", page.locator("#mounts"));
  await shotAt(qa, "Shop, leveling", page.locator("#leveling"));

  await addMount(qa, "Sundancer");
  await qa.shot("Shop, item added to the basket", null, FEATURE);

  await openBuilder(qa);
  await page.getByRole("group", { name: "Armor stack" }).getByText("Plate", { exact: true }).click();
  await page.getByRole("checkbox", { name: "Timed" }).check();
  await page.waitForLoadState("networkidle");
  await qa.shot("Shop, build your own boost with extras", null, FEATURE);
}
