// Optional local-only browser test. The browser never receives a real clipboard.
"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const http = require("node:http");
const path = require("node:path");
const {chromium} = require("playwright-core");

const slot = process.argv[2] || "pages";
assert.match(slot, /^[a-zA-Z0-9_-]+$/);
const base = path.resolve(__dirname, "..", "build", slot);
const prefix = "/the-skill-gap/";
const outputs = new Set(fs.readdirSync(base));
const docs = [...outputs].filter(f => f.endsWith(".html"));
const types = {".html":"text/html", ".css":"text/css", ".svg":"image/svg+xml",
               ".js":"text/javascript", ".csv":"text/csv"};
const server = http.createServer((request, response) => {
  const url = new URL(request.url, "http://localhost");
  const leaf = url.pathname.slice(prefix.length) || "index.html";
  if (!url.pathname.startsWith(prefix) || !outputs.has(leaf) || leaf.startsWith(".")) {
    response.writeHead(404).end();
    return;
  }
  const type = types[path.extname(leaf)] || "text/plain";
  response.writeHead(200, {"Content-Type": type + "; charset=utf-8"});
  response.end(fs.readFileSync(path.join(base, leaf)));
});

async function verify() {
  await new Promise((resolve, reject) => server.once("error", reject).listen(0, "127.0.0.1", resolve));
  const origin = "http://127.0.0.1:" + server.address().port;
  const address = origin + prefix;
  const browser = await chromium.launch({
    headless:true, executablePath:process.env.PREVIEW_CHROMIUM || undefined, chromiumSandbox:true,
    args:["--disable-background-networking","--disable-sync","--no-first-run"]
  });
  try {
    console.log("Browser", browser.version());
    for (const width of [1440, 390, 768, 320]) {
      const errors = [];
      const context = await browser.newContext({
        viewport:{width,height:width === 1440 ? 970 : 844}, reducedMotion:"reduce"
      });
      await context.route("**/*", route => {
        if (!route.request().url().startsWith(address)) {
          errors.push("Unexpected request outside preview");
          return route.abort();
        }
        return route.continue();
      });
      await context.addInitScript(() => {
        Object.defineProperty(navigator, "clipboard", {value: {
          writeText: async value => {window.testCopy = value;}
        }});
      });
      const page = await context.newPage();
      page.setDefaultTimeout(5000);
      page.on("pageerror", error => errors.push(error.message));
      page.on("response", res => { if (res.status() >= 400) errors.push(res.url()); });
      await page.goto(address);
      if (process.env.PREVIEW_SHOTS && [1440,390].includes(width)) {
        await page.screenshot({path:path.join(process.env.PREVIEW_SHOTS, "home-" + width + ".png")});
      }
      await page.getByRole("button", {name:"Schedule setup"}).click();
      assert.equal(await page.locator("#draft").isVisible(), false);
      assert.deepEqual(await page.locator("#schedule b").allTextContents(), ["2:47", "0:11"]);
      await page.getByRole("button", {name:"Verification", exact:true}).click();
      assert.deepEqual(await page.locator("#draft b").allTextContents(), ["13:16", "2:32"]);
      await page.getByRole("link", {name:"See an example"}).click();
      assert.ok(page.url().endsWith("#room"));
      assert.ok((await page.locator("#seeded").innerText()).includes("Selected None"));
      await page.getByRole("button", {name:"Corrected"}).press("Enter");
      assert.ok((await page.locator("#corrected").innerText()).includes("Selected Cedar"));
      await page.getByRole("link", {name:"Install",exact:true}).click();
      assert.match(await page.locator(".public-source").innerText(), /^npx skills add [\w-]+\/[\w-]+ --skill suat$/);
      await page.getByRole("link", {name:"Manual setup and upgrades"}).click();
      assert.ok(page.url().endsWith("/setup.html#manual-installation"));
      assert.equal(await page.locator("#manual-installation + ol li").count(), 5);
      await page.getByRole("link", {name:"manual instructions",exact:true}).click();
      assert.ok(page.url().endsWith("/setup.html#manual-installation"));
      await page.getByRole("link", {name:"Install",exact:true}).click();
      for (const id of ["max-mode","ultra-mode","suat"]) {
        await page.locator('[data-show="' + id + '"]').click();
        if (id !== "suat") {
          assert.ok((await page.locator("#" + id + " p").innerText()).startsWith("$" + id + " "));
        }
        await page.getByRole("button", {name:"Copy command"}).click();
        assert.equal(await page.evaluate(() => window.testCopy), "npx skills@1.12.2 add . --skill " + id);
        assert.equal(await page.locator(".feedback").innerText(), "Command copied.");
      }
      await page.evaluate(() => {navigator.clipboard.writeText = async () => {throw Error("Unavailable");};});
      await page.getByRole("button", {name:"Copy command"}).click();
      assert.match(await page.locator(".feedback").innerText(), /selected/);
      assert.match(await page.evaluate(() => window.getSelection().toString()), /--skill suat/);
      await page.getByRole("link", {name:"Read the S.UAT guide"}).last().click();
      assert.ok(page.url().endsWith("/suat.html"));
      for (const file of docs) {
        await page.goto(address + file);
        const [overflow, titles, broken] = await page.evaluate(() => [
          document.documentElement.scrollWidth - innerWidth, document.querySelectorAll("h1").length,
          [...document.images].filter(i => !i.complete || !i.naturalWidth).length
        ]);
        assert.deepEqual([overflow, titles, broken],[0,1,0],file + " width " + width);
      }
      assert.deepEqual(errors, []);
      console.log(width, "px:", docs.length, "pages, interactive controls, links and copy fallback passed");
      await context.close();
    }
  } finally {
    await browser.close();
  }
}
verify().catch(e => {console.error(e.message); process.exitCode=1;}).finally(() => server.close());
