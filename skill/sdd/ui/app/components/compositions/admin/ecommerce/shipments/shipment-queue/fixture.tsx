"use client"
import { Composition } from "./index"
import {
  shipments,
  shipmentStages,
} from "@/components/compositions/admin/ecommerce/commerce-data"
import { useState } from "react"
import { Choice } from "@/components/blocks/admin/surfaces"

import { ShipmentRow } from "@/components/blocks/admin/ecommerce/shipments/shipment-status-row"
export default function Fixture() {
  const [query, setQuery] = useState("")
  const [stage, setStage] = useState("All")
  const [filter, setFilter] = useState("All")
  const [date, setDate] = useState("")
  const [carrier, setCarrier] = useState("All")
  const rows = shipments.filter(
    (s) =>
      (stage === "All" || stage === s.stage) &&
      (filter === "All" || filter === s.service) &&
      (carrier === "All" || carrier === s.carrier) &&
      s.date >= date &&
      (s.id + " " + s.destination).toLowerCase().includes(query.toLowerCase())
  )
  return (
    <Composition
      controls={{
        stages: ["All", ...shipmentStages],
        stage: stage,
        onStage: setStage,
        query: query,
        onQuery: setQuery,
        filter: filter,
        options: ["All", "Ground", "Express"],
        onFilter: setFilter,
        date: date,
        onDate: setDate,
        count: rows.length,
        children: (
          <>
            <details>
              <summary>Advanced filters</summary>
              <Choice
                label="Carrier"
                options={["All", "River Freight", "Parcel Air"]}
                value={carrier}
                onChange={setCarrier}
              />
            </details>
          </>
        ),
      }}
      shipments={{
        title: "Dispatches",
        children: (
          <>
            {rows.map((s) => (
              <ShipmentRow key={s.id} shipment={s} />
            ))}
            {!rows.length && <p>No matching shipments</p>}
          </>
        ),
      }}
    />
  )
}
