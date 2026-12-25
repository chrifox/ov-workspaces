import { need, open, prepare, setStorage, shotAt } from "./lib/app.js";

export const target = { node: "account", level: "page" };

export default async function run(qa) {
  const { page } = qa;
  await prepare(qa);
  await open(qa, "/profile", "My Profile");
  await need(qa, page.getByRole("button", { name: "Delete account" }), "the full profile");
  await qa.shot("Profile");
  await shotAt(qa, "Profile, allergens to avoid", page.getByText("Allergens to avoid"));
  await shotAt(qa, "Profile, units", page.getByRole("radio", { name: "Imperial" }));
  await shotAt(qa, "Profile, weekly reminder", page.getByText("Weekly planning reminder"));
  await shotAt(qa, "Profile, download data and delete account", page.getByRole("button", { name: "Delete account" }));

  await page.getByRole("button", { name: /Account menu for/ }).click();
  await need(qa, page.getByRole("menuitem", { name: "My Books" }), "the account menu");
  await qa.shot("Account menu, signed in");

  await open(qa, "/recipes/favourites", "Favourite recipes");
  await page.waitForLoadState("networkidle");
  await qa.shot("Favourite recipes", null, { node: "recipes" });

  await setStorage(qa, { "nitoka-simple-mode": "true" });
  await open(qa, "/", /./);
  await need(qa, page.getByRole("heading", { name: "Tonight" }), "the Tonight card");
  await qa.shot("Home in simple mode", null, { node: "home" });
}
