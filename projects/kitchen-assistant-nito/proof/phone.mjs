import { open, openFirstRecipe, PHONE, prepare } from "./lib/app.js";

const PHONE_PAGES = [
  ["/", /./, "Phone: Home"],
  ["/recipes", "Recipes", "Phone: Recipes"],
  ["/recipe-books", "Recipe Books", "Phone: Recipe books"],
  ["/shopping-list", "Shopping list", "Phone: Shopping list"],
  ["/meal-planner", "Meal planner", "Phone: Meal planner"],
  ["/profile", "My Profile", "Phone: Profile"],
];

export default async function run(qa) {
  await prepare(qa);
  await qa.page.setViewportSize(PHONE);
  await openFirstRecipe(qa);
  await qa.shot("Phone: Recipe page");
  for (const [route, heading, caption] of PHONE_PAGES) {
    await open(qa, route, heading);
    await qa.shot(caption);
  }
}
