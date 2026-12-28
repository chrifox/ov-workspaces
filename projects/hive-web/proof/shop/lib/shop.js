const SHOP_URL = "http://localhost:9856";
const READY_TIMEOUT_MS = 60000;
const HEADER_GAP_PX = 16;

export const SHOP = { node: "frontend-apps-shop", level: "page" };
export const FEATURE = { level: "feature" };
export const PHONE = { width: 390, height: 844 };

export async function need(qa, locator, what) {
  if (!(await qa.seen(locator, READY_TIMEOUT_MS))) {
    throw new Error(`${what} did not appear on ${qa.page.url()}`);
  }
}

export async function prepare(qa) {
  await qa.page.addInitScript(() => {
    document.addEventListener("DOMContentLoaded", () => {
      const style = document.createElement("style");
      style.textContent = "astro-dev-toolbar { display: none; }";
      document.head.append(style);
    });
  });
}

export async function open(qa, route, heading) {
  await qa.goto(new URL(route, SHOP_URL).href);
  await need(qa, qa.page.getByRole("heading", { level: 1, name: heading }), `heading "${heading}"`);
  // Astro drops the ssr attribute once an island is hydrated; clicks before that are lost.
  await qa.page.waitForFunction(() => !document.querySelector("astro-island[ssr]"), undefined, { timeout: READY_TIMEOUT_MS });
}

export async function openHome(qa) {
  await open(qa, "/", "Mythic+ boosts, paid in gold");
  await need(qa, qa.page.getByRole("link", { name: "Choose 4 dungeons" }), "the boost prices");
}

export async function openBuilder(qa) {
  await open(qa, "/build/", "Build your boost");
  await need(qa, qa.page.getByRole("button", { name: "Add to basket", disabled: false }), "the boost price");
}

export async function addBoost(qa) {
  await qa.page.getByRole("button", { name: "Add to basket" }).click();
  await need(qa, qa.page.getByText(/added to basket$/), "the basket message");
}

export async function addMount(qa, name) {
  await qa.page.getByRole("button", { name: `Add ${name} to basket` }).click();
  await need(qa, qa.page.getByText(/added to basket$/), "the basket message");
}

export async function shotAt(qa, caption, locator, meta) {
  await locator.first().evaluate((element, gap) => {
    const header = document.querySelector("header")?.offsetHeight ?? 0;
    scrollTo({ top: element.getBoundingClientRect().top + scrollY - header - gap, behavior: "instant" });
  }, HEADER_GAP_PX);
  await qa.shot(caption, null, meta);
}
