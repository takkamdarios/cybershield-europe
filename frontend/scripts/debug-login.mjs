import { chromium } from "playwright";

const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
await page.goto("http://127.0.0.1:3000/login", { waitUntil: "networkidle" });
await page.fill('input[autocomplete="username"]', "ciso@eurotrans.example");
await page.fill('input[autocomplete="current-password"]', "change-me-local-only");
const [resp] = await Promise.all([
  page.waitForResponse((r) => r.url().includes("/api/auth/login")),
  page.click('button[type="submit"]'),
]);
console.log("login status", resp.status(), await resp.text());
await page.waitForTimeout(2000);
console.log("url", page.url());
await browser.close();
