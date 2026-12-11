"use client"
import { Composition } from "./index"
import { useState } from "react"
import { InvoiceDocument } from "@/components/compositions/admin/payment-processor/invoice-document"
const documents = [
  {
    number: "INV-2041",
    sender: "Field Office Studio",
    client: "Lantern Studio",
    status: "Paid",
    due: "10 Dec",
    lines: [
      { id: "service", description: "Studio services", quantity: 2, rate: 120 },
    ],
  },
  {
    number: "INV-2042",
    sender: "Field Office Studio",
    client: "Cedar Assembly",
    status: "Open",
    due: "22 Dec",
    lines: [
      { id: "service", description: "Field research", quantity: 14, rate: 120 },
    ],
  },
  {
    number: "INV-2043",
    sender: "Field Office Studio",
    client: "Rowan Press",
    status: "Overdue",
    due: "08 Dec",
    lines: [
      {
        id: "service",
        description: "Core subscription",
        quantity: 1,
        rate: 95,
      },
    ],
  },
]
export default function Fixture() {
  const [selected, setSelected] = useState("0")
  return (
    <Composition
      invoices={{
        title: "Invoice register",
        items: [
          { id: "0", label: "INV-2041", summary: "Lantern Studio · Paid" },
          { id: "1", label: "INV-2042", summary: "Cedar Assembly · Open" },
          { id: "2", label: "INV-2043", summary: "Rowan Press · Overdue" },
        ],
        selected,
        onSelect: setSelected,
        children: <InvoiceDocument {...documents[Number(selected)]} />,
      }}
    />
  )
}
