"use client"
import { useState } from "react"
import { Stack } from "@/components/layout"
import { FormField } from "@/components/patterns"
import { Input } from "@/components/ui/input"
import { RepeatingFields } from "@/components/blocks/admin/shared/repeating-field-group"
import { Facts } from "@/components/blocks/admin/surfaces"
import { currency } from "./invoice-document"
type DraftLine = {
  id: string
  description: string
  quantity: string
  rate: string
}
export function useInvoiceDraft() {
  const [sender, setSender] = useState("Field Office Studio"),
    [client, setClient] = useState("Lantern Studio"),
    [due, setDue] = useState("2026-12-22")
  const [draft, setDraft] = useState<DraftLine[]>([
    { id: "first", description: "Studio services", quantity: "2", rate: "120" },
  ])
  const lines = draft.map((l) => ({
    ...l,
    quantity: Number(l.quantity),
    rate: Number(l.rate),
  }))
  const total = lines.reduce((sum, r) => sum + r.quantity * r.rate, 0)
  function edit(id: string, field: keyof Omit<DraftLine, "id">, value: string) {
    setDraft((d) => d.map((l) => (l.id === id ? { ...l, [field]: value } : l)))
  }
  const form = {
    submitLabel: "Save draft",
    action: async () => {
      const errors: Record<string, string> = {}
      if (!client.trim()) errors.client = "Enter a client"
      if (!sender.trim()) errors.sender = "Enter a sender"
      if (!due) errors.due = "Select a due date"
      draft.forEach((l) => {
        if (!l.description.trim())
          errors[l.id + "-description"] = "Describe the service"
        if (!(Number(l.quantity) > 0))
          errors[l.id + "-quantity"] = "Enter a positive quantity"
        if (!l.rate || Number(l.rate) < 0)
          errors[l.id + "-rate"] = "Enter a valid rate"
      })
      if (!draft.length)
        return { ok: false, message: "Add at least one invoice line" }
      return Object.keys(errors).length
        ? { ok: false, errors }
        : {
            ok: true,
            message: "Saved draft for " + client + " · " + currency(total),
          }
    },
  }
  const parties = {
    title: "Sender and client",
    children: (
      <Stack>
        <FormField name="sender" label="Sender">
          <Input value={sender} onChange={(e) => setSender(e.target.value)} />
        </FormField>
        <FormField name="client" label="Client name">
          <Input value={client} onChange={(e) => setClient(e.target.value)} />
        </FormField>
      </Stack>
    ),
  }
  const items = {
    title: "Line items",
    children: (
      <RepeatingFields
        items={draft.map((l, i) => ({
          id: l.id,
          label: "line " + (i + 1),
          field: (
            <Stack>
              <FormField name={l.id + "-description"} label="Service">
                <Input
                  value={l.description}
                  onChange={(e) => edit(l.id, "description", e.target.value)}
                />
              </FormField>
              <FormField name={l.id + "-quantity"} label="Quantity">
                <Input
                  type="number"
                  value={l.quantity}
                  onChange={(e) => edit(l.id, "quantity", e.target.value)}
                />
              </FormField>
              <FormField name={l.id + "-rate"} label="Unit rate (USD)">
                <Input
                  type="number"
                  value={l.rate}
                  onChange={(e) => edit(l.id, "rate", e.target.value)}
                />
              </FormField>
            </Stack>
          ),
        }))}
        addLabel="Add invoice line"
        onAdd={() =>
          setDraft((d) => [
            ...d,
            {
              id: crypto.randomUUID(),
              description: "",
              quantity: "1",
              rate: "0",
            },
          ])
        }
        onRemove={(id) => setDraft((d) => d.filter((l) => l.id !== id))}
      />
    ),
  }
  const settlement = {
    title: "Settlement",
    children: (
      <Stack>
        <FormField name="due" label="Due date">
          <Input
            type="date"
            value={due}
            onChange={(e) => setDue(e.target.value)}
          />
        </FormField>
        <Facts items={[["Balance due", currency(total)]]} />
      </Stack>
    ),
  }
  return {
    form,
    parties,
    items,
    settlement,
    preview: {
      number: "Draft invoice",
      sender,
      client,
      status: "Draft",
      due,
      lines,
    },
  }
}
