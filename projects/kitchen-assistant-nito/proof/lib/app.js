const HEADING_TIMEOUT_MS = 60000;
const AUTH_STORAGE_PREFIX = "@@auth0spajs@@";

export const PHONE = { width: 390, height: 844 };

export async function setStorage(qa, values) {
  await qa.page.addInitScript((entries) => {
    for (const [key, value] of entries) {
      localStorage.setItem(key, value);
    }
  }, Object.entries(values));
}

export async function needApi(qa) {
  const reply = await qa.page.request.get(new URL("/api/recipes?all=true", qa.baseUrl).href, { timeout: HEADING_TIMEOUT_MS });
  if (!reply.ok()) {
    throw new Error(`the API answered ${reply.status()}: start it with "npm run dev:api" in the nito repo`);
  }
}

export async function prepare(qa) {
  await needApi(qa);
  await setStorage(qa, { "nitoka-consent": "denied", "nitoka-locale": "en" });
}

export async function signOut(qa) {
  await qa.page.context().clearCookies();
  await qa.page.addInitScript((prefix) => {
    for (const key of Object.keys(localStorage)) {
      if (key.startsWith(prefix)) {
        localStorage.removeItem(key);
      }
    }
  }, AUTH_STORAGE_PREFIX);
}

export async function need(qa, locator, what) {
  if (!(await qa.seen(locator, HEADING_TIMEOUT_MS))) {
    const { origin, pathname } = new URL(qa.page.url());
    const hint = origin === new URL(qa.baseUrl).origin ? "" : ": the saved login has expired, sign in again";
    throw new Error(`${what} did not appear on ${origin}${pathname}${hint}`);
  }
}

export async function settled(qa) {
  const isLoaded = () => ![...document.querySelectorAll('[role="status"]')].some((element) => element.textContent.includes("Loading"));
  await qa.page.waitForFunction(isLoaded, undefined, { timeout: HEADING_TIMEOUT_MS });
}

export async function open(qa, route, heading) {
  await qa.goto(route);
  await need(qa, qa.page.getByRole("heading", { level: 1, name: heading }), `heading "${heading}"`);
  await settled(qa);
}

export async function shotAt(qa, caption, locator, meta) {
  await locator.first().evaluate((element) => element.scrollIntoView({ block: "center", behavior: "instant" }));
  await qa.shot(caption, null, meta);
}

export async function openFirstRecipe(qa) {
  await open(qa, "/recipes", "Recipes");
  const card = qa.page.getByRole("link", { name: /^View / });
  await need(qa, card, "a public recipe");
  await card.first().click();
  await need(qa, qa.page.getByRole("heading", { level: 2, name: "Ingredients" }), "the recipe ingredients");
}
