import { chromium } from "../.cache/qa-runner/web/node_modules/playwright/index.mjs";
import { mkdirSync } from "node:fs";
import { fileURLToPath } from "node:url";

const CDP_URL = "http://127.0.0.1:9222";
const OUT = fileURLToPath(new URL("../.cache/auth/nitoka.json", import.meta.url));

mkdirSync(fileURLToPath(new URL("../.cache/auth/", import.meta.url)), { recursive: true });
const browser = await chromium.connectOverCDP(CDP_URL);
const [context] = browser.contexts();
await context.storageState({ path: OUT });
console.log("saved", OUT);
await browser.close();
