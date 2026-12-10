"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Panel } from "@/components/blocks/admin/surfaces"
import { LabelledSwitchField } from "@/components/blocks/admin/shared/labelled-switch-field"
export default function Fixture() {
  const [selected, setSelected] = useState("0"),
    [subscriptions, setSubscriptions] = useState([
      ["payment.captured"],
      ["invoice.overdue"],
    ])
  const types = ["payment.captured", "invoice.overdue", "refund.created"]
  return (
    <Composition
      endpoints={{
        title: "Endpoints",
        items: [
          { id: "0", label: "Billing ledger", summary: "Sandbox · active" },
          {
            id: "1",
            label: "Collections monitor",
            summary: "Sandbox · active",
          },
        ],
        selected,
        onSelect: setSelected,
        children: (
          <Panel
            title={selected === "0" ? "Billing ledger" : "Collections monitor"}
            description={
              selected === "0"
                ? "https://ledger.example.test/events"
                : "https://collections.example.test/events"
            }
          >
            {types.map((t) => (
              <LabelledSwitchField
                key={t}
                label={t}
                checked={subscriptions[Number(selected)].includes(t)}
                onChange={(on) =>
                  setSubscriptions(
                    subscriptions.map((v, i) =>
                      i !== Number(selected)
                        ? v
                        : on
                          ? [...v, t]
                          : v.filter((e) => e !== t)
                    )
                  )
                }
              />
            ))}
          </Panel>
        ),
      }}
    />
  )
}
