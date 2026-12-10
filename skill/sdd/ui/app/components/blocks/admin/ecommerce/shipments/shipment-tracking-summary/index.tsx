"use client"

import { Panel, Facts } from "@/components/blocks/admin/surfaces"
import { type Shipment } from "@/components/blocks/admin/ecommerce/records"

export function TrackingSummary({ shipment: s }: { shipment: Shipment }) {
  return (
    <Panel
      id="ecommerce/shipments/shipment-tracking-summary"
      title={s.carrier + " · " + s.service}
      description={s.id}
    >
      <strong className="text-2xl">ETA {s.eta}</strong>
      <Facts
        items={[
          ["From", s.origin],
          ["Destination", s.destination],
          ["Current hub", s.hub],
        ]}
      />
    </Panel>
  )
}
