import type { ReactNode } from "react"
import { Card, CardHeader, CardContent, CardTitle } from "@/components/ui/card"
export function ProductBasicsForm({
  fields,
  title = "Product identity",
}: {
  fields: ReactNode
  title?: string
}) {
  return (
    <Card data-block="ecommerce/products/product-basics-form">
      <CardHeader>
        <CardTitle>{title}</CardTitle>
      </CardHeader>
      <CardContent className="grid gap-4">{fields}</CardContent>
    </Card>
  )
}
