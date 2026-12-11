import type { ReactNode } from "react"
import { Tabs, TabsList, TabsTrigger, TabsContent } from "@/components/ui/tabs"
export function ProductDetailTabs({
  panels,
}: {
  panels: { label: string; content: ReactNode }[]
}) {
  return (
    <Tabs
      data-block="ecommerce/products/product-detail-tabs"
      defaultValue={panels[0]?.label}
    >
      <TabsList aria-label="Product sections">
        {panels.map((p) => (
          <TabsTrigger key={p.label} value={p.label}>
            {p.label}
          </TabsTrigger>
        ))}
      </TabsList>
      {panels.map((p) => (
        <TabsContent key={p.label} value={p.label}>
          {p.content}
        </TabsContent>
      ))}
    </Tabs>
  )
}
