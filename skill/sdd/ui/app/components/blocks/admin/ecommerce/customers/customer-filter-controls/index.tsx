"use client"
import {
  CollectionControls,
  type CollectionControlsProps,
} from "@/components/blocks/admin/shared/list-toolbar"
export function CustomerControls(props: CollectionControlsProps) {
  return (
    <CollectionControls
      {...props}
      blockId="ecommerce/customers/customer-filter-controls"
      entity="customers"
      dimension="Lifetime spend"
    />
  )
}
