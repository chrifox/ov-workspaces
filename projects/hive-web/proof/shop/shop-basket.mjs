import { addBoost, addMount, FEATURE, need, open, openBuilder, openHome, prepare, SHOP } from "./lib/shop.js";

export const target = SHOP;

export default async function run(qa) {
  const { page } = qa;
  await prepare(qa);
  await open(qa, "/basket/", "Basket");
  await need(qa, page.getByText("Your basket is empty"), "the empty basket message");
  await qa.shot("Basket, empty");

  await openBuilder(qa);
  await addBoost(qa);
  await openHome(qa);
  await addMount(qa, "Sundancer");
  await open(qa, "/basket/", "Basket");
  await need(qa, page.getByRole("region", { name: "Order summary" }).getByText(/^Total/), "the basket total");
  await qa.shot("Basket with items");

  await page.getByRole("list", { name: "Basket items" }).getByRole("button", { name: /^Remove / }).first().click();
  await need(qa, page.getByRole("dialog"), "the remove dialog");
  await qa.shot("Basket, confirm removing an item", null, FEATURE);
  await page.getByRole("dialog").getByRole("button", { name: "Cancel" }).click();

  await page.getByRole("button", { name: "Request to buy" }).click();
  await need(qa, page.getByRole("form", { name: "Request to buy" }).getByText("Estimated total:"), "the buy request form");
  await qa.shot("Basket, request to buy", null, FEATURE);
}
