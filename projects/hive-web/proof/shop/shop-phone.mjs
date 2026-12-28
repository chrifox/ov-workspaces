import { addMount, need, open, openHome, PHONE, prepare, SHOP, shotAt } from "./lib/shop.js";

export const target = SHOP;

export default async function run(qa) {
  const { page } = qa;
  await page.setViewportSize(PHONE);
  await prepare(qa);
  await openHome(qa);
  await qa.shot("Shop home on a phone");
  await shotAt(qa, "Shop, Mythic+ boosts on a phone", page.locator("#mythic-plus"));

  await addMount(qa, "Sundancer");
  await open(qa, "/basket/", "Basket");
  await need(qa, page.getByRole("region", { name: "Order summary" }).getByText(/^Total/), "the basket total");
  await qa.shot("Basket on a phone");
}
