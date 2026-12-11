import Image from "next/image"
import Link from "next/link"
import type { ReactNode } from "react"
import { Badge } from "@/components/ui/badge"
import {
  Card,
  CardHeader,
  CardTitle,
  CardContent,
  CardFooter,
} from "@/components/ui/card"
import { money, type Product } from "../types"
export function InventoryCard({
  product: p,
  actions,
  metrics,
}: {
  product: Product
  actions?: ReactNode
  metrics?: ReactNode
}) {
  return (
    <Card data-block="ecommerce/products/inventory-card">
      <Image
        src={p.image}
        alt={p.name}
        width={480}
        height={280}
        className="h-40 w-full object-contain"
      />
      <CardHeader>
        <CardTitle>
          <Link href={p.href}>{p.name}</Link>
        </CardTitle>
        <p className="text-sm text-muted-foreground">{p.sku}</p>
      </CardHeader>
      <CardContent className="grid gap-3">
        <div className="flex gap-2">
          <Badge>{p.active ? "Published" : "Draft"}</Badge>
          <Badge variant="outline">{p.channel}</Badge>
        </div>
        <p>
          {money(p.price, p.currency)} · {p.quantity} in stock · {p.variants}{" "}
          variants
        </p>
        {metrics}
      </CardContent>
      {actions && <CardFooter>{actions}</CardFooter>}
    </Card>
  )
}
