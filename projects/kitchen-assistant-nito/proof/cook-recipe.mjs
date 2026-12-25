import { need, openFirstRecipe, prepare, shotAt } from "./lib/app.js";

export default async function run(qa) {
  const { page } = qa;
  await prepare(qa);
  await openFirstRecipe(qa);
  await qa.shot("Recipe page");

  const scale = page.getByRole("group", { name: "Recipe scale" });
  await scale.getByRole("button", { name: "Double recipe" }).click();
  await shotAt(qa, "Recipe scaled to double", scale);
  await scale.getByRole("button", { name: "Reset scale" }).click();
  await shotAt(qa, "Recipe ingredients", page.getByRole("heading", { level: 3, name: "Ingredients" }));

  const start = page.getByRole("button", { name: "Start cook mode" });
  await need(qa, start, "Start cook mode");
  await shotAt(qa, "Recipe steps", start);
  await start.click();
  const cookMode = page.getByRole("dialog", { name: /^Cook mode/ });
  await need(qa, cookMode, "cook mode");
  await qa.shot("Cook mode, first step");
  await cookMode.getByLabel("Large text").check();
  await qa.shot("Cook mode, large text");
  const next = cookMode.getByRole("button", { name: "Next", exact: true });
  while (await next.isVisible()) {
    await next.click();
  }
  await need(qa, cookMode.getByRole("button", { name: "Finish" }), "the Finish button");
  await qa.shot("Cook mode, last step");
}
