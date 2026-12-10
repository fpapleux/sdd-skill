"use client"
import { Composition } from "./index"
import { useSheets } from "@/components/compositions/admin/workspace-preview"
export default function Fixture() {
  const book = useSheets()
  return (
    <Composition
      sheet={{ title: "Production workbook", ...book.sheet }}
      chart={{
        title: "Budget quantities",
        items: book.sheet.sheets[0].rows
          .slice(1)
          .map((r) => ({ label: r[0], count: Math.max(0, Number(r[1]) || 0) })),
      }}
      formatting={{
        title: "Grid formatting",
        groups: [{ name: "Text", tools: ["Toggle bold"] }],
        onTool: book.onTool,
      }}
    />
  )
}
