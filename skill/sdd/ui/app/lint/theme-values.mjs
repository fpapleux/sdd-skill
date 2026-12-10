import { relative } from "node:path"
import { classProblems, declarationProblem, defaultButtonClasses, defaultButtonProperty, themeHint } from "./theme-policy.mjs"

const attributes = /^(?:fill|stroke|strokeWidth|strokeOpacity|fillOpacity|stopColor|floodColor|strokeDasharray|color|fontSize|fontFamily|fontWeight|textAnchor|rx|ry)$/
const cssProperty = (name) => name.startsWith("--") ? name : name.replace(/[A-Z]/g, (c) => "-" + c.toLowerCase())
const unwrap = (node) => {
  while (node && ["JSXExpressionContainer", "TSAsExpression", "TSSatisfiesExpression", "TSNonNullExpression"].includes(node.type)) node = node.expression
  return node
}

function staticValue(node) {
  node = unwrap(node)
  if (!node) return
  if (node.type === "Literal") return node.value
  if (node.type === "BinaryExpression" && node.operator === "+") {
    const left = staticValue(node.left), right = staticValue(node.right)
    if (left !== undefined && right !== undefined) return left + right
  }
  if (node.type === "TemplateLiteral") {
    const strings = node.expressions.map(staticValue)
    if (strings.every((value) => value !== undefined)) {
      return node.quasis.map((quasi, i) => (quasi.value.cooked ?? quasi.value.raw) + (strings[i] ?? "")).join("")
    }
  }
}

const geometry = {
  "components/blocks/admin/shared/calendar-or-timeline-workspace/index.tsx": /^(?:grid-column|left|width)$/,
  "components/blocks/admin/shared/track-timeline/index.tsx": /^(?:left|width)$/,
  "components/blocks/admin/shared/dependency-map/index.tsx": /^(?:left|top|width)$/,
  "components/blocks/admin/shared/canvas-viewport/index.tsx": /^(?:width|height|min-height|font-size|transform)$/,
  "components/blocks/admin/shared/sheet-workspace/index.tsx": /^font-size$/,
  "components/ui/aspect-ratio.tsx": /^aspect-ratio$/,
  "components/compositions/admin/workspaces/design-illustration/photo-or-design-inspector/fixture.tsx": /^filter$/,
}

