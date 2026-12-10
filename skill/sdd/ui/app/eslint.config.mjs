// Lint rules of the SDD UI standard. UI-RULES.md explains each rule.
import { defineConfig, globalIgnores } from "eslint/config"
import nextVitals from "eslint-config-next/core-web-vitals"
import nextTs from "eslint-config-next/typescript"

// The standard's own folders, and the project's components in the design
// profile: the only code that may set classes and styles.
const UPSTREAM = ["components/ui/**", "hooks/use-mobile.ts", "lib/utils.ts"]
const STYLED = [
  ...UPSTREAM,
  "components/layout/**",
  "components/patterns/**",
  "components/blocks/admin/**",
  "components/compositions/admin/**",
  "design/**",
]

// Page and feature code: everything else.
const noStyling = [
  {
    selector: "JSXAttribute[name.name=/^(className|classNames|style)$/]",
    message:
      "No className or style in page and feature code. Use the layout layer (Page, Section, Stack, Grid, Heading, Text) and component variants; see UI-RULES.md.",
  },
]

const noRawElements = (allowed) => [
  {
    selector: `JSXOpeningElement[name.type='JSXIdentifier'][name.name=/^(?!(${allowed})$)[a-z]/]`,
    message:
      "No raw HTML elements in page and feature code. Build from components/ui, the layout layer, the patterns and the templates; see CATALOG.md.",
  },
]

const pageNeedsTemplate = [
  {
    selector:
      "Program:not(:has(ImportDeclaration[source.value='@/components/templates']))",
    message:
      "Every page renders one template: import it from @/components/templates (see CATALOG.md, Templates).",
  },
]

// Libraries page and feature code must reach only through the standard.
const UI_LIBRARY =
  "Use the components in components/ui (see CATALOG.md); other UI libraries are not part of the standard."
const restrictedImports = {
  paths: [
    { name: "@/lib/utils", message: "cn() is for components only." },
    { name: "sonner", message: "Use notify from @/components/patterns." },
    { name: "next-themes", message: "AppProviders handles the theme." },
    {
      name: "class-variance-authority",
      message: "Variants live in components.",
    },
    { name: "clsx", message: "No class names in page and feature code." },
    {
      name: "tailwind-merge",
      message: "No class names in page and feature code.",
    },
    ...[
      "radix-ui",
      "cmdk",
      "vaul",
      "input-otp",
      "react-day-picker",
      "embla-carousel-react",
      "react-resizable-panels",
      "antd",
      "react-bootstrap",
      "styled-components",
    ].map((name) => ({ name, message: UI_LIBRARY })),
  ],
  patterns: [
    {
      group: [
        "@base-ui/*",
        "@base-ui/react",
        "@shadcn/*",
        "@radix-ui/*",
        "@headlessui/*",
        "@mui/*",
        "@chakra-ui/*",
        "@mantine/*",
        "@emotion/*",
      ],
      message: UI_LIBRARY,
    },
    {
      group: ["next/font", "next/font/*"],
      message: "Fonts are set in design/theme.css.",
    },
    {
      group: ["*.css", "*.scss", "*.sass", "*.less"],
      message: "Only app/layout.tsx imports app/globals.css.",
    },
  ],
}

// In the styled folders: semantic colors from the theme, gap not space-*.
const classHygiene = [
  {
    selector:
      "Literal[value=/(^|\\s)([a-z-]+:)*(bg|text|border|ring|fill|stroke|from|via|to|outline|decoration|divide|shadow|accent|caret|placeholder)-(slate|gray|zinc|neutral|stone|red|orange|amber|yellow|lime|green|emerald|teal|cyan|sky|blue|indigo|violet|purple|fuchsia|pink|rose|black|white)(-\\d+)?(?=\\s|$|\\x2f)/]",
    message:
      "Use the theme's semantic colors (bg-primary, text-muted-foreground), not palette colors.",
  },
  {
    selector: "Literal[value=/(^|\\s)space-[xy]-/]",
    message: "Use flex or grid with gap-*, not space-x-* or space-y-*.",
  },
  {
    selector: "Literal[value=/(^|\\s)(bg|text|border)-\\[#/]",
    message: "No hex colors in classes: add a variable to design/theme.css.",
  },
]

export default defineConfig([
  ...nextVitals,
  ...nextTs,
  globalIgnores([".next/**", "out/**", "build/**", "next-env.d.ts"]),
  {
    files: ["**/*.{js,jsx,ts,tsx,mjs}"],
    ignores: STYLED,
    rules: {
      "no-restricted-syntax": ["error", ...noStyling, ...noRawElements("")],
      "no-restricted-imports": ["error", restrictedImports],
    },
  },
  {
    files: ["app/**/layout.tsx"],
    rules: {
      "no-restricted-syntax": [
        "error",
        ...noStyling,
        ...noRawElements("html|body"),
      ],
      "no-restricted-imports": [
        "error",
        {
          ...restrictedImports,
          patterns: restrictedImports.patterns.slice(0, 1),
        },
      ],
    },
  },
  {
    files: ["app/**/page.tsx"],
    rules: {
      "no-restricted-syntax": [
        "error",
        ...noStyling,
        ...noRawElements(""),
        ...pageNeedsTemplate,
      ],
    },
  },
  {
    // shadcn code as shipped upstream: not rewritten to satisfy newer hook rules.
    files: UPSTREAM,
    rules: { "react-hooks/set-state-in-effect": "off" },
  },
  {
    files: [
      "components/layout/**",
      "components/patterns/**",
      "components/blocks/admin/**",
      "components/compositions/admin/**",
      "design/**",
    ],
    rules: { "no-restricted-syntax": ["error", ...classHygiene] },
  },
])
