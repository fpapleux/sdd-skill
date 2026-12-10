import { fileURLToPath } from "node:url"

const config = {
  plugins: {
    [fileURLToPath(new URL("./theme/scopes.cjs", import.meta.url))]: {},
    "@tailwindcss/postcss": {},
  },
}

export default config
