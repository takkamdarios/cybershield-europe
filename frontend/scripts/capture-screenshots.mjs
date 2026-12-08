import { chromium } from "playwright";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const outDir = path.join(__dirname, "..", "..", "docs", "screenshots");
fs.mkdirSync(outDir, { recursive: true });

const base = process.env.APP_BASE_URL || "http://127.0.0.1:3000";
const password = process.env.DEMO_ADMIN_PASSWORD || "change-me-local-only";

const browser = await chromium.launch({ headless: true });
const context = await browser.newContext({ viewport: { width: 1440, height: 900 } });
const page = await context.newPage();

await page.goto(`${base}/login`, { waitUntil: "networkidle" });
await page.screenshot({ path: path.join(outDir, "01-login.png"), fullPage: true });

await page.fill('input[autocomplete="username"]', "ciso@eurotrans.example");
await page.fill('input[autocomplete="current-password"]', password);
const [loginResp] = await Promise.all([
  page.waitForResponse((r) => r.url().includes("/api/auth/login")),
  page.click('button[type="submit"]'),
]);
if (!loginResp.ok()) {
  throw new Error(`Login failed: ${loginResp.status()} ${await loginResp.text()}`);
}
await page.waitForURL((url) => !url.pathname.includes("/login"), { timeout: 20000 });

const routes = [
  ["02-soc-dashboard", "/"],
  ["03-alerts", "/alerts"],
  ["04-incidents", "/incidents"],
  ["05-ciso", "/ciso"],
  ["06-risks", "/risks"],
  ["07-governance", "/governance"],
  ["08-topology", "/topology"],
  ["09-assets", "/assets"],
];

for (const [name, route] of routes) {
  await page.goto(`${base}${route}`, { waitUntil: "networkidle" });
  await page.waitForTimeout(400);
  await page.screenshot({ path: path.join(outDir, `${name}.png`), fullPage: true });
  console.log("captured", name);
}

await browser.close();
console.log("screenshots written to", outDir);
