import { need, open, prepare } from "./lib/app.js";

const PUBLIC_PAGES = [
  ["/creators", "Creators page"],
  ["/terms", "Terms"],
  ["/privacy", "Privacy policy"],
  ["/imprint", "Imprint"],
];

export const target = { node: "info-pages", level: "page" };

export default async function run(qa) {
  const { page } = qa;
  await prepare(qa);
  for (const [route, caption] of PUBLIC_PAGES) {
    await open(qa, route, /./);
    await qa.shot(caption);
  }
  await open(qa, "/no-such-page", "Page not found");
  await qa.shot("Page not found");

  await qa.goto("/join/not-a-real-invite");
  await need(qa, page.getByText("This invite link is invalid or has expired."), "the invalid invite message");
  await qa.shot("Join a household, expired invite", null, { node: "planner" });

  await qa.goto("/premium");
  await need(qa, page.getByRole("heading", { level: 1 }), "Premium or Home");
  const isPremiumOn = new URL(page.url()).pathname === "/premium";
  if (isPremiumOn) {
    await qa.shot("Premium", null, { node: "account" });
  }
}
