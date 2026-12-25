import { need, open, prepare } from "./lib/app.js";

export const target = { node: "home", level: "page" };

export default async function run(qa) {
  const { page } = qa;
  await prepare(qa);
  await open(qa, "/", /./);
  await page.getByRole("switch", { name: "Switch to Swedish" }).click();
  await need(qa, page.getByRole("switch", { name: "Byt till engelska" }), "Home in Swedish");
  await qa.shot("Home in Swedish");
}
