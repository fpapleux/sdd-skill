import { readFileSync } from "node:fs"
import postcss from "postcss"

const profile = postcss.parse(readFileSync(new URL("../design/theme.css", import.meta.url), "utf8"))
const owned = new Set()
profile.walkDecls((decl) => owned.add(decode(decl.prop)))
const cssWide = /^(?:inherit|initial|revert|revert-layer|unset)$/i
const systemColors = /^(?:Canvas|CanvasText|LinkText|VisitedText|ActiveText|ButtonFace|ButtonText|ButtonBorder|Field|FieldText|Highlight|HighlightText|SelectedItem|SelectedItemText|Mark|MarkText|GrayText|AccentColor|AccentColorText)$/i
const intrinsic = /^(?:0(?:[a-z%]+)?|auto|none|fit-content|max-content|min-content|stretch|normal|currentColor|transparent)$/i
const size = /^(?:min-|max-)?(?:width|height|inline-size|block-size)$/
const spacing = /^(?:padding|margin|gap|row-gap|column-gap)(?:-|$)/
const appearance = /^(?:[\w-]*color$|background(?:-|$)|border(?:-|$)|outline(?:-|$)|(?:box|text)-shadow$|font(?:-|$)|text-align$|text-decoration(?:-|$)|line-height$|letter-spacing$|fill(?:-|$)|stroke(?:-|$)|(?:stop|flood)-color$|opacity$|filter$|backdrop-filter$|rx$|ry$)/
const keyAliases = [
  ["--color-", ""], ["--radius-", "--corner-"], ["--text-", "--size-"],
  ["--font-weight-", "--weight-"], ["--tracking-", "--letterspace-"], ["--leading-", "--line-"],
  ["--container-", "--measure-"],
]

export function decode(value) {
  return value.replace(/\\(?:([\da-f]{1,6})(?:\r\n|[ \t\r\n\f])?|([^\n\r\f]))/gi, (_, hex, char) => {
    if (!hex) return char
    const code = Number.parseInt(hex, 16)
    return code && code <= 0x10ffff && !(code >= 0xd800 && code <= 0xdfff) ? String.fromCodePoint(code) : "\ufffd"
  })
}

function targetOf(key) {
  if (key === "--spacing") return "--space-unit"
  if (key === "--default-font-family") return "--font-sans"
  if (key === "--default-mono-font-family") return "--font-mono"
  if (key === "--blur-xs") return "--backdrop-blur"
  if (key.startsWith("--text-") && key.endsWith("--line-height")) {
    const target = key.replace(/^--text-/, "--size-line-").replace(/--line-height$/, "")
    return owned.has(target) ? target : "--line-none"
  }
  for (const [prefix, target] of keyAliases) {
    if (key.startsWith(prefix)) return target ? target + key.slice(prefix.length) : "--" + key.slice(prefix.length)
  }
  return key
}

function token(key) {
  return owned.has(key) || owned.has(targetOf(key))
}

export function namespaceMapping(property, value) {
  const target = targetOf(property)
  return owned.has(target) && value === `var(${target})`
}

// These names are introduced by component state or aliases that are narrowly
// documented in UI-RULES.md. They do not define new project palette values.
const variables = {
  "components/ui/accordion.tsx": /^--accordion-panel-height$/,
  "components/ui/calendar.tsx": /^--cell-(size|radius)$/,
  "components/ui/card.tsx": /^--card-spacing$/,
  "components/ui/chart.tsx": /^--series-indicator-(fill|border)$/,
  "components/ui/combobox.tsx": /^--(?:anchor-width|available-height|available-width)$/,
  "components/ui/context-menu.tsx": /^--(?:available-height|anchor-width|transform-origin)$/,
  "components/ui/drawer.tsx": /^--(?:drawer-[\w-]+|stack-[\w-]+|bleed|peek|nested-drawers)$/,
  "components/ui/dropdown-menu.tsx": /^--(?:available-height|anchor-width|transform-origin)$/,
  "components/ui/hover-card.tsx": /^--(?:available-height|anchor-width|transform-origin)$/,
  "components/ui/menubar.tsx": /^--(?:available-height|anchor-width|transform-origin)$/,
  "components/ui/navigation-menu.tsx": /^--(?:positioner-[\w-]+|popup-[\w-]+|available-width|transform-origin)$/,
  "components/ui/popover.tsx": /^--(?:available-height|anchor-width|transform-origin)$/,
  "components/ui/select.tsx": /^--(?:available-height|anchor-width|transform-origin)$/,
  "components/ui/sidebar.tsx": /^--(?:sidebar-width|sidebar-width-icon|skeleton-width)$/,
  "components/ui/toast.tsx": /^--(?:toast-[\w-]+|gap|height|offset-y|peek|scale|shrink)$/,
  "components/ui/toggle-group.tsx": /^--gap$/,
  "components/ui/trace.tsx": /^--collapsible-panel-height$/,
  "app/gallery/_demos/display.tsx": /^--color-visits$/,
  "app/gallery/templates/dashboard/visits-chart.tsx": /^--color-visits$/,
  "components/blocks/admin/shared/comparison-chart-card/index.tsx": /^--color-(?:current|previous)$/,
  "components/blocks/admin/shared/metric-card/index.tsx": /^--color-value$/,
  "components/ui/tooltip.tsx": /^--(?:available-height|anchor-width|transform-origin)$/,
}

