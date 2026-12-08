import { chromium } from "playwright";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const outDir = path.join(__dirname, "..", "docs", "screenshots");
fs.mkdirSync(outDir, { recursive: true });

const base = process.env.APP_BASE_URL || "http://127.0.0.1:3000";
const password = process.env.DEMO_ADMIN_PASSWORD || "change-me-local-only";

const pages = [
  { name: "01-login", path: "/login", beforeLogin: true },
  { name: "02-soc-dashboard", path: "/" },
  { name: "03-alerts", path: "/alerts" },
  { name: "04-incidents", path: "/incidents" },
  { name: "05-ciso", path: "/ciso" },
  { name: "06-risks", path: "/risks" },
  { name: "07-governance", path: "/governance" },
  { name: "08-topology", path: "/topology" },
  { name: "09-assets", path: "/assets" },
];

const browser = await chromium.launch({ headless: true });
const context = await browser.newContext({ viewport: { width: 1440, height: 900 } });
const page = await context.newPage();

await page.goto(`${base}/login`, { waitUntil: "networkidle" });
await page.screenshot({ path: path.join(outDir, "01-login.png"), fullPage: true });

await page.fill('input[type="password"], input[autocomplete="current-password"]', password);
await page.fill('input[autocomplete="username"], input[type="email"], input:not([type="password"])', "ciso@eurotrans.example");
await page.click('button[type="submit"]');
await page.waitForURL((url) => !url.pathname.includes("/login"), { timeout: 15000 });

for (const item of pages.filter((p) => !p.beforeLogin)) {
  await page.goto(`${base}${item.path}`, { waitUntil: "networkidle" });
  await page.waitForTimeout(500);
  await page.screenshot({ path: path.join(outDir, `${item.name}.png`), fullPage: true });
  console.log("captured", item.name);
}

await browser.close();
console.log("screenshots written to", outDir);
