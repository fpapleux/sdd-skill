// Run with Node and Playwright installed. SDD_EDITOR_PLAYWRIGHT names the module
// and SDD_EDITOR_CHROMIUM may select a browser executable instead of Playwright's.
const assert = require("node:assert/strict")
const fs = require("node:fs/promises")
const { chromium } = require(process.env.SDD_EDITOR_PLAYWRIGHT)

const [scenario, active, url, targetUrl, target] = process.argv.slice(2)
const ready = (page, state) => page.waitForFunction(value => document.querySelector("#save-state").dataset.state === value, state)
const field = (page, key, scope = ":root") => page.locator(`.token-control[data-key="${key}"][data-scope="${scope}"] .token-value`)
const control = (page, key, scope = ":root") => page.locator(`.token-control[data-key="${key}"][data-scope="${scope}"]`)
const preview = (page, mode = "light") => page.locator(`#sample-${mode}`)
const primary = (page, mode = "light") => preview(page, mode).locator('[data-sample="primary"]')
const cssValue = (element, key) => element.evaluate((node, property) => getComputedStyle(node).getPropertyValue(property), key)
async function expectStyle(locator, key, expected) {
  const actual = await locator.evaluate((element, [property, value]) => new Promise(resolve => {
    const deadline = performance.now() + 2000
    const check = () => {
      const current = getComputedStyle(element).getPropertyValue(property)
      if (current === value || performance.now() > deadline) resolve(current)
      else requestAnimationFrame(check)
    }
    check()
  }), [key, expected])
  assert.equal(actual, expected, key)
}
const paused = () => {
  let release
  const wait = new Promise(resolve => { release = resolve })
  return { wait, release }
}

async function edit(page, key, value, scope = ":root") {
  const row = control(page, key, scope)
  const summary = row.locator("xpath=ancestor::details[not(@open)]/summary").first()
  while (!(await field(page, key, scope).isVisible())) await summary.click()
  const input = field(page, key, scope)
  await input.fill(value)
  await input.press("Enter")
}

async function download(page) {
  const event = page.waitForEvent("download")
  await page.getByRole("button", { name: "Download" }).click()
  const file = await event
  assert.equal(file.suggestedFilename(), "theme.css")
  return fs.readFile(await file.path(), "utf8")
}

async function importCss(page, css) {
  await page.locator("#theme-file").setInputFiles({ name: "theme.css", mimeType: "text/css", buffer: Buffer.from(css) })
}

async function validate(page, css) {
  return page.evaluate(async css => {
    const response = await fetch("/api/validate", {
      method: "POST",
      headers: { Authorization: `Bearer ${location.hash.slice(1)}`, "Content-Type": "application/json" },
      body: JSON.stringify({ kind: "import", css }),
    })
    if (!response.ok) throw Error(await response.text())
    return response.json()
  }, css)
}

async function browserPage(browser, url, beforeLoad) {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 }, acceptDownloads: true })
  page.setDefaultTimeout(7500)
  page.on("pageerror", error => console.error(error))
  if (beforeLoad) await beforeLoad(page)
  await page.goto(url)
  await ready(page, beforeLoad?.unavailable ? "unavailable" : "saved")
  return page
}

async function empty(browser) {
  const unavailable = page => page.route("**/api/theme", route => route.fulfill({ json: { message: "Test load error" }, status: 500 }))
  unavailable.unavailable = true
  const page = await browserPage(browser, url, unavailable)
  const original = await fs.readFile(active, "utf8")
  let files = 0
  let posts = 0
  page.on("download", () => { files++ })
  page.on("request", request => { if (request.method() === "POST") posts++ })
  await page.getByRole("button", { name: "Download" }).click()
  assert.match(await page.locator("#theme-feedback").innerText(), /No theme is loaded/)
  await page.close()
  assert.equal(files, 0)
  assert.equal(posts, 0)
  assert.equal(await fs.readFile(active, "utf8"), original)
}

