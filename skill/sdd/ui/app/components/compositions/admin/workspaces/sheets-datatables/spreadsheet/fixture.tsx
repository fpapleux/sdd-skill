"use client"
import { Composition } from "./index"
import { useSheets } from "@/components/compositions/admin/workspace-preview"
export default function Fixture() {
  const book = useSheets()
  return (
    <Composition
      ribbon={{
        title: "Sheet ribbon",
        groups: [
          { name: "Home", tools: ["Toggle bold"] },
          { name: "Insert", tools: ["Add row", "Add column"] },
        ],
        onTool: book.onTool,
      }}
      sheet={{ title: "Production workbook", ...book.sheet }}
    />
  )
}
