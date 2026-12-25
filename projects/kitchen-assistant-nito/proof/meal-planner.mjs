import { need, open, prepare, shotAt } from "./lib/app.js";

export const target = { node: "planner", level: "page" };

export default async function run(qa) {
  const { page } = qa;
  await prepare(qa);
  await open(qa, "/meal-planner", "Meal planner");
  const week = page.getByLabel("Week plan");
  await need(qa, week, "the week plan");
  await qa.shot("Meal planner, household sharing");
  await shotAt(qa, "Meal planner, suggest my week", page.getByRole("button", { name: "Suggest my week" }));
  await shotAt(qa, "Meal planner, this week", week);
  await page.getByRole("button", { name: "Next week" }).click();
  await need(qa, page.getByText(/^Upcoming week/), "next week");
  await shotAt(qa, "Meal planner, next week", page.getByText(/^Upcoming week/));
}
