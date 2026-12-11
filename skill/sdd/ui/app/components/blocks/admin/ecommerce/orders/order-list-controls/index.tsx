"use client"
import {
  CollectionControls,
  type CollectionControlsProps,
} from "@/components/blocks/admin/shared/list-toolbar"
export function OrderControls(props: CollectionControlsProps) {
  return (
    <CollectionControls
      {...props}
      blockId="ecommerce/orders/order-list-controls"
      entity="orders"
      dimension="Source"
    />
  )
}