async function exports(browser) {
  for (const [path, address] of [[active, url], [target, targetUrl]]) {
    const page = await browserPage(browser, address)
    const before = await fs.readFile(path, "utf8")
    const exported = await download(page)
    const theme = await validate(page, exported)
    assert.equal(theme.css, exported)
    assert.deepEqual(Object.keys(theme.model.scopes).sort(), [".dark", ":root", "@theme"].sort())
    assert.deepEqual([...new Set(Object.values(theme.model.types))].sort(),
      ["alignment", "color", "font-family", "length", "number", "shadow"])
    if (path === active) {
      const model = theme.model.scopes
      assert.equal(model[":root"]["--primary"], "#FF6600")
      assert.equal(model[".dark"]["--primary"], "#0066FF")
      assert.equal(model[":root"]["--font-sans"], "Georgia, serif")
      assert.equal(model[":root"]["--radius"], "16px")
      assert.equal(model["@theme"]["--action-hover-background"], "#111111")
      assert.equal(model["@theme"]["--action-disabled-opacity"], "0.42")
    } else {
      const model = theme.model.scopes
      assert.equal(await field(page, "--primary").inputValue(), model[":root"]["--primary"])
      assert.equal(await field(page, "--radius").inputValue(), "0.625rem")
      await expectStyle(primary(page), "border-radius", "10px")
      await expectStyle(primary(page), "background-color", "oklch(0.218 0.008 223.9)")
      await page.getByRole("button", { name: "Dark", exact: true }).click()
      await expectStyle(primary(page, "dark"), "background-color", "oklch(0.925 0.005 214.3)")
    }
    await importCss(page, exported)
    await page.getByText("Already matches", { exact: true }).waitFor()
    assert.equal(await fs.readFile(path, "utf8"), before)
    await page.close()
  }
}

async function drafts(browser) {
  const original = await fs.readFile(active, "utf8")
  for (const outcome of ["unsaved", "conflict"]) {
    const page = await browserPage(browser, url)
    const blocked = paused()
    const mode = (await fs.stat(active)).mode
    if (outcome === "unsaved") await fs.chmod(active, 0o440)
    await page.route("**/api/save", async route => {
      await blocked.wait
      await route.continue()
    })
    await edit(page, "--radius", "20px")
    await ready(page, "pending")
    await expectStyle(primary(page), "border-radius", "20px")
    const pending = await download(page)
    assert.match(pending, /--radius: 20px;/)
    assert.equal((await validate(page, pending)).css, pending)
    await ready(page, "pending")
    assert.equal(await fs.readFile(active, "utf8"), original)
    const disk = outcome === "conflict" ? original.replace("--radius: 16px;", "--radius: 24px;") : original
    if (outcome === "conflict") await fs.writeFile(active, disk)
    blocked.release()
    await ready(page, outcome)
    const label = await page.locator("#save-state").innerText()
    const message = await page.locator("#theme-feedback").innerText()
    assert.equal(label, "Unsaved")
    assert.match(message, outcome === "unsaved" ? /theme\.css is not writable/ : /changed on disk/)
    assert.equal(await download(page), pending)
    assert.equal(await page.locator("#save-state").innerText(), label)
    assert.equal(await page.locator("#theme-feedback").innerText(), message)
    await ready(page, outcome)
    await expectStyle(primary(page), "border-radius", "20px")
    assert.equal(await fs.readFile(active, "utf8"), disk)
    if (outcome === "unsaved") await fs.chmod(active, mode)
    if (outcome === "conflict") {
      await page.getByRole("button", { name: "Reload" }).click()
      await ready(page, "saved")
      await expectStyle(primary(page), "border-radius", "24px")
    }
    await page.close()
  }
}

