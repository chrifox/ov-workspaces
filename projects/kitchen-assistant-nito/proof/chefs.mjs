import { need, open, prepare } from "./lib/app.js";

export default async function run(qa) {
  const { page } = qa;
  await prepare(qa);
  await open(qa, "/chefs", "Discover Chefs");
  await qa.shot("Chefs");
  const chef = page.locator('main a[href^="/user/"]');
  await need(qa, chef, "a chef");
  await chef.first().click();
  await need(qa, page.getByRole("heading", { level: 1, name: /^User profile/ }), "the chef's profile");
  await qa.shot("Chef profile");
}
