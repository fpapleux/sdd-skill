/* eslint-disable @typescript-eslint/no-require-imports -- Next loads this PostCSS plugin through require(). */
const { readFileSync } = require("node:fs")
const { dirname, resolve } = require("node:path")
const { parse, rule } = require("postcss")

function identifier(value) {
  return value.replace(/\\(?:([\da-f]{1,6})(?:\r\n|[ \t\r\n\f])?|([^\n\r\f]))/gi, (_, hex, char) => {
    if (!hex) return char
    const code = Number.parseInt(hex, 16)
    return code && code <= 0x10ffff && !(code >= 0xd800 && code <= 0xdfff) ? String.fromCodePoint(code) : "\ufffd"
  })
}

// Shared defaults and inherited aliases need to be evaluated on the element
// that owns the palette. CSS inherits the computed value of a custom property.
module.exports = () => ({
  postcssPlugin: "sdd-theme-scopes",
  Once(root, { result }) {
    // The local Next adapter imports this profile; omit unrelated stylesheets.
    root.walkAtRules("import", (at) => {
      if (!/^(["'])\.\.\/design\/theme\.css\1$/.test(at.params)) return
      const from = resolve(dirname(at.source.input.file), "../design/theme.css")
      const profile = parse(readFileSync(from, "utf8"), { from })
      const declarations = { "@theme": new Map(), ":root": new Map(), ".dark": new Map() }
      for (const block of profile.nodes) {
        if (block.type === "comment") continue
        const scope = block.type === "atrule" && identifier(block.name) === "theme" && !block.params
          ? "@theme" : identifier(block.selector ?? "")
        if (!Object.hasOwn(declarations, scope) || !block.nodes) {
          throw block.error("Only :root, .dark and @theme theme declaration blocks are allowed")
        }
        for (const decl of block.nodes) {
          if (decl.type === "comment") continue
          const key = identifier(decl.prop ?? "")
          if (decl.type !== "decl" || !/^--[a-zA-Z_][\w-]*$/.test(key) || decl.important) {
            throw decl.error("Theme blocks allow custom property declarations only")
          }
          if (declarations[scope].has(key)) throw decl.error(`Duplicate theme declaration ${key}`)
          declarations[scope].set(key, decl.clone({ prop: key }))
        }
      }
      const shared = [...declarations["@theme"], ...declarations[":root"]]
      for (const [selector, values] of [
        [":where(:root)", shared],
        [":where(.dark)", [...shared, ...declarations[".dark"]]],
      ]) {
        const effective = new Map(values)
        const scoped = rule({ selector })
        scoped.append(...[...effective.values()].map((decl) => decl.clone()))
        at.before(scoped)
      }
      result.messages.push({ type: "dependency", plugin: "sdd-theme-scopes", file: from })
      at.remove()
    })
  },
})
module.exports.postcss = true
