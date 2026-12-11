"use client"
import { Composition } from "./index"
import {
  shipments,
  shipmentStages,
} from "@/components/compositions/admin/ecommerce/commerce-data"

export default function Fixture({ record }: { record?: string }) {
  const shipment = shipments.find((s) => s.id === record) ?? shipments[2]
  return (
    <Composition
      tracking={{ shipment: shipment }}
      progress={{
        stages: shipmentStages,
        current: shipmentStages.indexOf(shipment.stage),
      }}
      timeline={{
        events: shipmentStages
          .slice(0, shipmentStages.indexOf(shipment.stage) + 1)
          .map((s, i) => ({
            id: s,
            title: s,
            context: i === 0 ? shipment.origin : shipment.hub,
            time: shipment.date + " · " + (9 + i) + ":00 UTC",
            iso:
              shipment.date + "T" + String(9 + i).padStart(2, "0") + ":00:00Z",
          }))
          .reverse(),
      }}
    />
  )
}
