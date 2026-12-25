import { open, openFirstRecipe, PHONE, prepare } from "./lib/app.js";

const PHONE_PAGES = [
  ["/", /./, "Phone: Home", "home"],
  ["/recipes", "Recipes", "Phone: Recipes", "recipes"],
  ["/recipe-books", "Recipe Books", "Phone: Recipe books", "recipe-books"],
  ["/shopping-list", "Shopping list", "Phone: Shopping list", "shopping-list"],
  ["/meal-planner", "Meal planner", "Phone: Meal planner", "planner"],
  ["/profile", "My Profile", "Phone: Profile", "account"],
];

export const target = { node: "home", level: "page" };

export default async function run(qa) {
  await prepare(qa);
  await qa.page.setViewportSize(PHONE);
  await openFirstRecipe(qa);
  await qa.shot("Phone: Recipe page", null, { node: "recipes" });
  for (const [route, heading, caption, node] of PHONE_PAGES) {
    await open(qa, route, heading);
    await qa.shot(caption, null, { node });
  }
}
