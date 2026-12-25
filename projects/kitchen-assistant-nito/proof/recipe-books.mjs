import { need, open, prepare, settled } from "./lib/app.js";

export const target = { node: "recipe-books", level: "page" };

export default async function run(qa) {
  const { page } = qa;
  await prepare(qa);
  await open(qa, "/recipe-books", "Recipe Books");
  await qa.shot("Recipe books");
  const publicBook = page.locator('main a[href^="/recipe-books/"]');
  if (await publicBook.count()) {
    await publicBook.first().click();
    await need(qa, page.getByRole("button", { name: "Back to Recipe Books" }), "the recipe book");
    await qa.shot("A recipe book");
  }

  await open(qa, "/my-books/create", "Create Recipe Book");
  await page.locator("#title").fill("Weekday dinners");
  await qa.shot("Create recipe book");

  await open(qa, "/my-books", "My Recipe Books");
  await qa.shot("My recipe books");
  const ownBook = page.locator('main a[href^="/my-books/"]:not([href="/my-books/create"])');
  await need(qa, ownBook, "a recipe book of your own");
  await ownBook.first().click();
  const edit = page.getByRole("button", { name: "Edit Book" });
  await need(qa, edit, "the Edit Book button");
  await qa.shot("My recipe book");
  await edit.click();
  await need(qa, page.getByRole("heading", { level: 1, name: "Edit Recipe Book" }), "the edit page");
  await settled(qa);
  await qa.shot("Edit recipe book");
}
