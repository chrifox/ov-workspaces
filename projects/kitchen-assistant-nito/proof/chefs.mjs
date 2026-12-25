import { need, open, prepare, settled } from "./lib/app.js";

export const target = { node: "account", level: "page" };

export default async function run(qa) {
  const { page } = qa;
  await prepare(qa);
  await open(qa, "/chefs", "Discover Chefs");
  await qa.shot("Chefs");
  const chef = page.locator('main a[href^="/user/"]');
  await need(qa, chef, "a chef");
  await chef.first().click();
  await need(qa, page.getByRole("heading", { level: 2, name: /^Public recipes/ }), "the chef's profile");
  await settled(qa);
  await page.getByText(/^(\.\.\.|…)$/).first().waitFor({ state: "detached" });
  await qa.shot("Chef profile");
}
