import { need, needApi, open, openFirstRecipe, setStorage, shotAt, signOut } from "./lib/app.js";

export const target = { node: "shopping-list", level: "page" };

export default async function run(qa) {
  const { page } = qa;
  await needApi(qa);
  await signOut(qa);
  await setStorage(qa, { "nitoka-locale": "en" });
  await open(qa, "/", /./);
  await page.evaluate(() => localStorage.removeItem("nitoka-consent"));
  await open(qa, "/", /./);
  await need(qa, page.getByRole("button", { name: "Reject" }), "the cookie choice");
  await qa.shot("First visit: cookie choice on Home", null, { node: "home" });
  await page.getByRole("button", { name: "Reject" }).click();
  await qa.shot("Home, signed out", null, { node: "home" });

  await need(qa, page.getByRole("button", { name: "Sign in" }), "the Sign in button");

  await open(qa, "/shopping-list", "Shopping list");
  await need(qa, page.getByText("Your list is empty"), "the empty list message");
  await qa.shot("Shopping list, empty");

  await openFirstRecipe(qa);
  await qa.shot("Recipe page, signed out", null, { node: "recipes" });
  await page.getByRole("button", { name: "Add to shopping list" }).click();
  await page.waitForLoadState("networkidle");

  await open(qa, "/shopping-list", "Shopping list");
  await page.getByLabel("Add an item").fill("2 lemons");
  await page.getByRole("button", { name: "Add", exact: true }).click();
  const lemons = page.getByRole("checkbox", { name: /lemon/i });
  await need(qa, lemons, "the added item");
  await qa.shot("Shopping list, sorted by aisle");
  await lemons.first().click();
  await shotAt(qa, "Shopping list, item ticked off", lemons);
  await page.getByRole("button", { name: /^Remove .*lemon/i }).first().click();
  await need(qa, page.getByRole("button", { name: "Undo" }), "the Undo button");
  await qa.shot("Shopping list, undo a removed item");
  await page.getByRole("button", { name: "Export list" }).click();
  await qa.shot("Shopping list, export");
}