async function rapidEdits(page) {
  const blocked = Array.from({ length: 3 }, paused)
  const started = Array.from({ length: 3 }, paused)
  const saves = []
  let inFlight = 0
  let maxInFlight = 0
  await page.route("**/api/save", async route => {
    const body = route.request().postDataJSON()
    const index = saves.length
    saves.push(body.css.match(/--primary: ([^;]+);/)[1])
    inFlight++
    maxInFlight = Math.max(maxInFlight, inFlight)
    started[index].release()
    await blocked[index].wait
    const response = await route.fetch()
    inFlight--
    await route.fulfill({ response })
  })
  const colors = ["#222222", "#333333", "#444444"]
  await edit(page, "--primary", colors[0])
  await started[0].wait
  for (const color of colors.slice(1)) await edit(page, "--primary", color)
  const latest = async () => {
    await expectStyle(primary(page), "background-color", "rgb(68, 68, 68)")
    assert.equal(await field(page, "--primary").inputValue(), colors[2])
  }
  await latest()
  for (const [i, color] of colors.entries()) {
    assert.deepEqual(saves, colors.slice(0, i + 1))
    blocked[i].release()
    if (i < colors.length - 1) {
      await started[i + 1].wait
      await ready(page, "pending")
      assert.equal(await page.locator("#save-state").innerText(), "Saving…")
    } else {
      await ready(page, "saved")
      assert.equal(await page.locator("#save-state").innerText(), "Saved")
    }
    await latest()
    assert.match(await fs.readFile(active, "utf8"), new RegExp(`--primary: ${color};`))
  }
  assert.equal(maxInFlight, 1)
  await page.unroute("**/api/save")
}

