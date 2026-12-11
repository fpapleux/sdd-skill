"use client"

import { Badge } from "@/components/ui/badge"
import { Panel } from "@/components/blocks/admin/surfaces"
import { RowActions } from "@/components/blocks/admin/shared/record-row-actions"

export function SavedMethods({
  methods,
  onDefault,
  onRemove,
}: {
  methods: { id: string; brand: string; last4: string; primary: boolean }[]
  onDefault: (id: string) => void
  onRemove: (id: string) => void
}) {
  return (
    <Panel
      id="ecommerce/customers/customer-saved-payment-methods"
      title="Payment methods"
    >
      {methods.map((m) => (
        <div
          key={m.id}
          className="flex items-center justify-between gap-2 text-sm"
        >
          <span>
            {m.brand} ···· {m.last4}{" "}
            {m.primary && <Badge variant="secondary">Default</Badge>}
          </span>
          <RowActions
            label={"Actions for " + m.last4}
            actions={[
              ...(!m.primary
                ? [{ name: "Set as default", run: () => onDefault(m.id) }]
                : []),
              { name: "Remove method", run: () => onRemove(m.id) },
            ]}
          />
        </div>
      ))}
      {!methods.length && <p>No saved methods</p>}
    </Panel>
  )
}
