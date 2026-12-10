"use client"
import { Composition } from "./index"
import { shipments } from "@/components/compositions/admin/ecommerce/commerce-data"
import { useState } from "react"

export default function Fixture({ record }: { record?: string }) {
  const shipment = shipments.find((s) => s.id === record) ?? shipments[2]
  const [receipt, setReceipt] = useState("")
  return (
    <Composition
      submitLabel="Create label"
      action={async (_, data) => {
        const destination = String(data.get("destination") ?? "").trim()
        const weight = Number(data.get("weight"))
        const origin = String(data.get("origin") ?? "").trim()
        if (!destination || !origin || !(weight > 0))
          return {
            errors: {
              ...(!destination
                ? { destination: "Enter a delivery address" }
                : {}),
              ...(!origin ? { origin: "Enter an origin" } : {}),
              ...(!(weight > 0) ? { weight: "Enter a positive weight" } : {}),
            },
          }
        setReceipt("Label created · " + destination + " · " + weight + " kg")
        return { ok: true, message: "Label created" }
      }}
      receipt={receipt}
      route={{
        title: "Shipping route",
        fields: [
          { name: "origin", label: "From", value: shipment.origin },
          {
            name: "destination",
            label: "Delivery address",
            value: shipment.destination,
          },
        ],
      }}
      packageDetails={{
        title: "Package details",
        fields: [
          {
            name: "weight",
            label: "Weight (kg)",
            type: "number",
            value: "1.2",
          },
          {
            name: "reference",
            label: "Package reference",
            value: shipment.id,
          },
        ],
      }}
      notes={{
        title: "Handling notes",
        fields: [{ name: "notes", label: "Instructions", type: "note" }],
      }}
    />
  )
}
