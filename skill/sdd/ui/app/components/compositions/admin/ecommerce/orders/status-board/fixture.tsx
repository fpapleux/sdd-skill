"use client"
import { Composition } from "./index"
import {
  orders,
  stages,
} from "@/components/compositions/admin/ecommerce/commerce-data"
import { useState } from "react"

export default function Fixture() {
  const [rows, setRows] = useState(orders)
  return (
    <Composition
      board={{
        rows: rows,
        stages: stages,
        onMove: (id, stage) =>
          setRows((v) => v.map((r) => (r.id === id ? { ...r, stage } : r))),
      }}
    />
  )
}
