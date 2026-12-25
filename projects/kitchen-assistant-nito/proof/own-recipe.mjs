import { need, open, prepare, shotAt } from "./lib/app.js";

export const target = { node: "recipes", level: "page" };

export default async function run(qa) {
  const { page } = qa;
  await prepare(qa);
  await open(qa, "/recipes/create", "Create Recipe");
  await qa.shot("Create recipe, with import from a link");
  await page.locator('input[name="title"]').fill("Tomato soup");
  await page.locator('input[name="description"]').fill("A quick weekday soup");
  await shotAt(qa, "Create recipe, details filled in", page.locator('input[name="title"]'));
  await shotAt(qa, "Create recipe, ingredients", page.getByRole("button", { name: "Add ingredient" }));
  await shotAt(qa, "Create recipe, steps", page.getByRole("button", { name: "Add step" }));

  await open(qa, "/recipes", "Recipes");
  await page.locator("#owner-filter").selectOption("mine");
  const edit = page.getByRole("button", { name: "Edit Recipe" });
  await need(qa, edit, "a recipe of your own");
  await qa.shot("Recipes, my own");
  await edit.first().click();
  await need(qa, page.getByRole("heading", { level: 1, name: "Edit Recipe" }), "the edit page");
  await need(qa, page.locator('input[name="title"]'), "the recipe form");
  await qa.shot("Edit recipe");

  const recipeId = new URL(page.url()).pathname.split("/").pop();
  await qa.goto(`/recipes/${recipeId}`);
  const share = page.getByRole("region", { name: "Share and print" });
  await need(qa, share, "the share panel");
  await shotAt(qa, "My recipe, share and print", share);
}