const dimension = /(?<![\w.-])[+-]?(?:\d*\.\d+|\d+)(?:px|c[hmq]|rem|em|lh|[sld]?v[hw]|cm|mm|pt|in)\b/i
const literalPaint = /#[\da-f]+\b|\b(?:rgba?|hsla?|hwb|lab|lch|oklab|oklch|color|url|src)\(/i
const paintKeywords = new Set("color-mix linear-gradient radial-gradient conic-gradient repeating-linear-gradient repeating-radial-gradient repeating-conic-gradient in oklab oklch lab lch srgb linear srgb-linear hsl hwb xyz xyz-d50 xyz-d65 display-p3 a98-rgb prophoto-rgb rec2020 longer shorter increasing decreasing hue to left right top bottom circle ellipse closest-side farthest-side closest-corner farthest-corner at center transparent currentcolor solid dashed dotted double no-repeat repeat repeat-x repeat-y border-box padding-box content-box scroll fixed local auto cover contain calc min max clamp inset none".split(" "))
const structuralPercentage = /^(?:0|(?:\d*\.\d+|\d+)%)$/
const visualKeywords = /^(?:solid|dashed|dotted|double|hidden|collapse|separate|underline|line-through|overline|antialiased|transparent|currentcolor|none)$/i

function knownVariable(key, file) {
  return token(key) || !!variables[file]?.test(key)
}

