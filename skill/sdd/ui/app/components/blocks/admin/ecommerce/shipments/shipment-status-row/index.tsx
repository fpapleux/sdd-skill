"use client"
import Link from "next/link"
import { Badge } from "@/components/ui/badge"
import { LocalTime } from "@/components/blocks/admin/surfaces"
import { type Shipment } from "@/components/blocks/admin/ecommerce/records"

export function ShipmentRow({ shipment: s }: { shipment: Shipment }) {
  return (
    <div
      data-block="ecommerce/shipments/shipment-status-row"
      className="flex flex-wrap items-center justify-between gap-3 border-b-(length:--border-width) py-3"
    >
      <div>
        <Link className="font-medium" href={s.href}>
          {s.id}
        </Link>
        <p className="text-xs text-muted-foreground">
          {s.carrier} · {s.service}
        </p>
      </div>
      <div>
        <p className="text-sm">{s.update}</p>
        <LocalTime iso={s.date} label={s.date} />
      </div>
      <Badge variant="outline">{s.stage}</Badge>
    </div>
  )
}
