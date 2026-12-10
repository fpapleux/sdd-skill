"use client"
import { Badge } from "@/components/ui/badge"
import { Panel, Facts } from "@/components/blocks/admin/surfaces"
import { ResultsTable } from "@/components/blocks/admin/shared/results-table"
export type InvoiceLine = {
  id: string
  description: string
  quantity: number
  rate: number
}
export function currency(amount: number) {
  return amount.toLocaleString("en-US", { style: "currency", currency: "USD" })
}
export function InvoiceDocument({
  number,
  sender,
  client,
  status,
  due,
  lines,
}: {
  number: string
  sender: string
  client: string
  status: string
  due: string
  lines: InvoiceLine[]
}) {
  const total = lines.reduce((sum, l) => sum + l.quantity * l.rate, 0)
  return (
    <Panel
      title={number}
      description={sender}
      action={<Badge variant="outline">{status}</Badge>}
    >
      <Facts
        items={[
          ["Bill to", client],
          ["Payment due", due],
        ]}
      />
      <ResultsTable<InvoiceLine>
        paginate={false}
        rows={lines}
        rowKey={(l) => l.id}
        columns={[
          { key: "description", header: "Service" },
          { key: "quantity", header: "Qty" },
          { key: "rate", header: "Rate", cell: (l) => currency(l.rate) },
          {
            key: "total",
            header: "Amount",
            cell: (l) => currency(l.rate * l.quantity),
          },
        ]}
      />
      <Facts items={[["Invoice total", currency(total)]]} />
    </Panel>
  )
}