const themeValues = {
  meta: {
    type: "problem",
    schema: [],
    messages: { visual: "{{value}}. " + themeHint },
  },
  create(context) {
    const file = relative(context.cwd, context.filename).replaceAll("\\", "/")
    const source = context.sourceCode
    const reported = new Set()
    const buttons = new Set()

    function isDefaultButton(attribute) {
      const component = attribute.parent
      if (component.name.type !== "JSXIdentifier" || !buttons.has(component.name.name)) return false
      const variant = component.attributes.find((attr) => attr.name?.name === "variant")
      const value = unwrap(variant?.value)
      return !variant || staticValue(value) === "default" || value?.type === "Identifier" && value.name === "undefined"
    }

    function report(node, value) {
      const key = node.range[0] + ":" + value
      if (reported.has(key)) return
      reported.add(key)
      context.report({ node, messageId: "visual", data: { value } })
    }

    function classes(node, explicit = false, button = false) {
      const value = staticValue(node)
      if (typeof value !== "string") return
      const problems = classProblems(value, file, explicit)
      for (const problem of problems) report(node, problem)
      if (button) {
        for (const override of defaultButtonClasses(value)) {
          if (!problems.includes(override)) report(node, `default Button appearance: ${override}`)
        }
      }
    }

    function authorValue(node, expression, name, button = false) {
      const prop = cssProperty(name)
      const valueNode = unwrap(expression)
      let value = staticValue(valueNode)
      if (file === "components/compositions/admin/workspace-preview.tsx" &&
          ((prop === "rx" && ["4", "5", "7"].includes(String(value))) ||
           (prop === "stroke-dasharray" && value === "5 4"))) return
      if (value === undefined) {
        const expression = source.getText(valueNode)
        if (geometry[file]?.test(prop)) return
        if (file === "components/ui/sidebar.tsx" && prop === "--skeleton-width" && expression === "width") value = "skeleton percentage"
        if (file === "components/ui/chart.tsx" && /^(?:indicatorColor|color|item\.color)$/.test(expression)) value = "chart series token"
        if (file === "components/compositions/admin/workspace-preview.tsx" && /^(?:material|fill)\("[A-Za-z]+", "var\(--[\w-]+\)"\)$/.test(expression)) {
          value = expression.match(/var\(--[\w-]+\)/)[0]
        }
        value ??= expression
      }
      const problem = declarationProblem(prop, value, file)
      if (problem) report(node, problem)
      else if (button && defaultButtonProperty(prop)) report(node, `default Button appearance: ${prop}: ${value}`)
    }

    function initializer(node) {
      for (let scope = source.getScope(node); scope; scope = scope.upper) {
        const variable = scope.set.get(node.name)
        if (variable) return variable.defs[0]?.node.init
      }
    }

    function styles(value, button = false, visited = new Set()) {
      value = unwrap(value)
      if (!value || visited.has(value)) return
      visited.add(value)
      if (value.type === "Identifier") styles(initializer(value), button, visited)
      if (value.type === "ConditionalExpression") {
        styles(value.consequent, button, visited)
        styles(value.alternate, button, visited)
      }
      if (value.type === "LogicalExpression") styles(value.right, button, visited)
      if (value.type !== "ObjectExpression") return
      for (const property of value.properties) {
        if (property.type === "SpreadElement") {
          styles(property.argument, button, visited)
          continue
        }
        const name = (property.computed ? undefined : property.key.name) ?? staticValue(property.key)
        if (typeof name === "string") authorValue(property, property.value, name, button)
      }
    }

    function classExpression(node, button = false) {
      node = unwrap(node)
      if (!node) return
      classes(node, true, button)
      if (node.type === "ConditionalExpression") {
        classExpression(node.consequent, button)
        classExpression(node.alternate, button)
      }
      if (node.type === "LogicalExpression") classExpression(node.right, button)
      if (node.type === "ArrayExpression") node.elements.forEach((element) => classExpression(element, button))
      if (node.type === "ObjectExpression") {
        for (const prop of node.properties) classes(prop.key, true, button)
      }
    }

    return {
      ImportDeclaration(node) {
        if (!/(?:^|\/)button(?:\.[jt]sx?)?$/.test(node.source.value)) return
        for (const specifier of node.specifiers) {
          if (specifier.imported?.name === "Button") buttons.add(specifier.local.name)
        }
      },
      Literal(node) { classes(node) },
      BinaryExpression(node) { classes(node) },
      TemplateLiteral(node) {
        classes(node)
        if (staticValue(node) === undefined) {
          for (const part of node.quasis) {
            for (const problem of classProblems(part.value.cooked ?? part.value.raw, file, false)) report(part, problem)
          }
        }
      },
      Property(node) {
        const key = node.key.name ?? node.key.value ?? ""
        if (/^(?:className|class)$/.test(key)) classExpression(node.value)
        if (key === "color" && node.parent?.type === "ObjectExpression" &&
            node.parent.properties.some((prop) => (prop.key?.name ?? prop.key?.value) === "label")) {
          authorValue(node, node.value, key)
        }
      },
      CallExpression(node) {
        if (/^(?:cn|clsx|cva|twMerge)$/.test(node.callee.name ?? "")) {
          for (const arg of node.arguments) classExpression(arg)
        }
      },
      JSXAttribute(node) {
        const name = node.name.name
        if (!node.value) return
        if (name === "className" || name === "classNames") classExpression(node.value, isDefaultButton(node))
        if (name === "style") styles(node.value, isDefaultButton(node))
        if (typeof name === "string" && attributes.test(name)) authorValue(node, node.value, name)
      },
    }
  },
}

export default themeValues
