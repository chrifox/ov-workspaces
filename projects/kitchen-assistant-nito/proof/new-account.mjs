import { need, open, prepare } from "./lib/app.js";

const SYNC_USER = (url) => url.pathname === "/api/users";
const OWN_RECIPES = (url) => url.pathname === "/api/recipes" && !url.searchParams.has("all") && !url.searchParams.has("userId");

async function pretendNewAccount(page) {
  await page.route(SYNC_USER, async (route) => {
    if (route.request().method() !== "POST") {
      return route.continue();
    }
    const response = await route.fetch();
    if (!response.ok()) {
      return route.fulfill({ response });
    }
    const body = await response.json();
    const user = body.data ?? body;
    user.created_at = new Date().toISOString();
    return route.fulfill({ response, json: body });
  });
  await page.route(OWN_RECIPES, async (route) => {
    if (route.request().method() !== "GET") {
      return route.continue();
    }
    const response = await route.fetch();
    if (!response.ok()) {
      return route.fulfill({ response });
    }
    const body = await response.json();
    return route.fulfill({ response, json: { ...body, recipes: [], pagination: { ...body.pagination, totalCount: 0 } } });
  });
}

export const target = { node: "home", level: "page" };

export default async function run(qa) {
  const { page } = qa;
  await prepare(qa);
  await page.addInitScript(() => {
    localStorage.removeItem("welcome_seen");
    localStorage.removeItem("nitoka-query-cache");
  });
  await pretendNewAccount(page);
  await open(qa, "/welcome", "Welcome to Nitoka");
  await page.waitForLoadState("networkidle");
  await qa.shot("Welcome page for a new account");
  await open(qa, "/", /./);
  await need(qa, page.getByRole("heading", { name: "Get started" }), "the first steps checklist");
  await qa.shot("Home with first steps for a new account");
}
