import { ESLint } from "eslint"
import { themeCssFailures } from "./theme-css.mjs"

const lint = new ESLint()
const results = await lint.lintFiles(["."])
const formatter = await lint.loadFormatter()
const diagnostics = formatter.format(results)
if (diagnostics) process.stdout.write(diagnostics)
const cssFailures = themeCssFailures()
if (cssFailures || results.some((result) => result.errorCount)) process.exitCode = 1