function fromTokens(value, file, property) {
  const refs = [...value.matchAll(/var\(\s*(--[\w-]+)\s*(?:,([^()]*))?\)/gi)]
  if (refs.some(([, key, fallback]) => !knownVariable(key, file) ||
      (fallback != null && !intrinsic.test(fallback.trim()) && !cssWide.test(fallback.trim())))) return false
  let rest = value.replace(/var\(\s*--[\w-]+\s*(?:,[^()]*)?\)/gi, "")
  // --spacing() is Tailwind's arithmetic on the theme's spacing unit.
  const usesScale = /--spacing\(/.test(rest)
  if (usesScale) rest = rest.replaceAll("--spacing(", "calc(")
  if (!refs.length && !usesScale || literalPaint.test(rest)) return false
  if (dimension.test(rest.replace(/(?<![\w.-])0(?:px|rem|em)\b/g, "0"))) return false
  if (property === "font-family" && /[^\s,]/.test(rest)) return false
  if (/^(?:[\w-]*color|background(?:-[a-z]+)?|border(?:-[a-z]+)*|box-shadow|text-shadow|fill|stroke|outline)$/.test(property)) {
    const words = rest.replace(/-?\d+(?:\.\d+)?(?:%|[a-z]+)?(?=[),\s]|$)/gi, "")
      .toLowerCase().match(/[a-z][a-z-]*/g) ?? []
    if (words.some((word) => !paintKeywords.has(word))) return false
  }
  if (/^(?:opacity|fill-opacity|stroke-opacity|font-weight|line-height)$/.test(property)
      && !/^\s*(?:calc\(|min\(|max\(|clamp\(|$)/.test(rest)) return false
  return true
}

export function declarationProblem(rawProperty, rawValue, file, mapping = false) {
  const prop = decode(rawProperty)
  const value = typeof rawValue === "string" ? decode(rawValue).replace(/\/\*[\s\S]*?\*\//g, " ").trim() : String(rawValue)
  if (mapping && namespaceMapping(prop, value)) return
  if (prop.startsWith("--") && token(prop)) return `theme-owned ${prop}: ${value}`
  if (!(prop.startsWith("--") || appearance.test(prop) || size.test(prop) || spacing.test(prop))) return
  if (valueExceptions(file, prop, value)) return
  if (intrinsic.test(value) || cssWide.test(value) || systemColors.test(value) || visualKeywords.test(value)) return
  if (size.test(prop) && structuralPercentage.test(value)) return
  if (/^(?:border-collapse|border-style|font-style|text-decoration-line)$/.test(prop) && /^(?:italic|oblique|normal|solid|dashed|dotted|underline|line-through|collapse|separate)$/.test(value)) return
  // @font-face provides resources; it does not select the active family.
  if (fromTokens(value, file, prop)) return
  return `${prop}: ${value}`
}

function valueExceptions(file, prop, value) {
  if (file === "components/ui/chart.tsx") {
    return /^(?:background-color|--series-indicator-fill|--series-indicator-border)$/.test(prop) && value === "chart series token"
  }
  if (file === "components/ui/sidebar.tsx") {
    return prop === "--skeleton-width" && value === "skeleton percentage"
  }
  if (file === "components/ui/aspect-ratio.tsx" && prop === "--ratio" && value === "ratio") return true
  if (file === "components/ui/toggle-group.tsx") {
    return prop === "--gap" && value === "spacing"
  }
  if (file === "components/blocks/admin/shared/slide-navigator-and-stage/index.tsx") {
    return prop === "text-align" && value === "alignment"
  }
  return false
}

/** Split on top-level separators, keeping selector, arbitrary value and modifier nesting intact. */
export function split(value, separator) {
  const result = []
  let depth = 0, quote = "", start = 0
  for (let i = 0; i < value.length; i++) {
    const c = value[i]
    if (c === "\\") { i++; continue }
    if (quote) {
      if (c === quote) quote = ""
      continue
    }
    if (c === "'" || c === '"') { quote = c; continue }
    if (c === "[" || c === "(") depth++
    if (c === "]" || c === ")") depth--
    if (depth <= 0 && (c === separator || separator === " " && /\s/.test(c))) {
      result.push(value.slice(start, i))
      start = i + 1
    }
  }
  result.push(value.slice(start))
  return result
}

const paint = /^(?:bg|text|border(?:-[tblryxeis])?|ring(?:-offset)?|outline|decoration|divide|fill|stroke|accent|caret|placeholder|from|via|to)$/
const geometry = /^(?:p[trblyxes]?|m[trblyxes]?|gap(?:-[xy])?|space-[xy]|(?:min-|max-)?[wh]|size|basis|rounded(?:-[tblrxysest]{1,2})?|underline-offset)$/
const palette = /^(?:black|white|slate|gray|zinc|neutral|stone|red|orange|amber|yellow|lime|green|emerald|teal|cyan|sky|blue|indigo|violet|purple|fuchsia|pink|rose)(?:-\d+)?$/
const appearanceUtilities = /^(?:font|leading|tracking|shadow|inset-shadow|drop-shadow|opacity|blur|backdrop-blur)$/
const lengthZero = /^(?:0|100)$/

function arbitraryValue(raw) {
  if (raw.startsWith("[") && raw.endsWith("]")) return decode(raw.slice(1, -1)).replace(/(?<!\\)_/g, " ")
  if (raw.startsWith("(") && raw.endsWith(")")) {
    const key = raw.slice(1, -1).split(":").at(-1)
    if (key.startsWith("--")) return `var(${decode(key)})`
  }
}

function arbitraryAllowed(name, value, file) {
  const source = value.replace(/^(?:color|length|number|family-name|size):\s*/, "")
  if (intrinsic.test(source) || systemColors.test(source) || cssWide.test(source)) return true
  if (/^(?:w|h|min-[wh]|max-[wh]|size|basis)$/.test(name) &&
      /^(?:\d+%|1lh|\d+ch)$/.test(source)) return true
  if (file === "components/ui/drawer.tsx" && name === "opacity" && (source.startsWith("max(var(--drawer-") || source === "0.9999")) return true
  return fromTokens(source, file, name === "opacity" ? "opacity" : "")
}

const buttonPaint = /^(?:background(?:-|$)|(?:border|outline)(?:-|$)|(?:box|text)-shadow$|[\w-]*color$|fill(?:-|$)|stroke(?:-|$)|opacity$|filter$)/

export function defaultButtonProperty(property) {
  return buttonPaint.test(decode(property))
}

export function defaultButtonClasses(value) {
  return split(value, " ").filter((raw) => {
    const utility = decode(split(raw, ":").at(-1)).replace(/^!?-?|!$/g, "")
    if (utility.startsWith("[") && utility.endsWith("]")) {
      return defaultButtonProperty(split(utility.slice(1, -1), ":")[0])
    }
    return /^(?:bg-(?!clip-|origin-)|(?:border|ring|outline|shadow|fill|stroke|opacity)(?:-|$))/.test(utility) ||
      /^text-(?!xs$|sm$|base$|[2-9]?xl$|lg$|left$|right$|start$|end$|center$|justify$|ellipsis$|wrap$|nowrap$|balance$|pretty$)/.test(utility)
  })
}

function classProblem(raw, file, explicit) {
  const utility = decode(split(raw, ":").at(-1)).replace(/^!?-?|!$/g, "")
  if (!utility) return
  if (utility.startsWith("[") && utility.endsWith("]")) {
    const [property, ...args] = split(utility.slice(1, -1), ":")
    const value = args.join(":").replaceAll("_", " ")
    if (!value) return
    if (runtimeClassProperty(file, property, value)) return
    if (declarationProblem(property, value, file)) return raw
    return
  }
  const [unmodified, modifier] = split(utility, "/")
  if (/^(?:bg|from|via|to|text|border|ring|outline|fill|stroke|decoration|accent|caret|placeholder|divide)-/.test(unmodified) &&
      modifier && !/^(?:relaxed|normal|snug|tight|none)$/.test(modifier)) {
    const value = arbitraryValue(modifier)
    if (!value || !fromTokens(value, file, "opacity")) return raw
  }
  const arbitrary = unmodified.match(/^([\w-]+?)-(\[.*\]|\(.*\))$/s)
  if (arbitrary) {
    const [, name, rawValue] = arbitrary
    if (paint.test(name) || geometry.test(name) || appearanceUtilities.test(name) ||
        /^(?:text-shadow|ring-offset|outline-offset|border-spacing)$/.test(name)) {
      if (!arbitraryAllowed(name, arbitraryValue(rawValue) ?? "", file)) return raw
    }
    return
  }
  if (/^(?:border(?:-[tblryxeis])?|ring(?:-offset)?|outline)(?:-[1-9]\d*)?$/.test(unmodified)) {
    if (explicit || /-\d+$/.test(unmodified)) return raw
    return
  }
  const tone = unmodified.match(/^(?:bg|text|border(?:-[tblryxeis])?|ring|outline|fill|stroke|from|via|to|decorate|decoration|accent|caret|placeholder|divide|shadow|inset-shadow|drop-shadow)-(.+)$/)
  if (tone && palette.test(tone[1])) return raw
  const numeric = unmodified.match(/^(font|opacity|leading|tracking|stroke|rounded|shadow|underline-offset)-(\d+(?:\.\d+)?)$/)
  if (numeric && !(numeric[1] === "opacity" && lengthZero.test(numeric[2]))) return raw
  if (/^space-[xy]-/.test(unmodified)) return raw
  if (/^(?:[hw]|min-[hw]|max-[hw]|p[trblyxes]?|m[trblyxes]?|gap(?:-[xy])?|translate-[xy])-px$/.test(unmodified)) return raw
}

function runtimeClassProperty(file, prop, value) {
  if (owned.has(prop)) return false
  if (file === "components/ui/drawer.tsx" && /^--(?:drawer-content-[\w-]+|drawer-overlay-min-opacity|stack-step|closed-transform|translate-[xy])$/.test(prop)) {
    return /^(?:100dvh|0\.5|0\.05|75%|24rem|calc\(100dvh-6rem\)|(?:translate3d|calc)\(.*--drawer-.*\))$/.test(value)
  }
  if (file === "components/ui/toast.tsx" && /^--(?:height|offset-y|scale|shrink)$/.test(prop)) {
    return /^(?:var\(--toast-|calc\().*\)$/.test(value)
  }
  return false
}

export function classProblems(value, file, explicit = true) {
  return split(value, " ").flatMap((raw) => {
    const problem = classProblem(raw, file, explicit)
    return problem ? [problem] : []
  })
}

export const themeHint = "Use a value or a derived scale from design/theme.css."
