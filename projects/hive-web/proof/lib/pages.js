const LOGIN_PATH = "/login";
const VISIBLE_TIMEOUT_MS = 30000;
const LOADING_TIMEOUT_MS = 10000;
const MAX_SHOT_HEIGHT_PX = 4000;

function checkSignedIn(page) {
  if (new URL(page.url()).pathname === LOGIN_PATH) {
    throw new Error("the saved Hive login has expired: run ov qa login -p hive-web, then run the proofs again");
  }
}

async function settle(qa) {
  const { page } = qa;
  await qa.seen(page.getByRole("heading"), VISIBLE_TIMEOUT_MS);
  checkSignedIn(page);
  // Some pages keep a progress bar on screen as content, so a timeout here is not a failure.
  await page.waitForFunction(() => !document.querySelector('[role="progressbar"]'), undefined, { timeout: LOADING_TIMEOUT_MS }).catch(() => {});
}

// The apps scroll inside a panel, so the window grows until that panel shows everything.
async function shotWhole(qa, caption) {
  const { page } = qa;
  const size = page.viewportSize();
  const hidden = await page.evaluate(() => {
    const scrolls = (element) => element === document.scrollingElement || ["auto", "scroll"].includes(getComputedStyle(element).overflowY);
    return Math.max(0, ...[...document.querySelectorAll("*")].filter(scrolls).map((element) => element.scrollHeight - element.clientHeight));
  });
  await page.setViewportSize({ width: size.width, height: Math.min(MAX_SHOT_HEIGHT_PX, size.height + hidden) });
  await qa.shot(caption);
  await page.setViewportSize(size);
}

// Each page is { route, caption, detail? }; detail is the link prefix of one example to open from that list.
export async function shootPages(qa, origin, pages) {
  const { page } = qa;
  const missed = [];
  for (const { route, caption, detail } of pages) {
    await qa.goto(origin + route);
    await settle(qa);
    if (!page.url().startsWith(origin + route)) {
      missed.push(route);
      continue;
    }
    await shotWhole(qa, caption);
    if (!detail) {
      continue;
    }
    const href = await page.locator(`a[href^="${detail}"]:not([role="tab"])`).first().getAttribute("href", { timeout: 1000 }).catch(() => null);
    if (href) {
      await qa.goto(origin + href);
      await settle(qa);
      await shotWhole(qa, `${caption}, one opened`);
    }
  }
  if (missed.length > 0) {
    throw new Error(`the saved login has no access to: ${missed.join(", ")}`);
  }
}
