"use client"
import {
  CollectionControls,
  type CollectionControlsProps,
} from "@/components/blocks/admin/shared/list-toolbar"
export function ShipmentControls(props: CollectionControlsProps) {
  return (
    <CollectionControls
      {...props}
      blockId="ecommerce/shipments/shipment-filter-controls"
      entity="shipments"
      dimension="Service"
    />
  )
}