async function importOrder(browser) {
  const page = await browserPage(browser, url)
  await rapidEdits(page)
  for (const slowRead of [false, true]) {
    await page.evaluate(slowRead => {
      if (!window.originalFileText) window.originalFileText = File.prototype.text
      File.prototype.text = slowRead ? function () {
        return new Promise(resolve => { window.releaseFileRead = () => resolve(window.originalFileText.call(this)) })
      } : window.originalFileText
    }, slowRead)
    const waitForValidation = paused()
    const validationStarted = paused()
    const waitForImportSave = paused()
    const importSaveStarted = paused()
    const before = await fs.readFile(active, "utf8")
    const imported = before.replace(/--primary: [^;]+;/, "--primary: #0066FF;")
    await page.route("**/api/validate", async route => {
      if (route.request().postDataJSON().kind === "edit") {
        validationStarted.release()
        await waitForValidation.wait
      }
      await route.continue()
    })
    await page.route("**/api/save", async route => {
      if (route.request().postDataJSON().kind === "import") {
        importSaveStarted.release()
        await waitForImportSave.wait
      }
      await route.continue()
    })
    await edit(page, "--primary", "#FF6600")
    await validationStarted.wait
    await importCss(page, imported)
    await ready(page, "pending")
    assert.equal(await field(page, "--primary").isDisabled(), true)
    assert.equal(await page.getByRole("button", { name: "Download" }).isEnabled(), true)
    const pendingFile = await download(page)
    assert.equal((await validate(page, pendingFile)).css, pendingFile)
    assert.equal(await fs.readFile(active, "utf8"), before)
    waitForValidation.release()
    if (slowRead) {
      await page.waitForFunction(() => getComputedStyle(document.querySelector('#sample-light [data-sample="primary"]')).backgroundColor === "rgb(255, 102, 0)")
      await page.evaluate(() => window.releaseFileRead())
    }
    await importSaveStarted.wait
    await expectStyle(primary(page), "background-color", "rgb(255, 102, 0)")
    assert.match(await fs.readFile(active, "utf8"), /--primary: #FF6600;/)
    await ready(page, "pending")
    waitForImportSave.release()
    await ready(page, "saved")
    await expectStyle(primary(page), "background-color", "rgb(0, 102, 255)")
    assert.match(await fs.readFile(active, "utf8"), /--primary: #0066FF;/)
    assert.equal(await field(page, "--primary").isEnabled(), true)
    await page.unroute("**/api/validate")
    await page.unroute("**/api/save")
  }
}

async function importFailures(browser) {
  const page = await browserPage(browser, url)
  const original = await fs.readFile(active, "utf8")
  const exported = await download(page)
  let saves = 0
  let validations = 0
  page.on("request", request => {
    if (request.url().endsWith("/api/save")) saves++
    if (request.url().endsWith("/api/validate")) validations++
  })
  const retained = async (disk = original) => {
    assert.equal(await fs.readFile(active, "utf8"), disk)
    assert.equal(await download(page), exported)
    await expectStyle(primary(page), "background-color", "rgb(0, 102, 255)")
    await expectStyle(primary(page, "dark"), "background-color", "rgb(17, 17, 17)")
  }
  const invalid = [
    [exported.replace(/(\.dark \{[\s\S]*?)--primary:[^;]+;/, "$1"), /--primary.*missing required declaration/],
    [exported.replace("--primary: #0066FF;", "--primary: #FG6600;"), /--primary.*#FG6600/],
    [exported.replace("--primary: #0066FF;", "--primary: #0066FF; --primary: #FF6600;"), /--primary.*duplicate declaration/],
    [exported.replace("var(--font-sans)", "var(--missing-font)"), /--font-heading.*--missing-font/],
    ['@import "other.css";\n' + exported, /incompatible theme rule @import/],
  ]
  for (const [css, error] of invalid) {
    await importCss(page, css)
    await ready(page, "invalid")
    assert.equal(await page.locator("#save-state").innerText(), "Import failed")
    assert.match(await page.locator("#theme-feedback").innerText(), error)
    await retained()
  }
  assert.equal(saves, 0)
  assert.equal(validations, invalid.length)
  await page.evaluate(() => {
    window.originalFileText = File.prototype.text
    File.prototype.text = () => Promise.reject(Error("Test file reading failure"))
  })
  const different = exported.replace("--primary: #0066FF;", "--primary: #DE2194;")
  await importCss(page, different)
  await ready(page, "invalid")
  assert.match(await page.locator("#theme-feedback").innerText(), /Could not read the uploaded CSS/)
  await retained()
  assert.equal(validations, invalid.length)
  await page.evaluate(() => { File.prototype.text = window.originalFileText })
  const mode = (await fs.stat(active)).mode
  await fs.chmod(active, 0o440)
  try {
    await importCss(page, different)
    await ready(page, "unsaved")
    assert.match(await page.locator("#theme-feedback").innerText(), /theme\.css is not writable/)
    await retained()
  } finally {
    await fs.chmod(active, mode)
  }
  const intervening = original.replace("--primary: #0066FF;", "--primary: #111111;")
  await fs.writeFile(active, intervening)
  await importCss(page, exported)
  await ready(page, "conflict")
  assert.match(await page.locator("#theme-feedback").innerText(), /changed on disk/)
  const savedBefore = saves
  const validatedBefore = validations
  assert.equal(await page.getByRole("button", { name: "Upload" }).isDisabled(), true)
  await importCss(page, different)
  await retained(intervening)
  assert.equal(saves, savedBefore)
  assert.equal(validations, validatedBefore)
  await ready(page, "conflict")
  await page.getByRole("button", { name: "Reload" }).click()
  await ready(page, "saved")
  await expectStyle(primary(page), "background-color", "rgb(17, 17, 17)")
  assert.equal(await page.getByRole("button", { name: "Upload" }).isEnabled(), true)
  await importCss(page, exported)
  await ready(page, "saved")
  await expectStyle(primary(page), "background-color", "rgb(0, 102, 255)")
  assert.equal(await fs.readFile(active, "utf8"), exported)
}

async function dogfood(browser) {
  const page = await browserPage(browser, url)
  const light = preview(page)
  const original = await fs.readFile(active, "utf8")
  const [radiusControl, primaryButton] = [field(page, "--radius"), primary(page)]
  assert.equal(await radiusControl.inputValue(), "16px")
  await expectStyle(primaryButton, "border-radius", "16px")
  await expectStyle(primaryButton, "background-color", "rgb(17, 17, 17)")
  const outline = light.locator('[data-recipe="button:outline"]')
  assert.equal(await cssValue(outline, "border-top-width"), "1px")
  assert.equal(await cssValue(light.locator("[data-save-settings]:disabled"), "opacity"), "0.5")
  const group = page.locator('details[data-group="Light palette"]')
  assert.equal(await group.evaluate(node => node.open), true)
  await group.locator(":scope > summary").click()
  assert.equal(await field(page, "--primary").isVisible(), false)
  await group.locator(":scope > summary").click()
  let writes = 0
  page.on("request", request => { if (request.url().endsWith("/api/save")) writes++ })
  await edit(page, "--primary", "#FG6600")
  await ready(page, "invalid")
  assert.match(await page.locator("#theme-feedback").innerText(), /--primary/)
  await expectStyle(primaryButton, "background-color", "rgb(17, 17, 17)")
  assert.equal(await fs.readFile(active, "utf8"), original)
  assert.equal(writes, 0)
  await edit(page, "--primary", "#0066FF")
  await ready(page, "saved")
  await expectStyle(primaryButton, "background-color", "rgb(0, 102, 255)")
  await page.getByRole("button", { name: "Dark", exact: true }).click()
  await edit(page, "--primary", "#FF6600", ".dark")
  await ready(page, "saved")
  await expectStyle(primary(page, "dark"), "background-color", "rgb(255, 102, 0)")
  await primary(page, "dark").hover()
  await page.waitForFunction(() => /\/ 0\.8\)$/.test(getComputedStyle(document.querySelector('#sample-dark [data-sample="primary"]')).backgroundColor))
  assert.match(await cssValue(primary(page, "dark"), "background-color"), /^(?:color\(oklab |oklab\().+ \/ 0\.8\)$/)
  await page.keyboard.press("Tab")
  await primary(page, "dark").focus()
  await page.mouse.move(2, 2)
  await page.waitForFunction(() => /3px/.test(getComputedStyle(document.querySelector('#sample-dark [data-sample="primary"]')).boxShadow))
  const toggle = preview(page, "dark").getByRole("switch")
  assert.equal(await toggle.getAttribute("aria-checked"), "true")
  await toggle.click()
  assert.equal(await toggle.getAttribute("aria-checked"), "false")
  await page.getByRole("button", { name: "Edit light body font" }).click()
  const font = page.getByRole("dialog", { name: "Body font" })
  await font.getByRole("textbox", { name: "Family" }).fill("Georgia, serif")
  await font.getByRole("textbox", { name: "Body weight" }).fill("550")
  await font.getByRole("combobox", { name: "Body alignment" }).selectOption("center")
  await font.getByRole("button", { name: "Done" }).click()
  await ready(page, "saved")
  for (const mode of ["light", "dark"]) {
    assert.equal(await cssValue(preview(page, mode), "font-family"), "Georgia, serif")
    assert.equal(await cssValue(preview(page, mode), "font-weight"), "550")
    assert.equal(await cssValue(preview(page, mode), "text-align"), "center")
    assert.equal(await cssValue(preview(page, mode).locator('[data-level="title"]'), "font-family"), "Georgia, serif")
  }
  const divider = page.getByRole("separator", { name: "Resize theme controls" })
  const position = await divider.boundingBox()
  await page.mouse.move(position.x + position.width / 2, position.y + 120)
  await page.mouse.down()
  await page.mouse.move(position.x + 185, position.y + 120, { steps: 6 })
  await page.mouse.up()
  assert.ok((await divider.boundingBox()).x > position.x + 100)
  await divider.press("ArrowLeft")
  const desktop = await divider.getAttribute("aria-valuenow")
  assert.ok(Number(desktop) > 400)
  await page.setViewportSize({ width: 390, height: 850 })
  await page.waitForFunction(() => document.getElementById("pane-divider").getAttribute("aria-orientation") === "horizontal")
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 390)
  await divider.press("ArrowDown")
  assert.equal(await divider.getAttribute("aria-valuenow"), "368")
  await page.setViewportSize({ width: 1440, height: 900 })
  await page.reload()
  await ready(page, "saved")
  await expectStyle(primary(page), "background-color", "rgb(0, 102, 255)")
  assert.equal(await cssValue(light, "font-family"), "Georgia, serif")
  const exported = await download(page)
  const before = await fs.readFile(active, "utf8")
  assert.equal(exported, before)
  const other = await browserPage(browser, targetUrl)
  await importCss(other, exported)
  await ready(other, "saved")
  assert.equal(await fs.readFile(target, "utf8"), exported)
  await other.reload()
  await ready(other, "saved")
  assert.equal(await control(other, "--studio-inset", "@theme").getAttribute("data-type"), "length")
  assert.equal(await field(other, "--studio-inset", "@theme").inputValue(), "22px")
  await expectStyle(primary(other), "background-color", "rgb(0, 102, 255)")
  await expectStyle(primary(other, "dark"), "background-color", "rgb(255, 102, 0)")
  assert.equal(await cssValue(preview(other), "font-family"), "Georgia, serif")
  assert.match(await fs.readFile(target, "utf8"), /--studio-inset: 22px;/)
  assert.equal(await fs.readFile(active, "utf8"), before)
  if (process.env.SDD_EDITOR_SCREENSHOT) await page.screenshot({ path: process.env.SDD_EDITOR_SCREENSHOT })
}

async function installed(browser) {
  const upgraded = await browserPage(browser, targetUrl)
  const original = await fs.readFile(target, "utf8")
  const sourceBytes = await fs.readFile(active, "utf8")
  const legacy = { light: "rgb(255, 102, 0)", dark: "rgba(0, 102, 255, 0.9)", weight: "640", radius: "16px", inset: "22px" }
  const imported = { light: "rgb(0, 102, 255)", dark: "rgb(255, 102, 0)", weight: "680", radius: "20px", inset: "28px" }
  async function checkEditor(values) {
    await expectStyle(primary(upgraded), "background-color", values.light)
    await expectStyle(primary(upgraded, "dark"), "background-color", values.dark)
    assert.equal(await cssValue(primary(upgraded), "font-family"), "Georgia, serif")
    assert.equal(await cssValue(upgraded.locator('#sample-light [data-level="title"]'), "font-family"), "Georgia, serif")
    assert.equal(await cssValue(primary(upgraded), "font-weight"), values.weight)
    assert.equal(await cssValue(primary(upgraded), "border-radius"), values.radius)
    assert.equal(await field(upgraded, "--studio-inset", "@theme").inputValue(), values.inset)
    assert.equal(await control(upgraded, "--studio-inset", "@theme").getAttribute("data-type"), "length")
    assert.equal(await cssValue(preview(upgraded), "--studio-inset"), values.inset)
  }
  const appUrl = process.argv[7]
  async function checkApp(values) {
    const routes = [
      ["product-list/thumbnail-table", "Add product"],
      ["product-detail/product-information-and-stock", "Edit product"],
    ]
    const app = await browser.newPage()
    app.setDefaultTimeout(25000)
    await app.addInitScript(() => { localStorage.setItem("theme", localStorage.getItem("theme") ?? "light") })
    for (const [mode, color] of [["light", values.light], ["dark", values.dark]]) {
      for (const [route, button] of routes) {
        const address = `${appUrl}/gallery/admin/ecommerce/${route}`
        await app.goto(address, { waitUntil: "domcontentloaded", timeout: 50000 })
        if (mode === "dark") {
          await app.evaluate(() => { localStorage.setItem("theme", "dark") })
          await app.reload({ waitUntil: "domcontentloaded" })
          await app.waitForFunction(() => document.documentElement.classList.contains("dark"))
        }
        const action = app.getByRole("button", { name: button, exact: true })
        await action.waitFor()
        // A live stylesheet rebuild can complete after the first page response.
        for (let reloads = 0; reloads < 3 && await cssValue(action, "background-color") !== color; reloads++) {
          await app.reload({ waitUntil: "domcontentloaded" })
        }
        await expectStyle(action, "background-color", color)
        assert.equal(await cssValue(action, "font-family"), "Georgia, serif")
        assert.equal(await cssValue(action, "font-weight"), values.weight)
        assert.equal(await cssValue(action, "border-radius"), values.radius)
        assert.equal(await cssValue(action, "--studio-inset"), values.inset)
        assert.ok(await app.locator("html").getAttribute("data-font-provider"))
      }
    }
    await app.close()
  }
  await checkEditor(legacy)
  await checkApp(legacy)
  assert.equal(await fs.readFile(target, "utf8"), original)
  const other = await browserPage(browser, url)
  const exported = await download(other)
  assert.equal(exported, sourceBytes)
  await importCss(upgraded, exported)
  await ready(upgraded, "saved")
  assert.equal(await fs.readFile(target, "utf8"), exported)
  await upgraded.reload()
  await ready(upgraded, "saved")
  await checkEditor(imported)
  await checkApp(imported)
  assert.equal(await fs.readFile(active, "utf8"), sourceBytes)
}

async function previewCoverage(browser) {
  const page = await browserPage(browser, url)
  const showMode = name => page.getByRole("button", { name, exact: true }).click()
  const showSection = name => page.getByRole("button", { name, exact: true }).click()
  const accent = mode => preview(page, mode).locator('[data-sample="accent"]')
  const token = (mode, key) => preview(page, mode).locator(`[data-reference-token="${key}"]`)
  const specimen = (mode, key) => token(mode, key).locator("[data-token-specimen]")

  assert.ok(await accent("light").isVisible(), "Accent text is persistently visible on its background at open")
  await expectStyle(primary(page), "border-radius", "16px")
  await expectStyle(accent("light"), "background-color", "rgb(221, 245, 204)")
  await expectStyle(accent("light"), "color", "rgb(29, 61, 37)")
  await showMode("Dark")
  assert.ok(await accent("dark").isVisible())
  await expectStyle(accent("dark"), "background-color", "rgb(83, 59, 118)")
  await expectStyle(accent("dark"), "color", "rgb(249, 229, 255)")

  for (const [mode, name, scope, background, foreground] of [
    ["dark", "Dark", ".dark", ["#6D384C", "rgb(109, 56, 76)"], ["#FFF6D6", "rgb(255, 246, 214)"]],
    ["light", "Light", ":root", ["#BCD8E3", "rgb(188, 216, 227)"], ["#263E51", "rgb(38, 62, 81)"]],
  ]) {
    await showMode(name)
    await edit(page, "--accent", background[0], scope)
    await ready(page, "saved")
    await edit(page, "--accent-foreground", foreground[0], scope)
    await ready(page, "saved")
    await expectStyle(accent(mode), "background-color", background[1])
    await expectStyle(accent(mode), "color", foreground[1])
  }
  await expectStyle(accent("dark"), "background-color", "rgb(109, 56, 76)")
  await expectStyle(accent("dark"), "color", "rgb(255, 246, 214)")

  const light = preview(page)
  const sidebar = light.getByRole("navigation", { name: "Workspace" })
  assert.match(await sidebar.locator('[aria-current="true"]').innerText(), /Overview/)
  const tabs = light.getByRole("tablist", { name: "Report status" })
  await tabs.getByRole("tab", { name: "Scheduled" }).click()
  assert.match(await light.getByRole("tabpanel").innerText(), /Weekly digest/)
  await tabs.getByRole("tab", { name: "Scheduled" }).press("ArrowLeft")
  assert.equal(await tabs.getByRole("tab", { name: "All reports" }).getAttribute("aria-selected"), "true")
  await showSection("Components & states")
  const components = light.locator('[data-preview-section="components"]')
  assert.ok(await components.isVisible())
  await expectStyle(components.getByRole("button", { name: "Outline" }), "border-top-color", "rgb(170, 187, 204)")
  const primaryState = components.getByRole("button", { name: "Primary", exact: true })
  const normal = await cssValue(primaryState, "background-color")
  await primaryState.hover()
  await page.waitForFunction(() => /\/ 0\.8\)$/.test(getComputedStyle(document.querySelector('#sample-light [data-sample="state-primary"]')).backgroundColor))
  assert.notEqual(await cssValue(primaryState, "background-color"), normal)
  await primaryState.press("Tab")
  await primaryState.focus()
  await page.waitForFunction(() => / 0px 0px 0px 3px(?:,|$)/.test(getComputedStyle(document.querySelector('#sample-light [data-sample="state-primary"]')).boxShadow))
  await expectStyle(primaryState, "outline-style", "none")
  assert.ok(await components.getByRole("button", { name: "Disabled" }).isDisabled())
  assert.equal(await components.getByRole("textbox", { name: "Invalid email" }).getAttribute("aria-invalid"), "true")
  await components.getByRole("button", { name: "Report actions" }).click()
  assert.ok(await components.getByText("Duplicate report", { exact: true }).isVisible())
  await page.keyboard.press("Escape")
  assert.equal(await components.getByText("Duplicate report", { exact: true }).isVisible(), false)
  const checkbox = components.getByRole("checkbox", { name: "Include archived reports" })
  await checkbox.click()
  assert.equal(await checkbox.getAttribute("aria-checked"), "true")
  await edit(page, "--accent", "#C9DFE5")
  await ready(page, "saved")
  assert.equal(await checkbox.getAttribute("aria-checked"), "true")
  assert.ok(await components.isVisible())

  await showSection("Theme reference")
  for (const [mode, name] of [["light", "Light"], ["dark", "Dark"]]) {
    await showMode(name)
    const expected = await page.locator(".token-control").evaluateAll((controls, scheme) =>
      [...new Set(controls.filter(control => control.dataset.scope !== ".dark" || scheme === "dark").map(control => control.dataset.key))].sort(), mode)
    const rows = preview(page, mode).locator("[data-reference-token]")
    assert.deepEqual(await rows.evaluateAll(items => items.map(item => item.dataset.referenceToken).sort()), expected)
    assert.deepEqual(await rows.evaluateAll(items => [...new Set(items.map(item => item.dataset.type))].sort()),
      ["alignment", "color", "font-family", "length", "number", "shadow"])
    assert.match(await token(mode, "--studio-tint").innerText(), /var\(--accent\)/)
    await expectStyle(specimen(mode, "--studio-tint"), "background-color", mode === "light" ? "rgb(201, 223, 229)" : "rgb(109, 56, 76)")
    await expectStyle(specimen(mode, "--opacity-20"), "opacity", "0.2")
    await expectStyle(specimen(mode, "--studio-face"), "font-family", "Georgia, serif")
    await expectStyle(specimen(mode, "--studio-align"), "text-align", "center")
    await expectStyle(specimen(mode, "--studio-shadow"), "box-shadow", "rgba(0, 0, 0, 0.5) 0px 2px 6px 0px")
    await expectStyle(specimen(mode, "--studio-weight"), "font-weight", "650")
  }
  await edit(page, "--studio-inset", "26px", "@theme")
  await ready(page, "saved")
  await expectStyle(specimen("dark", "--studio-inset"), "width", "26px")
  assert.match(await token("dark", "--studio-inset").innerText(), /26px/)
  assert.equal(await token("light", "--studio-dark-only").count(), 0)
  assert.equal(await token("dark", "--studio-dark-only").count(), 1)
  const search = preview(page, "dark").getByRole("searchbox", { name: "Filter tokens" })
  await search.fill("studio-dark-only")
  assert.ok(await token("dark", "--studio-dark-only").isVisible())
  assert.equal(await token("dark", "--accent").isVisible(), false)
  await search.fill("no-such-token")
  assert.ok(await preview(page, "dark").getByText("No matching tokens.").isVisible())
  await search.clear()

  await page.setViewportSize({ width: 390, height: 850 })
  await page.getByRole("separator", { name: "Resize theme controls" }).press("ArrowDown")
  for (const name of ["Workspace", "Components & states", "Theme reference"]) {
    await showSection(name)
    const widths = await page.locator(".preview").evaluate(pane => [pane.scrollWidth, pane.clientWidth])
    assert.deepEqual(widths, [widths[1], widths[1]], `${name} fits the narrow preview pane`)
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 390)
  }
  const saved = await fs.readFile(active, "utf8")
  assert.match(saved, /--accent: #C9DFE5;/)
  assert.match(saved, /--accent-foreground: #FFF6D6;/)
  await page.reload()
  await ready(page, "saved")
  await expectStyle(accent("light"), "background-color", "rgb(201, 223, 229)")
}

async function main() {
  const browser = await chromium.launch({ executablePath: process.env.SDD_EDITOR_CHROMIUM, headless: true })
  try {
    const checks = { empty, export: exports, draft: drafts, "import-order": importOrder, "import-failures": importFailures, dogfood, installed, "preview-coverage": previewCoverage }
    await checks[scenario](browser)
  } finally {
    await browser.close()
  }
}

main().catch(error => { console.error(error); process.exitCode = 1 })
