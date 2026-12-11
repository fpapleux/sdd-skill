#!/usr/bin/env node
// Embed the UI standard's stock recipes and compiled Tailwind utilities in the single editor page.
// Pass a copy of the app with its dependencies installed to run outside the release build.
const fs = require("node:fs")
const path = require("node:path")
const { createRequire } = require("node:module")

const app = path.resolve(process.argv[2] ?? path.join(__dirname, "../skill/sdd/ui/app"))
const dependencies = path.resolve(process.argv[3] ?? app)
const load = createRequire(path.join(dependencies, "package.json"))
const ts = load("typescript")
const { compile } = load("@tailwindcss/node")
const { transform } = load("lightningcss")
const { twMerge } = load("tailwind-merge")
const page = path.join(app, "design/theme-editor.html")

function source(relative) {
  const file = path.join(app, relative)
  return ts.createSourceFile(file, fs.readFileSync(file, "utf8"), ts.ScriptTarget.Latest, true, ts.ScriptKind.TSX)
}

function find(node, predicate) {
  if (predicate(node)) return node
  return ts.forEachChild(node, child => find(child, predicate))
}

function classes(file, slot) {
  const opening = find(file, node => (ts.isJsxOpeningElement(node) || ts.isJsxSelfClosingElement(node)) &&
    node.attributes.properties.some(attr => ts.isJsxAttribute(attr) && attr.name.getText() === "data-slot" && attr.initializer.text === slot))
  const attr = opening.attributes.properties.find(prop => ts.isJsxAttribute(prop) && prop.name.getText() === "className")
  if (ts.isStringLiteral(attr.initializer)) return attr.initializer.text
  return attr.initializer.expression.arguments.filter(ts.isStringLiteral).map(arg => arg.text).join(" ")
}

function property(object, name) {
  return object.properties.find(item => item.name.getText() === name).initializer
}

function variants(file, name, choices) {
  const call = find(file, node => ts.isVariableDeclaration(node) && node.name.getText() === `${name}Variants`).initializer
  const table = property(call.arguments[1], "variants")
  return [call.arguments[0].text, ...Object.entries(choices).map(([field, value]) => property(property(table, field), value).text)].join(" ")
}

function headingClasses(level) {
  const heading = source("components/layout/heading.tsx")
  const levels = find(heading, node => ts.isVariableDeclaration(node) && node.name.getText() === "levels").initializer.expression
  const attr = find(heading, node => ts.isJsxAttribute(node) && node.name.getText() === "className")
  const base = attr.initializer.expression.head.text
  return base + property(property(levels, level), "className").text
}

function recipe(spec) {
  const [slot, variant, size = "default"] = spec.split(":")
  if (slot === "heading") return headingClasses(variant)
  const component = slot.split("-")[0]
  const file = source(`components/ui/${component}.tsx`)
  if (slot === "button") return variants(file, slot, { variant, size })
  if (slot === "badge") return variants(file, slot, { variant })
  if (slot === "tabs-list") return variants(file, "tabsList", { variant })
  return classes(file, slot)
}

async function main() {
  let html = fs.readFileSync(page, "utf8").replace(/(<style id="stock-preview-css">)[\s\S]*?(<\/style>)/, "$1\n  $2")
  const template = /<template id="sample-template">([\s\S]*?)<\/template>/
  const expected = [...html.match(template)[1].matchAll(/data-recipe=/g)].length
  let bound = 0
  html = html.replace(/((?:data-preview-class="([^"]*)"\s+)?data-recipe="([\w:-]+)"\s+class=")[^"]*"/g,
    (_, start, extra, spec) => {
      bound++
      return `${start}${twMerge(recipe(spec), extra)}"`
    })
  if (!expected || expected !== bound) throw Error(`Bound ${bound} of ${expected} theme editor recipes`)
  const markup = html.match(template)[1]
  const candidates = [...markup.matchAll(/class="([^"]+)"/g)].flatMap(match => match[1].split(/\s+/))
  const globals = fs.readFileSync(path.join(app, "app/globals.css"), "utf8")
    .replace('@import "tailwindcss";', '@import "tailwindcss" source(none);')
    .replace('@import "../design/theme.css";', "")
  const compiler = await compile(globals, { base: dependencies, onDependency() {} })
  const css = transform({ filename: "theme-editor.css", code: Buffer.from(compiler.build(candidates)), minify: true }).code.toString()
  html = html.replace(/(<style id="stock-preview-css">)([\s\S]*?)(<\/style>)/, (_, start, __, end) => `${start}\n${css.trim()}\n  ${end}`)
  fs.writeFileSync(page, html)
}

main().catch(error => { console.error(error); process.exitCode = 1 })
