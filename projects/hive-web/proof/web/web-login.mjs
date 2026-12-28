export const target = { level: "page" };

export default async function run(qa) {
  await qa.page.context().clearCookies();
  await qa.goto("/login");
  if (!(await qa.seen(qa.page.getByRole("heading", { name: "Sign in to Hive" })))) {
    throw new Error("the sign in page did not appear");
  }
  await qa.shot("Sign in to Hive");
}
