import { readdirSync, readFileSync } from "node:fs"
import { relative, resolve } from "node:path"
import { fileURLToPath } from "node:url"
import postcss from "postcss"
import { classProblems, declarationProblem, themeHint } from "./theme-policy.mjs"

const app = fileURLToPath(new URL("../", import.meta.url))
const ignored = new Set([".next", ".git", "build", "dist", "node_modules", "out", "coverage"])
let failures = 0

function report(rel, position, message) {
  console.error(`${rel}:${position.line}:${position.column} ${message}. ${themeHint}`)
  failures++
}

function audit(file) {
  const rel = relative(app, file).replaceAll("\\", "/")
  if (rel === "design/theme.css") return
  try {
    const css = postcss.parse(readFileSync(file, "utf8"), { from: file })
    css.walkDecls((decl) => {
      if (decl.parent.type === "atrule" && decl.parent.name === "font-face" &&
          /^(?:src|font-family|font-style|font-weight|font-stretch|font-display|unicode-range)$/.test(decl.prop)) return
      const mapping = rel === "app/globals.css" && decl.parent.type === "atrule" &&
        decl.parent.name === "theme" && decl.parent.params === "inline"
      const problem = declarationProblem(decl.prop, decl.value, rel, mapping)
      if (problem) report(rel, decl.source.start, problem)
    })
    css.walkAtRules("apply", (rule) => {
      for (const problem of classProblems(rule.params, rel)) report(rel, rule.source.start, problem)
    })
  } catch (error) {
    report(rel, { line: error.line ?? 1, column: error.column ?? 1 }, error.reason ?? error.message)
  }
}

function walk(dir) {
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    const path = resolve(dir, entry.name)
    if (entry.isDirectory() && !ignored.has(entry.name)) walk(path)
    if (entry.isFile() && entry.name.endsWith(".css")) audit(path)
  }
}

export function themeCssFailures() {
  failures = 0
  walk(app)
  return failures
}
