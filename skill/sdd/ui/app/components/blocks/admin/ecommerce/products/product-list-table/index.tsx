"use client"
import { useState, type ReactNode } from "react"
import { DataTable, type Column } from "@/components/patterns"
import { Button } from "@/components/ui/button"
import { RecordIdentityCell } from "@/components/blocks/admin/shared/record-identity-cell"
import type { Product } from "../types"
export interface ProductColumn<T> {
  key: string
  label: string
  value: (row: T) => string | number
  cell?: (row: T) => ReactNode
}
export interface TableProps<T> {
  rows: T[]
  attributes: ProductColumn<T>[]
  actions?: (row: T) => ReactNode
  collections: string[]
  collection: string
  onCollection: (value: string) => void
  toolbar: ReactNode
  /** Extra sort choices offered by the toolbar, including optional name sorting. */
  sortFields?: ProductColumn<T>[]
  sort: { key: string; ascending: boolean }
  onSort: (key: string) => void
}

export function ProductListTable<
  T extends Pick<Product, "id" | "name" | "href" | "image">,
>({
  rows,
  attributes,
  actions,
  collections,
  collection,
  onCollection,
  toolbar,
  sort,
  onSort,
  sortFields = [],
}: TableProps<T>) {
  const [hidden, setHidden] = useState<string[]>([])
  const attr = [...attributes, ...sortFields].find((a) => a.key === sort.key)
  const nameSort = sortFields.some((field) => field.key === "name")
  const direction = (key: string) =>
    sort.key !== key ? "none" : sort.ascending ? "ascending" : "descending"
  const ordered = attr
    ? [...rows].sort((a, b) => {
        const left = attr.value(a)
        const right = attr.value(b)
        const comparison =
          typeof left === "number" && typeof right === "number"
            ? left - right
            : String(left).localeCompare(String(right), undefined, {
                numeric: true,
              })
        return sort.ascending ? comparison : -comparison
      })
    : rows
  const columns: Column<T>[] = [
    {
      key: "identity",
      header: "Product",
      onSort: nameSort ? () => onSort("name") : undefined,
      sortDirection: nameSort ? direction("name") : undefined,
      cell: (row) => <RecordIdentityCell {...row} />,
    },
  ]
  for (const a of attributes.filter((a) => !hidden.includes(a.key)))
    columns.push({
      key: a.key,
      header: a.label,
      onSort: () => onSort(a.key),
      sortDirection: direction(a.key),
      cell: a.cell ?? a.value,
    })
  if (actions)
    columns.push({
      key: "actions",
      header: "Actions",
      align: "end",
      cell: actions,
    })
  return (
    <section
      data-block="ecommerce/products/product-list-table"
      className="grid gap-4"
    >
      <div role="group" aria-label="Collection" className="flex gap-2">
        {collections.map((c) => (
          <Button
            key={c}
            variant={collection === c ? "default" : "outline"}
            aria-pressed={collection === c}
            onClick={() => onCollection(c)}
          >
            {c}
          </Button>
        ))}
      </div>
      {toolbar}
      <details>
        <summary>Visible columns</summary>
        {attributes.map((a) => (
          <label key={a.key} className="mr-3 inline-flex gap-1">
            <input
              type="checkbox"
              checked={!hidden.includes(a.key)}
              onChange={() =>
                setHidden(
                  hidden.includes(a.key)
                    ? hidden.filter((x) => x !== a.key)
                    : [...hidden, a.key]
                )
              }
            />
            {a.label}
          </label>
        ))}
      </details>
      <DataTable
        columns={columns}
        rows={ordered}
        rowKey={(row) => row.id}
        empty={{
          title: "No matching products",
          description: "Try another collection or change your filters.",
        }}
      />
    </section>
  )
}
