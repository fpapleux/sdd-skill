"use client"
import { AdminComposition } from "@/components/compositions/admin/composition"
import {
  ProductListTable,
  type TableProps,
} from "@/components/blocks/admin/ecommerce/products/product-list-table"
import type { Product } from "@/components/blocks/admin/ecommerce/products/types"
export function Composition<
  T extends Pick<Product, "id" | "name" | "href" | "image">,
>(props: TableProps<T>) {
  return (
    <AdminComposition id="ecommerce/product-list/thumbnail-table">
      <ProductListTable {...props} />
    </AdminComposition>
  )
}
