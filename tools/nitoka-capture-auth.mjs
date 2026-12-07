import { chromium } from "../.cache/qa-runner/web/node_modules/playwright/index.mjs";
import { mkdirSync } from "node:fs";

const OUT = new URL("../.cache/auth/nitoka.json", import.meta.url).pathname.replace(/^\/(\w:)/, "$1");
const TIMEOUT_MS = 300000;
mkdirSync(new URL("../.cache/auth/", import.meta.url), { recursive: true });
const browser = await chromium.launch({ channel: "chrome", headless: false });
const context = await browser.newContext();
const page = await context.newPage();
await page.goto("http://localhost:5173/");
console.log("Log in to Nitoka in the opened window. Waiting up to 5 minutes...");
const deadline = Date.now() + TIMEOUT_MS;
for (;;) {
  const cookies = await context.cookies();
  const authed = cookies.some((c) => c.name.startsWith("auth0"));
  if (authed && page.url().startsWith("http://localhost:5173")) break;
  if (Date.now() > deadline) throw new Error("login timed out");
  await page.waitForTimeout(1000);
}
await page.waitForTimeout(4000);
await context.storageState({ path: OUT });
console.log("saved", OUT);
await browser.close();
