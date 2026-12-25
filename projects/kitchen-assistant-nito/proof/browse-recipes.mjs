import { need, open, prepare } from "./lib/app.js";

export const target = { node: "recipes", level: "page" };

export default async function run(qa) {
  const { page } = qa;
  await prepare(qa);
  await open(qa, "/recipes", "Recipes");
  await need(qa, page.getByRole("link", { name: /^View / }), "a public recipe");
  await qa.shot("Recipes, all");

  await page.getByLabel("Max time").selectOption({ index: 1 });
  await need(qa, page.getByRole("button", { name: "Clear filters" }), "the Clear filters button");
  await page.waitForLoadState("networkidle");
  await qa.shot("Recipes, filtered by time");
  await page.getByRole("button", { name: "Clear filters" }).first().click();

  await page.getByRole("searchbox").fill("zzzz no such recipe");
  await need(qa, page.getByText("No recipes match your filters"), "the no results message");
  await qa.shot("Recipes, nothing matches");
}
